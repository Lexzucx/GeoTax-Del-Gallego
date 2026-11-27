from django.contrib import admin
from .models import Taxpayer, Property, PropertyAssessment, AuditLog

@admin.register(Taxpayer)
class TaxpayerAdmin(admin.ModelAdmin):
    search_fields = ("full_name", "email", "phone")
    list_display = ("full_name", "email", "phone")

class PropertyAssessmentInline(admin.TabularInline):
    model = PropertyAssessment
    extra = 0

@admin.register(Property)
class PropertyAdmin(admin.ModelAdmin):
    list_display = ("parcel_id", "owner", "barangay", "property_type", "status", "assessed_value")
    list_filter = ("status", "property_type", "barangay")
    search_fields = ("parcel_id", "owner__full_name", "barangay")
    inlines = [PropertyAssessmentInline]

@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    list_display = ("created_at", "performed_by", "action", "object_reference")
    readonly_fields = ("created_at", "performed_by", "action", "object_reference", "details")
