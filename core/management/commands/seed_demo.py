from datetime import timedelta
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone
from core.models import Appointment, ContactMessage, Doctor, Specialty


class Command(BaseCommand):
    help = 'Crée les données de démonstration MedCare.'

    def handle(self, *args, **options):
        specialties_data = [
            ('Cardiologie', 'heart-pulse', 'Prévention, diagnostic et suivi des maladies cardiovasculaires.', '#e63946'),
            ('Dermatologie', 'bandaid', 'Soins de la peau, des cheveux et des ongles.', '#ff8c42'),
            ('Pédiatrie', 'emoji-smile', 'Suivi médical complet des nourrissons, enfants et adolescents.', '#6c63ff'),
            ('Médecine générale', 'clipboard2-pulse', 'Consultations, prévention et orientation médicale.', '#2a9d8f'),
            ('Ophtalmologie', 'eye', 'Diagnostic et traitement des troubles de la vision.', '#457b9d'),
            ('Dentisterie', 'emoji-grin', 'Soins dentaires, prévention et esthétique du sourire.', '#00b4d8'),
        ]
        specialties = {}
        for name, icon, description, color in specialties_data:
            specialty, _ = Specialty.objects.update_or_create(
                name=name,
                defaults={'icon': icon, 'description': description, 'color': color},
            )
            specialties[name] = specialty

        doctors_data = [
            ('Sara', 'El Mansouri', 'Cardiologie', 'sara@medcare.ma', '+212 6 12 34 56 01', 11, 450, 'Lun, Mer, Ven', 'Médecin cardiologue spécialisée dans la prévention cardiovasculaire et le suivi personnalisé des patients.', 'https://images.unsplash.com/photo-1559839734-2b71ea197ec2?auto=format&fit=crop&w=900&q=80'),
            ('Youssef', 'Benali', 'Médecine générale', 'youssef@medcare.ma', '+212 6 12 34 56 02', 8, 300, 'Lun - Sam', 'Médecin généraliste attentif, orienté prévention et accompagnement familial.', 'https://images.unsplash.com/photo-1612349317150-e413f6a5b16d?auto=format&fit=crop&w=900&q=80'),
            ('Nadia', 'Alaoui', 'Pédiatrie', 'nadia@medcare.ma', '+212 6 12 34 56 03', 9, 350, 'Mar, Jeu, Sam', 'Pédiatre spécialisée dans le développement et la santé globale de l’enfant.', 'https://images.unsplash.com/photo-1594824476967-48c8b964273f?auto=format&fit=crop&w=900&q=80'),
            ('Omar', 'Tazi', 'Dermatologie', 'omar@medcare.ma', '+212 6 12 34 56 04', 7, 400, 'Lun, Mar, Jeu', 'Dermatologue spécialisé dans les traitements médicaux et esthétiques de la peau.', 'https://images.unsplash.com/photo-1582750433449-648ed127bb54?auto=format&fit=crop&w=900&q=80'),
            ('Amal', 'Berrada', 'Ophtalmologie', 'amal@medcare.ma', '+212 6 12 34 56 05', 10, 400, 'Mer, Jeu, Ven', 'Ophtalmologue dédiée au dépistage, au suivi visuel et aux soins préventifs.', 'https://images.unsplash.com/photo-1622253692010-333f2da6031d?auto=format&fit=crop&w=900&q=80'),
            ('Mehdi', 'Chraibi', 'Dentisterie', 'mehdi@medcare.ma', '+212 6 12 34 56 06', 6, 350, 'Lun - Ven', 'Chirurgien-dentiste spécialisé dans les soins conservateurs et l’esthétique dentaire.', 'https://images.unsplash.com/photo-1537368910025-700350fe46c7?auto=format&fit=crop&w=900&q=80'),
        ]
        doctors = []
        for first, last, specialty_name, email, phone, exp, fee, days, bio, photo in doctors_data:
            doctor, _ = Doctor.objects.update_or_create(
                email=email,
                defaults={
                    'first_name': first,
                    'last_name': last,
                    'specialty': specialties[specialty_name],
                    'phone': phone,
                    'experience_years': exp,
                    'consultation_fee': fee,
                    'available_days': days,
                    'bio': bio,
                    'photo_url': photo,
                    'is_active': True,
                },
            )
            doctors.append(doctor)

        User = get_user_model()
        admin, created = User.objects.get_or_create(username='admin')
        admin.email = 'admin@medcare.ma'
        admin.is_staff = True
        admin.is_superuser = True
        admin.set_password('admin123')
        admin.save()

        today = timezone.localdate()
        demo_appointments = [
            ('Salma Amrani', 'salma@example.com', '+212 6 00 00 00 11', doctors[0], today + timedelta(days=1), '09:00', 'Consultation de contrôle', 'confirmed'),
            ('Anas Kabbaj', 'anas@example.com', '+212 6 00 00 00 12', doctors[1], today + timedelta(days=2), '10:30', 'Fatigue et bilan général', 'pending'),
            ('Imane El Idrissi', 'imane@example.com', '+212 6 00 00 00 13', doctors[2], today + timedelta(days=3), '14:00', 'Suivi pédiatrique', 'confirmed'),
            ('Hamza Naciri', 'hamza@example.com', '+212 6 00 00 00 14', doctors[3], today + timedelta(days=4), '15:30', 'Consultation dermatologique', 'pending'),
        ]
        for full_name, email, phone, doctor, day, hour, reason, status in demo_appointments:
            Appointment.objects.get_or_create(
                doctor=doctor,
                appointment_date=day,
                appointment_time=hour,
                defaults={
                    'full_name': full_name,
                    'email': email,
                    'phone': phone,
                    'reason': reason,
                    'status': status,
                },
            )

        ContactMessage.objects.get_or_create(
            email='client@example.com',
            subject='Informations sur la consultation',
            defaults={
                'name': 'Client Démo',
                'phone': '+212 6 00 00 00 20',
                'message': 'Bonjour, je souhaite connaître les documents nécessaires pour une première consultation.',
            },
        )

        self.stdout.write(self.style.SUCCESS('Données créées. Compte: admin / admin123'))
