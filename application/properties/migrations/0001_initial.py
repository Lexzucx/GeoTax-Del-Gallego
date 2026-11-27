from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [("accounts", "0001_initial")]
    operations = [
        migrations.CreateModel(
            name="Taxpayer",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("full_name", models.CharField(max_length=160)),
                ("email", models.EmailField(blank=True, max_length=254)),
                ("phone", models.CharField(blank=True, max_length=40)),
                ("mailing_address", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("user", models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="taxpayer_profile", to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ["full_name"]},
        ),
        migrations.CreateModel(
            name="Property",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("parcel_id", models.CharField(max_length=40, unique=True, verbose_name="Parcel / Property ID")),
                ("barangay", models.CharField(max_length=100)),
                ("street_address", models.CharField(blank=True, max_length=220)),
                ("property_type", models.CharField(choices=[("residential", "Residential"), ("commercial", "Commercial"), ("agricultural", "Agricultural"), ("industrial", "Industrial"), ("other", "Other")], default="residential", max_length=20)),
                ("land_area_sqm", models.DecimalField(blank=True, decimal_places=2, max_digits=12, null=True)),
                ("market_value", models.DecimalField(blank=True, decimal_places=2, max_digits=14, null=True)),
                ("assessed_value", models.DecimalField(blank=True, decimal_places=2, max_digits=14, null=True)),
                ("latitude", models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True)),
                ("longitude", models.DecimalField(blank=True, decimal_places=6, max_digits=9, null=True)),
                ("status", models.CharField(choices=[("for_review", "For Review"), ("verified", "Verified"), ("needs_update", "Needs Update"), ("archived", "Archived")], default="for_review", max_length=20)),
                ("title_or_declaration_reference", models.CharField(blank=True, max_length=120, verbose_name="Title / Declaration Reference")),
                ("notes", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
                ("created_by", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name="created_properties", to=settings.AUTH_USER_MODEL)),
                ("owner", models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name="properties", to="properties.taxpayer")),
            ],
            options={"ordering": ["parcel_id"], "verbose_name_plural": "properties"},
        ),
        migrations.CreateModel(
            name="PropertyAssessment",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("assessment_year", models.PositiveSmallIntegerField()),
                ("market_value", models.DecimalField(blank=True, decimal_places=2, max_digits=14, null=True)),
                ("assessed_value", models.DecimalField(blank=True, decimal_places=2, max_digits=14, null=True)),
                ("assessment_reference", models.CharField(blank=True, max_length=100)),
                ("remarks", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("prepared_by", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
                ("property", models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name="assessments", to="properties.property")),
            ],
            options={"ordering": ["-assessment_year", "-created_at"]},
        ),
        migrations.CreateModel(
            name="AuditLog",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("action", models.CharField(max_length=80)),
                ("object_reference", models.CharField(blank=True, max_length=120)),
                ("details", models.TextField(blank=True)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("performed_by", models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, to=settings.AUTH_USER_MODEL)),
            ],
            options={"ordering": ["-created_at"]},
        ),
        migrations.AddConstraint(
            model_name="propertyassessment",
            constraint=models.UniqueConstraint(fields=("property", "assessment_year"), name="unique_property_assessment_year"),
        ),
    ]
