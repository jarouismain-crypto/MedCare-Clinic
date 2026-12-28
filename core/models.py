from django.core.validators import MinValueValidator
from django.db import models


class Specialty(models.Model):
    name = models.CharField('Nom', max_length=120, unique=True)
    icon = models.CharField('Icône Bootstrap', max_length=50, default='heart-pulse')
    description = models.TextField('Description', blank=True)
    color = models.CharField('Couleur', max_length=20, default='#0d6efd')

    class Meta:
        verbose_name = 'Spécialité'
        verbose_name_plural = 'Spécialités'
        ordering = ['name']

    def __str__(self):
        return self.name


class Doctor(models.Model):
    first_name = models.CharField('Prénom', max_length=80)
    last_name = models.CharField('Nom', max_length=80)
    specialty = models.ForeignKey(
        Specialty,
        on_delete=models.PROTECT,
        related_name='doctors',
        verbose_name='Spécialité',
    )
    email = models.EmailField('E-mail', unique=True)
    phone = models.CharField('Téléphone', max_length=30)
    bio = models.TextField('Biographie')
    experience_years = models.PositiveIntegerField(
        "Années d'expérience", default=1, validators=[MinValueValidator(1)]
    )
    consultation_fee = models.DecimalField(
        'Tarif consultation (DH)', max_digits=8, decimal_places=2, default=300
    )
    available_days = models.CharField(
        'Jours disponibles', max_length=120, default='Lun - Ven'
    )
    photo_url = models.URLField('URL de la photo', blank=True)
    is_active = models.BooleanField('Actif', default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Médecin'
        verbose_name_plural = 'Médecins'
        ordering = ['last_name', 'first_name']

    @property
    def full_name(self):
        return f'Dr {self.first_name} {self.last_name}'

    def __str__(self):
        return self.full_name


class Appointment(models.Model):
    STATUS_CHOICES = [
        ('pending', 'En attente'),
        ('confirmed', 'Confirmé'),
        ('completed', 'Terminé'),
        ('cancelled', 'Annulé'),
    ]

    TIME_CHOICES = [
        ('09:00', '09:00'), ('09:30', '09:30'), ('10:00', '10:00'),
        ('10:30', '10:30'), ('11:00', '11:00'), ('11:30', '11:30'),
        ('14:00', '14:00'), ('14:30', '14:30'), ('15:00', '15:00'),
        ('15:30', '15:30'), ('16:00', '16:00'), ('16:30', '16:30'),
    ]

    full_name = models.CharField('Nom complet', max_length=150)
    email = models.EmailField('E-mail')
    phone = models.CharField('Téléphone', max_length=30)
    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.PROTECT,
        related_name='appointments',
        verbose_name='Médecin',
    )
    appointment_date = models.DateField('Date')
    appointment_time = models.CharField('Heure', max_length=5, choices=TIME_CHOICES)
    reason = models.TextField('Motif de consultation')
    status = models.CharField(
        'Statut', max_length=20, choices=STATUS_CHOICES, default='pending'
    )
    admin_notes = models.TextField('Notes internes', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Rendez-vous'
        verbose_name_plural = 'Rendez-vous'
        ordering = ['-appointment_date', '-appointment_time']
        constraints = [
            models.UniqueConstraint(
                fields=['doctor', 'appointment_date', 'appointment_time'],
                name='unique_doctor_slot',
            )
        ]

    def __str__(self):
        return f'{self.full_name} - {self.doctor} - {self.appointment_date}'


class ContactMessage(models.Model):
    name = models.CharField('Nom', max_length=120)
    email = models.EmailField('E-mail')
    phone = models.CharField('Téléphone', max_length=30, blank=True)
    subject = models.CharField('Sujet', max_length=180)
    message = models.TextField('Message')
    is_read = models.BooleanField('Lu', default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Message'
        verbose_name_plural = 'Messages'
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.subject}'
