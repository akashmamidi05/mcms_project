from django.conf import settings
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.models import User
from django.core.mail import send_mail
from django.shortcuts import get_object_or_404, redirect, render

from .forms import ComplaintForm, OTPForm, RegistrationForm
from .models import Complaint, ComplaintUpdate, EmailOTP


def home(request):
    return render(request, "home.html")


def register(request):
    if request.method == "POST":
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.email = form.cleaned_data["email"]
            user.is_active = False
            user.save()
            otp, code = EmailOTP.issue(user)
            send_mail("MCMS email verification", f"Your verification code is {code}. It expires in {settings.OTP_EXPIRY_MINUTES} minutes.", settings.DEFAULT_FROM_EMAIL, [user.email])
            request.session["pending_verification_user"] = user.pk
            messages.success(request, "We sent a verification code to your email.")
            return redirect("verify_email")
    else:
        form = RegistrationForm()
    return render(request, "registration/register.html", {"form": form})


def verify_email(request):
    user_id = request.session.get("pending_verification_user")
    if not user_id:
        return redirect("register")
    user = get_object_or_404(User, pk=user_id, is_active=False)
    if request.method == "POST":
        form = OTPForm(request.POST)
        if form.is_valid():
            otp = EmailOTP.objects.filter(user=user, consumed=False).order_by("-created_at").first()
            if otp and otp.verify(form.cleaned_data["code"]):
                user.is_active = True
                user.save(update_fields=["is_active"])
                del request.session["pending_verification_user"]
                messages.success(request, "Email verified. You can now sign in.")
                return redirect("login")
            messages.error(request, "Invalid, expired, or exhausted verification code.")
    else:
        form = OTPForm()
    return render(request, "registration/verify_email.html", {"form": form})


def sign_in(request):
    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("dashboard")
        messages.error(request, "Invalid credentials or email not verified.")
    return render(request, "registration/login.html")


@login_required
def sign_out(request):
    if request.method == "POST":
        logout(request)
        messages.success(request, "You have been signed out.")
        return redirect("home")
    return redirect("dashboard")


@login_required
def dashboard(request):
    complaints = Complaint.objects.filter(citizen=request.user)
    return render(request, "complaints/dashboard.html", {"complaints": complaints})


@login_required
def submit_complaint(request):
    if request.method == "POST":
        form = ComplaintForm(request.POST, request.FILES)
        if form.is_valid():
            complaint = form.save(commit=False)
            complaint.citizen = request.user
            complaint.save()
            ComplaintUpdate.objects.create(complaint=complaint, updated_by=request.user, status=complaint.status, note="Complaint submitted")
            messages.success(request, f"Complaint MCMS-{complaint.pk} submitted.")
            return redirect("dashboard")
    else:
        form = ComplaintForm()
    return render(request, "complaints/submit.html", {"form": form})


@login_required
def complaint_detail(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk, citizen=request.user)
    return render(request, "complaints/detail.html", {"complaint": complaint})


def is_staff_member(user):
    return user.is_staff


@login_required
@user_passes_test(is_staff_member)
def staff_dashboard(request):
    complaints = Complaint.objects.select_related("citizen", "department", "assigned_to")
    return render(request, "complaints/staff_dashboard.html", {"complaints": complaints})


@login_required
@user_passes_test(is_staff_member)
def update_complaint(request, pk):
    complaint = get_object_or_404(Complaint, pk=pk)
    if request.method == "POST":
        status = request.POST.get("status")
        valid_statuses = {choice[0] for choice in Complaint.Status.choices}
        if status in valid_statuses:
            complaint.status = status
            complaint.save(update_fields=["status", "updated_at"])
            ComplaintUpdate.objects.create(complaint=complaint, updated_by=request.user, status=status, note=request.POST.get("note", "")[:2000])
            messages.success(request, "Complaint status updated.")
    return redirect("staff_dashboard")
