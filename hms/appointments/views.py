from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.db import transaction
from django.utils import timezone

from .models import Availability, Booking
from users.models import User


def patient_dashboard(request):
    """
    TEMP MODE:
    - No login required
    - Shows all future, unbooked slots
    """

    today = timezone.now().date()

    slots = Availability.objects.filter(
        date__gte=today,
        is_booked=False
    ).select_related('doctor')

    return render(request, 'patient_dashboard.html', {
        'slots': slots
    })


def book_slot(request, slot_id):
    """
    TEMP MODE:
    - No login required
    - Assigns booking to first patient user found
    """

    patient = User.objects.filter(role='patient').first()
    if not patient:
        return HttpResponse("No patient user found. Please create a patient user in admin.")

    with transaction.atomic():
        slot = Availability.objects.select_for_update().get(id=slot_id)

        if slot.is_booked:
            return HttpResponse("Slot already booked")

        slot.is_booked = True
        slot.save()

        Booking.objects.create(
            doctor=slot.doctor,
            patient=patient,
            availability=slot
        )

    return redirect('/patient/')

