
# ------------ views.py --------------
from django.shortcuts import render, get_object_or_404
from .models import Doctor, Appointment
from datetime import datetime, date, time, timedelta

def home(request):
    return render(request, 'appointment/home.html')

def branches(request):
    doctors = Doctor.objects.all()
    return render(request, 'appointment/branches.html', {'doctors': doctors})

def select_date(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    today = date.today()
    next_7_days = [today + timedelta(days=i) for i in range(7)]
    return render(request, 'appointment/select_date.html', {'doctor': doctor, 'dates': next_7_days})

def slots(request, doctor_id, selected_date):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    date_obj = datetime.strptime(selected_date, "%Y-%m-%d").date()
    start = datetime.combine(date_obj, time(9, 0))
    end = datetime.combine(date_obj, time(21, 0))

    slots = []
    while start < end:
        slot_time = start.time()
        booked = Appointment.objects.filter(doctor=doctor, date=date_obj, time=slot_time).exists()
        slots.append((slot_time.strftime('%H:%M'), booked))
        start += timedelta(minutes=10)

    return render(request, 'appointment/slots.html', {'doctor': doctor, 'slots': slots, 'date': date_obj})

def patient_form(request, doctor_id, slot_time, selected_date):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    date_obj = datetime.strptime(selected_date, "%Y-%m-%d").date()
    slot_time = datetime.strptime(slot_time, "%H:%M").time()

    if request.method == 'POST':
        name = request.POST['name']
        age = int(request.POST['age'])
        phone = request.POST['phone']
        email = request.POST['email']
        problem = request.POST['problem']

        Appointment.objects.create(
            doctor=doctor,
            date=date_obj,
            time=slot_time,
            patient_name=name,
            patient_age=age,
            phone=phone,
            email=email,
            problem_description=problem
        )

        return render(request, 'appointment/confirmation.html', {
            'name': name,
            'doctor': doctor,
            'date': date_obj,
            'time': slot_time,
            'email': email,
            'phone': phone
        })

    return render(request, 'appointment/patient_form.html', {'doctor': doctor, 'slot_time': slot_time, 'date': date_obj})