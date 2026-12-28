from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('a-propos/', views.about, name='about'),
    path('services/', views.services, name='services'),
    path('medecins/', views.doctors, name='doctors'),
    path('medecins/<int:pk>/', views.doctor_detail, name='doctor_detail'),
    path('rendez-vous/', views.book_appointment, name='appointment'),
    path('rendez-vous/succes/<int:pk>/', views.appointment_success, name='appointment_success'),
    path('contact/', views.contact, name='contact'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('dashboard/rendez-vous/', views.dashboard_appointments, name='dashboard_appointments'),
    path('dashboard/rendez-vous/<int:pk>/', views.dashboard_appointment_detail, name='dashboard_appointment_detail'),
    path('dashboard/rendez-vous/<int:pk>/supprimer/', views.dashboard_appointment_delete, name='dashboard_appointment_delete'),
    path('dashboard/medecins/', views.dashboard_doctors, name='dashboard_doctors'),
    path('dashboard/medecins/ajouter/', views.dashboard_doctor_create, name='dashboard_doctor_create'),
    path('dashboard/medecins/<int:pk>/modifier/', views.dashboard_doctor_update, name='dashboard_doctor_update'),
    path('dashboard/medecins/<int:pk>/supprimer/', views.dashboard_doctor_delete, name='dashboard_doctor_delete'),
    path('dashboard/specialites/', views.dashboard_specialties, name='dashboard_specialties'),
    path('dashboard/specialites/ajouter/', views.dashboard_specialty_create, name='dashboard_specialty_create'),
    path('dashboard/specialites/<int:pk>/modifier/', views.dashboard_specialty_update, name='dashboard_specialty_update'),
    path('dashboard/specialites/<int:pk>/supprimer/', views.dashboard_specialty_delete, name='dashboard_specialty_delete'),
    path('dashboard/messages/', views.dashboard_messages, name='dashboard_messages'),
    path('dashboard/messages/<int:pk>/', views.dashboard_message_detail, name='dashboard_message_detail'),
    path('dashboard/messages/<int:pk>/supprimer/', views.dashboard_message_delete, name='dashboard_message_delete'),
]
