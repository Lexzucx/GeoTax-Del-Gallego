from django.conf import settings
from django.db import models

class Taxpayer(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL, on_delete=models.SET_NULL,
        null=True, blank=True, related_name="taxpayer_profile"
    )
    full_name = models.CharField(max_length=160)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=40, blank=True)
    mailing_address = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["full_name"]

    def __str__(self):
        return self.full_name

class Property(models.Model):
    class PropertyType(models.TextChoices):
        RESIDENTIAL = "residential", "Residential"
        COMMERCIAL = "commercial", "Commercial"
        AGRICULTURAL = "agricultural", "Agricultural"
        INDUSTRIAL = "industrial", "Industrial"
        OTHER = "other", "Other"

    class RecordStatus(models.TextChoices):
        FOR_REVIEW = "for_review", "For Review"
        VERIFIED = "verified", "Verified"
        NEEDS_UPDATE = "needs_update", "Needs Update"
        ARCHIVED = "archived", "Archived"

    parcel_id = models.CharField(max_length=40, unique=True, verbose_name="Parcel / Property ID")
    owner = models.ForeignKey(Taxpayer, on_delete=models.PROTECT, related_name="properties")
    barangay = models.CharField(max_length=100)
    street_address = models.CharField(max_length=220, blank=True)
    property_type = models.CharField(max_length=20, choices=PropertyType.choices, default=PropertyType.RESIDENTIAL)
    land_area_sqm = models.DecimalField(max_digits=12, decimal_places=2, null=True, blank=True)
    market_value = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    assessed_value = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    status = models.CharField(max_length=20, choices=RecordStatus.choices, default=RecordStatus.FOR_REVIEW)
    title_or_declaration_reference = models.CharField(max_length=120, blank=True, verbose_name="Title / Declaration Reference")
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True, related_name="created_properties")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["parcel_id"]
        verbose_name_plural = "properties"

    def __str__(self):
        return f"{self.parcel_id} — {self.owner.full_name}"

class PropertyAssessment(models.Model):
    property = models.ForeignKey(Property, on_delete=models.CASCADE, related_name="assessments")
    assessment_year = models.PositiveSmallIntegerField()
    market_value = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    assessed_value = models.DecimalField(max_digits=14, decimal_places=2, null=True, blank=True)
    assessment_reference = models.CharField(max_length=100, blank=True)
    remarks = models.TextField(blank=True)
    prepared_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-assessment_year", "-created_at"]
        constraints = [
            models.UniqueConstraint(fields=["property", "assessment_year"], name="unique_property_assessment_year")
        ]

    def __str__(self):
        return f"{self.property.parcel_id} — {self.assessment_year}"

class AuditLog(models.Model):
    performed_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    action = models.CharField(max_length=80)
    object_reference = models.CharField(max_length=120, blank=True)
    details = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.action} — {self.created_at:%Y-%m-%d %H:%M}"
