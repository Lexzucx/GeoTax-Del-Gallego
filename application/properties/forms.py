from django import forms
from .models import Property, PropertyAssessment

class StyledModelForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            existing = field.widget.attrs.get("class", "")
            field.widget.attrs["class"] = (existing + " form-control").strip()

class PropertyForm(StyledModelForm):
    class Meta:
        model = Property
        fields = [
            "parcel_id", "owner", "barangay", "street_address", "property_type",
            "land_area_sqm", "market_value", "assessed_value", "latitude", "longitude",
            "status", "title_or_declaration_reference", "notes",
        ]
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 3}),
            "land_area_sqm": forms.NumberInput(attrs={"step": "0.01"}),
            "market_value": forms.NumberInput(attrs={"step": "0.01"}),
            "assessed_value": forms.NumberInput(attrs={"step": "0.01"}),
            "latitude": forms.NumberInput(attrs={"step": "0.000001", "placeholder": "Optional demo coordinate"}),
            "longitude": forms.NumberInput(attrs={"step": "0.000001", "placeholder": "Optional demo coordinate"}),
        }

class AssessmentForm(StyledModelForm):
    class Meta:
        model = PropertyAssessment
        fields = ["assessment_year", "market_value", "assessed_value", "assessment_reference", "remarks"]
        widgets = {
            "assessment_year": forms.NumberInput(attrs={"min": "2000", "max": "2100"}),
            "market_value": forms.NumberInput(attrs={"step": "0.01"}),
            "assessed_value": forms.NumberInput(attrs={"step": "0.01"}),
            "remarks": forms.Textarea(attrs={"rows": 3}),
        }
