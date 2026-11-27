from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMINISTRATOR = "administrator", "Administrator"
        ASSESSOR = "assessor", "Assessor / Assessor Staff"
        TREASURER = "treasurer", "Treasurer / Tax Staff"
        MANAGEMENT = "management", "Officials / Management"
        TAXPAYER = "taxpayer", "Property Owner / Taxpayer"

    role = models.CharField(max_length=20, choices=Role.choices, default=Role.TAXPAYER)

    @property
    def is_assessor(self):
        return self.is_superuser or self.role in {self.Role.ADMINISTRATOR, self.Role.ASSESSOR}

    @property
    def can_view_all_properties(self):
        return self.is_superuser or self.role in {
            self.Role.ADMINISTRATOR, self.Role.ASSESSOR,
            self.Role.TREASURER, self.Role.MANAGEMENT,
        }

    def __str__(self):
        return self.get_full_name() or self.username
