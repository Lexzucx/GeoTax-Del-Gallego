from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render
from properties.models import Property, AuditLog
from properties.permissions import visible_properties

@login_required
def dashboard(request):
    queryset = visible_properties(request.user)
    status_counts = queryset.values("status").annotate(total=Count("id"))
    counts = {row["status"]: row["total"] for row in status_counts}
    recent = queryset.select_related("owner").order_by("-updated_at")[:6]
    activities = AuditLog.objects.select_related("performed_by")[:6] if request.user.is_superuser or request.user.role != "taxpayer" else []
    return render(request, "core/dashboard.html", {
        "total_properties": queryset.count(),
        "verified_count": counts.get("verified", 0),
        "review_count": counts.get("for_review", 0),
        "update_count": counts.get("needs_update", 0),
        "recent_properties": recent,
        "activities": activities,
    })
