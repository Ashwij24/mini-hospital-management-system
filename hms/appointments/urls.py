from django.urls import path
from django.shortcuts import redirect
from .views import patient_dashboard, book_slot, doctor_dashboard

urlpatterns = [
    # Patient root → dashboard
    path("", lambda request: redirect("patient_dashboard")),

    # Patient dashboard & booking
    path("dashboard/", patient_dashboard, name="patient_dashboard"),
    path("book/<int:slot_id>/", book_slot, name="book_slot"),

    # Doctor dashboard
    path("doctor/dashboard/", doctor_dashboard, name="doctor_dashboard"),
]
