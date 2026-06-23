# Hospital Appointment System 🏥

A hospital appointment booking system built with Django and Python.  
Built during APSSDC Internship (May–July 2025).

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)

---

## 📌 Features

- 🏥 **Browse Doctors** — View all available doctors and specializations
- 📅 **Date Selection** — Pick from next 7 available appointment dates
- ⏰ **Auto Slot Generation** — 72 time slots per day (9AM–9PM, every 10 mins)
- 🔒 **Conflict Checking** — Booked slots marked unavailable in real time
- 📋 **Patient Form** — Fill details and confirm appointment
- ✅ **Confirmation Page** — Booking summary shown after successful booking
- 🛠️ **Django Admin** — Staff can manage doctors and appointments via admin panel

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | Django 5.2 |
| Language | Python |
| Database | SQLite3 (development) |
| Architecture | MVT — Models, Views, Templates |
| ORM | Django ORM (built-in) |
| Admin | Django Admin Panel |

---

## 🏗️ Architecture

URL Request

↓

urls.py (URL routing)

↓

views.py (business logic)

↓

models.py (Django ORM → SQLite)

↓

templates/ (HTML response)


---

## 🗄️ Database Models

**Doctor**
```python
name = models.CharField(max_length=100)
specialization = models.CharField(max_length=100)
```

**Appointment**
```python
doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
date = models.DateField()
time = models.TimeField()
patient_name, patient_age, phone, email, problem_description
```

---

## ⚙️ Core Logic — Slot Generation

Auto-generates 72 ten-minute slots per day using Python's `timedelta`:

```python
start = datetime.combine(date_obj, time(9, 0))   # 9:00 AM
end   = datetime.combine(date_obj, time(21, 0))  # 9:00 PM

while start < end:
    booked = Appointment.objects.filter(
        doctor=doctor, date=date_obj, time=start.time()
    ).exists()
    slots.append((start.strftime('%H:%M'), booked))
    start += timedelta(minutes=10)
```

---

## 🚀 Getting Started Locally

### Prerequisites
- Python 3.10+
- pip

### Setup

```bash
cd hospital_system
pip install django
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

Visit `http://127.0.0.1:8000/`

### Add Doctors via Admin Panel
Visit `http://127.0.0.1:8000/admin/` and login with superuser credentials to add doctors.

---

## 📁 Project Structure

hospital-appointment-system/

├── hospital_system/

│   ├── appointment/

│   │   ├── models.py        # Doctor, Appointment models

│   │   ├── views.py         # Business logic + slot generation

│   │   ├── urls.py          # URL patterns

│   │   ├── admin.py         # Admin registration

│   │   └── templates/       # HTML pages

│   ├── hospital_system/

│   │   ├── settings.py      # Django configuration

│   │   └── urls.py          # Root URL config

│   └── manage.py

└── README.md

---

## 👩‍💻 Author

**Aiswarya Satwika Gannavarapu**  
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Satwika-blue?logo=linkedin)](https://linkedin.com/in/aiswarya-satwika-gannavarapu)
[![GitHub](https://img.shields.io/badge/GitHub-Satwikag936-black?logo=github)](https://github.com/Satwikag936)
