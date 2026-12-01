from django.contrib import admin
from .models import Complaint, ComplaintUpdate, Department, EmailOTP

@admin.register(Complaint)
class ComplaintAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "citizen", "department", "status", "assigned_to", "created_at")
    list_filter = ("status", "department", "created_at")
    search_fields = ("title", "description", "citizen__username")

admin.site.register(Department)
admin.site.register(ComplaintUpdate)
admin.site.register(EmailOTP)
