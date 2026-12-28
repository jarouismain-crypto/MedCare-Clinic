from datetime import date, timedelta
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from .forms import (
    AppointmentForm,
    AppointmentStatusForm,
    ContactForm,
    DoctorForm,
    SpecialtyForm,
)
from .models import Appointment, ContactMessage, Doctor, Specialty


def staff_required(view_func):
    return user_passes_test(lambda user: user.is_authenticated and user.is_staff)(view_func)


def shift_month(month_start, offset):
    """Return the first day of a month shifted by offset months."""
    month_index = month_start.year * 12 + (month_start.month - 1) + offset
    year, month_zero_based = divmod(month_index, 12)
    return month_start.replace(year=year, month=month_zero_based + 1, day=1)


def home(request):
    specialties = Specialty.objects.annotate(doctor_count=Count('doctors')).all()[:6]
    featured_doctors = Doctor.objects.filter(is_active=True).select_related('specialty')[:4]
    stats = {
        'doctors': Doctor.objects.filter(is_active=True).count(),
        'specialties': Specialty.objects.count(),
        'patients': Appointment.objects.values('email').distinct().count(),
        'experience': 12,
    }
    return render(request, 'core/home.html', {
        'specialties': specialties,
        'featured_doctors': featured_doctors,
        'stats': stats,
    })


def about(request):
    return render(request, 'core/about.html')


def services(request):
    specialties = Specialty.objects.annotate(doctor_count=Count('doctors')).all()
    return render(request, 'core/services.html', {'specialties': specialties})


def doctors(request):
    doctors_qs = Doctor.objects.filter(is_active=True).select_related('specialty')
    specialties = Specialty.objects.all()
    query = request.GET.get('q', '').strip()
    specialty_id = request.GET.get('specialty', '').strip()
    if query:
        doctors_qs = doctors_qs.filter(
            Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(specialty__name__icontains=query)
        )
    if specialty_id:
        doctors_qs = doctors_qs.filter(specialty_id=specialty_id)
    return render(request, 'core/doctors.html', {
        'doctors': doctors_qs,
        'specialties': specialties,
        'query': query,
        'selected_specialty': specialty_id,
    })


def doctor_detail(request, pk):
    doctor = get_object_or_404(Doctor.objects.select_related('specialty'), pk=pk, is_active=True)
    related = Doctor.objects.filter(specialty=doctor.specialty, is_active=True).exclude(pk=pk)[:3]
    return render(request, 'core/doctor_detail.html', {'doctor': doctor, 'related': related})


def book_appointment(request):
    initial = {}
    doctor_id = request.GET.get('doctor')
    if doctor_id:
        initial['doctor'] = doctor_id
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save()
            messages.success(request, 'Votre demande de rendez-vous a été enregistrée.')
            return redirect('appointment_success', pk=appointment.pk)
    else:
        form = AppointmentForm(initial=initial)
    return render(request, 'core/appointment.html', {'form': form})


def appointment_success(request, pk):
    appointment = get_object_or_404(Appointment.objects.select_related('doctor', 'doctor__specialty'), pk=pk)
    return render(request, 'core/appointment_success.html', {'appointment': appointment})


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Votre message a été envoyé. Nous vous répondrons rapidement.')
            return redirect('contact')
    else:
        form = ContactForm()
    return render(request, 'core/contact.html', {'form': form})


@staff_required
def dashboard(request):
    today = timezone.localdate()
    start_month = today.replace(day=1)
    status_counts = dict(
        Appointment.objects.values('status')
        .annotate(total=Count('id'))
        .values_list('status', 'total')
    )
    latest_appointments = Appointment.objects.select_related('doctor').all()[:7]
    upcoming = Appointment.objects.filter(
        appointment_date__gte=today,
        status__in=['pending', 'confirmed'],
    ).count()
    monthly_data = []
    for offset in range(-5, 1):
        month = shift_month(start_month, offset)
        next_month = shift_month(month, 1)
        monthly_data.append({
            'label': month.strftime('%b'),
            'value': Appointment.objects.filter(
                created_at__date__gte=month,
                created_at__date__lt=next_month,
            ).count(),
        })
    return render(request, 'dashboard/index.html', {
        'doctor_count': Doctor.objects.filter(is_active=True).count(),
        'appointment_count': Appointment.objects.count(),
        'today_count': Appointment.objects.filter(appointment_date=today).count(),
        'upcoming_count': upcoming,
        'message_count': ContactMessage.objects.filter(is_read=False).count(),
        'status_counts': status_counts,
        'latest_appointments': latest_appointments,
        'monthly_data': monthly_data,
    })


@staff_required
def dashboard_appointments(request):
    appointments = Appointment.objects.select_related('doctor', 'doctor__specialty')
    query = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()
    if query:
        appointments = appointments.filter(
            Q(full_name__icontains=query)
            | Q(email__icontains=query)
            | Q(phone__icontains=query)
            | Q(doctor__last_name__icontains=query)
        )
    if status:
        appointments = appointments.filter(status=status)
    return render(request, 'dashboard/appointments.html', {
        'appointments': appointments,
        'query': query,
        'status': status,
        'status_choices': Appointment.STATUS_CHOICES,
    })


@staff_required
def dashboard_appointment_detail(request, pk):
    appointment = get_object_or_404(Appointment.objects.select_related('doctor'), pk=pk)
    if request.method == 'POST':
        form = AppointmentStatusForm(request.POST, instance=appointment)
        if form.is_valid():
            form.save()
            messages.success(request, 'Le rendez-vous a été mis à jour.')
            return redirect('dashboard_appointment_detail', pk=pk)
    else:
        form = AppointmentStatusForm(instance=appointment)
    return render(request, 'dashboard/appointment_detail.html', {
        'appointment': appointment,
        'form': form,
    })


@staff_required
def dashboard_appointment_delete(request, pk):
    appointment = get_object_or_404(Appointment, pk=pk)
    if request.method == 'POST':
        appointment.delete()
        messages.success(request, 'Le rendez-vous a été supprimé.')
        return redirect('dashboard_appointments')
    return render(request, 'dashboard/confirm_delete.html', {
        'object': appointment,
        'object_label': 'ce rendez-vous',
        'cancel_url': 'dashboard_appointments',
    })


@staff_required
def dashboard_doctors(request):
    doctors_qs = Doctor.objects.select_related('specialty').all()
    query = request.GET.get('q', '').strip()
    if query:
        doctors_qs = doctors_qs.filter(
            Q(first_name__icontains=query)
            | Q(last_name__icontains=query)
            | Q(specialty__name__icontains=query)
        )
    return render(request, 'dashboard/doctors.html', {'doctors': doctors_qs, 'query': query})


@staff_required
def dashboard_doctor_create(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        doctor = form.save()
        messages.success(request, f'{doctor.full_name} a été ajouté.')
        return redirect('dashboard_doctors')
    return render(request, 'dashboard/form.html', {
        'form': form,
        'title': 'Ajouter un médecin',
        'cancel_url': 'dashboard_doctors',
    })


@staff_required
def dashboard_doctor_update(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    form = DoctorForm(request.POST or None, instance=doctor)
    if form.is_valid():
        form.save()
        messages.success(request, 'Les informations du médecin ont été mises à jour.')
        return redirect('dashboard_doctors')
    return render(request, 'dashboard/form.html', {
        'form': form,
        'title': f'Modifier {doctor.full_name}',
        'cancel_url': 'dashboard_doctors',
    })


@staff_required
def dashboard_doctor_delete(request, pk):
    doctor = get_object_or_404(Doctor, pk=pk)
    if request.method == 'POST':
        try:
            doctor.delete()
            messages.success(request, 'Le médecin a été supprimé.')
        except Exception:
            messages.error(request, 'Impossible de supprimer ce médecin car il possède des rendez-vous.')
        return redirect('dashboard_doctors')
    return render(request, 'dashboard/confirm_delete.html', {
        'object': doctor,
        'object_label': 'ce médecin',
        'cancel_url': 'dashboard_doctors',
    })


@staff_required
def dashboard_specialties(request):
    specialties = Specialty.objects.annotate(doctor_count=Count('doctors')).all()
    return render(request, 'dashboard/specialties.html', {'specialties': specialties})


@staff_required
def dashboard_specialty_create(request):
    form = SpecialtyForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'La spécialité a été ajoutée.')
        return redirect('dashboard_specialties')
    return render(request, 'dashboard/form.html', {
        'form': form,
        'title': 'Ajouter une spécialité',
        'cancel_url': 'dashboard_specialties',
    })


@staff_required
def dashboard_specialty_update(request, pk):
    specialty = get_object_or_404(Specialty, pk=pk)
    form = SpecialtyForm(request.POST or None, instance=specialty)
    if form.is_valid():
        form.save()
        messages.success(request, 'La spécialité a été mise à jour.')
        return redirect('dashboard_specialties')
    return render(request, 'dashboard/form.html', {
        'form': form,
        'title': f'Modifier {specialty.name}',
        'cancel_url': 'dashboard_specialties',
    })


@staff_required
def dashboard_specialty_delete(request, pk):
    specialty = get_object_or_404(Specialty, pk=pk)
    if request.method == 'POST':
        try:
            specialty.delete()
            messages.success(request, 'La spécialité a été supprimée.')
        except Exception:
            messages.error(request, 'Impossible de supprimer une spécialité utilisée par un médecin.')
        return redirect('dashboard_specialties')
    return render(request, 'dashboard/confirm_delete.html', {
        'object': specialty,
        'object_label': 'cette spécialité',
        'cancel_url': 'dashboard_specialties',
    })


@staff_required
def dashboard_messages(request):
    contact_messages = ContactMessage.objects.all()
    return render(request, 'dashboard/messages.html', {'contact_messages': contact_messages})


@staff_required
def dashboard_message_detail(request, pk):
    contact_message = get_object_or_404(ContactMessage, pk=pk)
    if not contact_message.is_read:
        contact_message.is_read = True
        contact_message.save(update_fields=['is_read'])
    return render(request, 'dashboard/message_detail.html', {'contact_message': contact_message})


@staff_required
def dashboard_message_delete(request, pk):
    contact_message = get_object_or_404(ContactMessage, pk=pk)
    if request.method == 'POST':
        contact_message.delete()
        messages.success(request, 'Le message a été supprimé.')
        return redirect('dashboard_messages')
    return render(request, 'dashboard/confirm_delete.html', {
        'object': contact_message,
        'object_label': 'ce message',
        'cancel_url': 'dashboard_messages',
    })
