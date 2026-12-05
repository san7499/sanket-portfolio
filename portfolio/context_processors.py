from django.conf import settings


def global_profile(request):
    return {
        'profile': {
            'name': 'Sanket Khapake',
            'monogram': 'SK',
            'role': 'Software & AI/ML Engineer',
            'status': 'AVAILABLE FOR SOFTWARE & AI/ML ROLES',
            'email': settings.CONTACT_EMAIL,
            'phone': settings.CONTACT_PHONE,
            'location': settings.CONTACT_LOCATION,
            'github_url': settings.GITHUB_URL,
            'github_handle': '/san7499',
            'linkedin_url': settings.LINKEDIN_URL,
            'linkedin_handle': '/sanket-khapake',
            'resume_static_path': 'docs/Sanket_Khapake_Resume.pdf',
            'photo_static_path': 'img/Sanket.jpg',
        }
    }