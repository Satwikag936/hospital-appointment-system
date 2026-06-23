from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('branches/', views.branches, name='branch_list'),
    path('select_date/<int:doctor_id>/', views.select_date, name='select_date'),
    path('slots/<int:doctor_id>/<str:selected_date>/', views.slots, name='slots'),
    path('book/<int:doctor_id>/<str:slot_time>/<str:selected_date>/', views.patient_form, name='patient_form'),
]