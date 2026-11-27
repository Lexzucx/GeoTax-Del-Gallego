import csv
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db import IntegrityError
from django.db.models import Q
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import PropertyForm, AssessmentForm
from .models import Property, PropertyAssessment, AuditLog
from .permissions import require_assessor, visible_properties

@login_required
def property_list(request):
    properties = visible_properties(request.user)
    query = request.GET.get("q", "").strip()
    status = request.GET.get("status", "").strip()
    barangay = request.GET.get("barangay", "").strip()
    if query:
        properties = properties.filter(
            Q(parcel_id__icontains=query) | Q(owner__full_name__icontains=query)
            | Q(street_address__icontains=query) | Q(barangay__icontains=query)
        )
    if status:
        properties = properties.filter(status=status)
    if barangay:
        properties = properties.filter(barangay__iexact=barangay)
    barangays = visible_properties(request.user).values_list("barangay", flat=True).distinct().order_by("barangay")
    return render(request, "properties/property_list.html", {
        "properties": properties, "query": query, "selected_status": status,
        "selected_barangay": barangay, "statuses": Property.RecordStatus.choices,
        "barangays": barangays,
    })

@login_required
def property_detail(request, pk):
    prop = get_object_or_404(visible_properties(request.user), pk=pk)
    assessments = prop.assessments.select_related("prepared_by")
    return render(request, "properties/property_detail.html", {"property": prop, "assessments": assessments})

@login_required
def property_create(request):
    require_assessor(request.user)
    form = PropertyForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        prop = form.save(commit=False)
        prop.created_by = request.user
        prop.save()
        AuditLog.objects.create(performed_by=request.user, action="Created property record", object_reference=prop.parcel_id)
        messages.success(request, f"Property record {prop.parcel_id} was created.")
        return redirect("property_detail", pk=prop.pk)
    return render(request, "properties/property_form.html", {"form": form, "page_title": "Add property record"})

@login_required
def property_update(request, pk):
    require_assessor(request.user)
    prop = get_object_or_404(Property, pk=pk)
    form = PropertyForm(request.POST or None, instance=prop)
    if request.method == "POST" and form.is_valid():
        form.save()
        AuditLog.objects.create(performed_by=request.user, action="Updated property record", object_reference=prop.parcel_id)
        messages.success(request, f"Property record {prop.parcel_id} was updated.")
        return redirect("property_detail", pk=prop.pk)
    return render(request, "properties/property_form.html", {"form": form, "page_title": "Edit property record", "property": prop})

@login_required
def assessment_create(request, pk):
    require_assessor(request.user)
    prop = get_object_or_404(Property, pk=pk)
    form = AssessmentForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        assessment = form.save(commit=False)
        assessment.property = prop
        assessment.prepared_by = request.user
        try:
            assessment.save()
        except IntegrityError:
            form.add_error("assessment_year", "An assessment for this property and year already exists.")
        else:
            if assessment.market_value is not None:
                prop.market_value = assessment.market_value
            if assessment.assessed_value is not None:
                prop.assessed_value = assessment.assessed_value
            prop.save(update_fields=["market_value", "assessed_value", "updated_at"])
            AuditLog.objects.create(performed_by=request.user, action="Added property assessment", object_reference=f"{prop.parcel_id} / {assessment.assessment_year}")
            messages.success(request, "Assessment information was saved.")
            return redirect("property_detail", pk=prop.pk)
    return render(request, "properties/assessment_form.html", {"form": form, "property": prop})

@login_required
def property_map(request):
    points = []
    for prop in visible_properties(request.user).filter(latitude__isnull=False, longitude__isnull=False):
        points.append({
            "parcel_id": prop.parcel_id,
            "owner": prop.owner.full_name,
            "barangay": prop.barangay,
            "address": prop.street_address,
            "status": prop.get_status_display(),
            "lat": float(prop.latitude),
            "lng": float(prop.longitude),
            "url": f"/properties/{prop.pk}/",
        })
    return render(request, "properties/property_map.html", {"map_points": points})

@login_required
def export_properties_csv(request):
    if not (request.user.is_superuser or request.user.role in {"administrator", "assessor", "treasurer", "management"}):
        raise PermissionDenied("You are not allowed to export the property register.")
    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="geotax-property-register.csv"'
    writer = csv.writer(response)
    writer.writerow(["Parcel ID", "Owner", "Barangay", "Address", "Property Type", "Land Area (sqm)", "Market Value", "Assessed Value", "Status"])
    for prop in visible_properties(request.user):
        writer.writerow([prop.parcel_id, prop.owner.full_name, prop.barangay, prop.street_address,
                         prop.get_property_type_display(), prop.land_area_sqm, prop.market_value,
                         prop.assessed_value, prop.get_status_display()])
    AuditLog.objects.create(performed_by=request.user, action="Exported property register")
    return response
