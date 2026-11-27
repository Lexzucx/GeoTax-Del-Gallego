from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from properties.models import Taxpayer, Property, PropertyAssessment

User = get_user_model()
PASSWORD = "GeoTaxDemo2026!"

class Command(BaseCommand):
    help = "Create fictional GeoTax demo accounts and sample property records."

    def handle(self, *args, **options):
        users = {}
        definitions = [
            ("admin", "GeoTax", "Administrator", "administrator", True),
            ("assessor", "Demo", "Assessor", "assessor", False),
            ("treasurer", "Demo", "Treasurer", "treasurer", False),
            ("manager", "Demo", "Manager", "management", False),
            ("owner", "Demo", "Owner", "taxpayer", False),
        ]
        for username, first, last, role, is_admin in definitions:
            user, created = User.objects.get_or_create(
                username=username,
                defaults={"first_name": first, "last_name": last, "email": f"{username}@example.test", "role": role,
                          "is_staff": is_admin, "is_superuser": is_admin},
            )
            user.role = role
            if is_admin:
                user.is_staff = True
                user.is_superuser = True
            if created or not user.has_usable_password():
                user.set_password(PASSWORD)
            user.save()
            users[username] = user

        owners = [
            ("Sample Owner", users["owner"], "owner@example.test", "09XX-XXX-0101"),
            ("Maria Santos (Demo)", None, "maria@example.test", "09XX-XXX-0102"),
            ("Juan Reyes (Demo)", None, "juan@example.test", "09XX-XXX-0103"),
            ("Ana Dela Cruz (Demo)", None, "ana@example.test", "09XX-XXX-0104"),
        ]
        taxpayers = {}
        for name, user, email, phone in owners:
            taxpayer, _ = Taxpayer.objects.get_or_create(
                full_name=name,
                defaults={"user": user, "email": email, "phone": phone, "mailing_address": "Sample address — fictional demo data"},
            )
            if user and taxpayer.user_id != user.id:
                taxpayer.user = user
                taxpayer.save(update_fields=["user"])
            taxpayers[name] = taxpayer

        records = [
            ("DG-DEMO-001", "Sample Owner", "Poblacion", "Demo residential lot", "residential", "verified", 350, 850000, 595000, 13.9308, 122.6020),
            ("DG-DEMO-002", "Maria Santos (Demo)", "Bagong Silang", "Demo agricultural parcel", "agricultural", "for_review", 1250, 1200000, 720000, 13.9360, 122.6100),
            ("DG-DEMO-003", "Juan Reyes (Demo)", "Comadogcadog", "Demo commercial lot", "commercial", "needs_update", 210, 980000, 686000, 13.9210, 122.5910),
            ("DG-DEMO-004", "Ana Dela Cruz (Demo)", "San Juan", "Demo residential parcel", "residential", "for_review", 480, 650000, 455000, 13.9440, 122.5820),
        ]
        for parcel_id, owner_name, barangay, address, ptype, status, area, market, assessed, lat, lng in records:
            prop, _ = Property.objects.get_or_create(
                parcel_id=parcel_id,
                defaults={"owner": taxpayers[owner_name], "barangay": barangay, "street_address": address,
                          "property_type": ptype, "status": status, "land_area_sqm": area,
                          "market_value": market, "assessed_value": assessed,
                          "latitude": lat, "longitude": lng,
                          "title_or_declaration_reference": "DEMO-REF-NOT-A-REAL-DECLARATION",
                          "notes": "Fictional sample data for classroom demonstration only.",
                          "created_by": users["assessor"]},
            )
            PropertyAssessment.objects.get_or_create(
                property=prop, assessment_year=2026,
                defaults={"market_value": market, "assessed_value": assessed,
                          "assessment_reference": f"DEMO-ASMT-{parcel_id}",
                          "remarks": "Illustrative assessment record. Not an official valuation.",
                          "prepared_by": users["assessor"]},
            )
        self.stdout.write(self.style.SUCCESS("Demo data is ready. All demo users use password: " + PASSWORD))
