from datetime import date
from django import forms
from django.core.exceptions import ValidationError
from .models import Appointment, ContactMessage, Doctor, Specialty


class BootstrapFormMixin:
    def apply_bootstrap(self):
        for field in self.fields.values():
            css_class = 'form-select' if isinstance(field.widget, forms.Select) else 'form-control'
            current = field.widget.attrs.get('class', '')
            field.widget.attrs['class'] = f'{current} {css_class}'.strip()
            field.widget.attrs.setdefault('placeholder', field.label)


class AppointmentForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Appointment
        fields = [
            'full_name', 'email', 'phone', 'doctor',
            'appointment_date', 'appointment_time', 'reason',
        ]
        widgets = {
            'appointment_date': forms.DateInput(attrs={'type': 'date'}),
            'reason': forms.Textarea(attrs={'rows': 4}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['doctor'].queryset = Doctor.objects.filter(is_active=True).select_related('specialty')
        self.fields['doctor'].empty_label = 'Choisissez un médecin'
        self.fields['appointment_time'].choices = [('', 'Choisissez une heure')] + list(Appointment.TIME_CHOICES)
        self.apply_bootstrap()

    def clean_appointment_date(self):
        selected_date = self.cleaned_data['appointment_date']
        if selected_date < date.today():
            raise ValidationError('Veuillez choisir une date future.')
        if selected_date.weekday() == 6:
            raise ValidationError('La clinique est fermée le dimanche.')
        return selected_date

    def clean(self):
        cleaned_data = super().clean()
        doctor = cleaned_data.get('doctor')
        appointment_date = cleaned_data.get('appointment_date')
        appointment_time = cleaned_data.get('appointment_time')
        if doctor and appointment_date and appointment_time:
            conflict = Appointment.objects.filter(
                doctor=doctor,
                appointment_date=appointment_date,
                appointment_time=appointment_time,
            )
            if self.instance.pk:
                conflict = conflict.exclude(pk=self.instance.pk)
            if conflict.exists():
                self.add_error('appointment_time', 'Ce créneau est déjà réservé. Choisissez une autre heure.')
        return cleaned_data


class ContactForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = ContactMessage
        fields = ['name', 'email', 'phone', 'subject', 'message']
        widgets = {'message': forms.Textarea(attrs={'rows': 5})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_bootstrap()


class DoctorForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Doctor
        fields = [
            'first_name', 'last_name', 'specialty', 'email', 'phone', 'bio',
            'experience_years', 'consultation_fee', 'available_days',
            'photo_url', 'is_active',
        ]
        widgets = {'bio': forms.Textarea(attrs={'rows': 5})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_bootstrap()
        self.fields['is_active'].widget.attrs['class'] = 'form-check-input'


class SpecialtyForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Specialty
        fields = ['name', 'icon', 'description', 'color']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4}),
            'color': forms.TextInput(attrs={'type': 'color'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_bootstrap()


class AppointmentStatusForm(BootstrapFormMixin, forms.ModelForm):
    class Meta:
        model = Appointment
        fields = ['status', 'admin_notes']
        widgets = {'admin_notes': forms.Textarea(attrs={'rows': 4})}

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_bootstrap()
