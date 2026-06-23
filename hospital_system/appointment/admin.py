

from django.contrib import admin
from .models import Doctor, Appointment  # include both models

admin.site.register(Doctor)
admin.site.register(Appointment)