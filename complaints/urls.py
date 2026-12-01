from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register, name="register"),
    path("verify-email/", views.verify_email, name="verify_email"),
    path("login/", views.sign_in, name="login"),
    path("logout/", views.sign_out, name="logout"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("complaints/new/", views.submit_complaint, name="submit_complaint"),
    path("complaints/<int:pk>/", views.complaint_detail, name="complaint_detail"),
    path("staff/", views.staff_dashboard, name="staff_dashboard"),
    path("staff/complaints/<int:pk>/update/", views.update_complaint, name="update_complaint"),
]
