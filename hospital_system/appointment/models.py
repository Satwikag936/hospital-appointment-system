
# ------------ models.py --------------
from django.db import models

class Doctor(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)

    def _str_(self):
        return f"Dr. {self.name} - {self.specialization}"

class Appointment(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    date = models.DateField()
    time = models.TimeField()
    patient_name = models.CharField(max_length=100)
    patient_age = models.IntegerField()
    phone = models.CharField(max_length=15)
    email = models.EmailField()
    problem_description = models.TextField()