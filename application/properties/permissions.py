from django.core.exceptions import PermissionDenied
from .models import Property


def require_assessor(user):
    if not user.is_authenticated or not user.is_assessor:
        raise PermissionDenied("Only an administrator or assessor may perform this action.")


def visible_properties(user):
    queryset = Property.objects.select_related("owner", "created_by")
    if user.is_superuser or user.can_view_all_properties:
        return queryset
    if user.role == "taxpayer":
        return queryset.filter(owner__user=user)
    return queryset.none()
