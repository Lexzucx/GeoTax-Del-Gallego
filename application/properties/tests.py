from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Taxpayer, Property

User = get_user_model()

class GeoTaxAccessTests(TestCase):
    def setUp(self):
        self.assessor = User.objects.create_user(username="assessor_test", password="test-password-123", role="assessor")
        self.owner_user = User.objects.create_user(username="owner_test", password="test-password-123", role="taxpayer")
        self.taxpayer = Taxpayer.objects.create(full_name="Demo Owner", user=self.owner_user)
        self.other_taxpayer = Taxpayer.objects.create(full_name="Other Owner")
        self.owned_property = Property.objects.create(parcel_id="TEST-001", owner=self.taxpayer, barangay="Poblacion")
        self.other_property = Property.objects.create(parcel_id="TEST-002", owner=self.other_taxpayer, barangay="San Juan")

    def test_login_required_for_dashboard(self):
        response = self.client.get(reverse("dashboard"))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("login"), response.url)

    def test_taxpayer_only_sees_linked_property(self):
        self.client.login(username="owner_test", password="test-password-123")
        response = self.client.get(reverse("property_list"))
        self.assertContains(response, "TEST-001")
        self.assertNotContains(response, "TEST-002")

    def test_assessor_can_open_add_property_form(self):
        self.client.login(username="assessor_test", password="test-password-123")
        response = self.client.get(reverse("property_create"))
        self.assertEqual(response.status_code, 200)

    def test_taxpayer_cannot_open_add_property_form(self):
        self.client.login(username="owner_test", password="test-password-123")
        response = self.client.get(reverse("property_create"))
        self.assertEqual(response.status_code, 403)
