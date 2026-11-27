from django.urls import path
from . import views

urlpatterns = [
    path("", views.property_list, name="property_list"),
    path("map/", views.property_map, name="property_map"),
    path("new/", views.property_create, name="property_create"),
    path("export/csv/", views.export_properties_csv, name="property_export_csv"),
    path("<int:pk>/", views.property_detail, name="property_detail"),
    path("<int:pk>/edit/", views.property_update, name="property_update"),
    path("<int:pk>/assessments/new/", views.assessment_create, name="assessment_create"),
]
