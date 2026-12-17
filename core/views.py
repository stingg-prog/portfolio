from django.shortcuts import render
from django.conf import settings
from django.core.validators import validate_email
from django.core.exceptions import ValidationError
from django.http import JsonResponse
from django.templatetags.static import static
from django.core.mail import send_mail
from django.views.decorators.http import require_POST
from django.views.decorators.csrf import ensure_csrf_cookie
from .models import PortfolioProfile, ResumeUpload, Project, Certification, TimelineItem, ContactMessage

import logging

logger = logging.getLogger(__name__)

def portfolio_view(request):
    """Renders the main single-page recruiter portfolio website"""
    projects = Project.objects.all()
    certifications = Certification.objects.all()
    timeline_items = TimelineItem.objects.all()
    portfolio_profile = PortfolioProfile.objects.first()
    resume_upload = (
        ResumeUpload.objects
        .filter(is_active=True)
        .exclude(resume_file="")
        .order_by("-id")
        .first()
    )
    if resume_upload is None:
        latest = ResumeUpload.objects.exclude(resume_file="").order_by("-id").first()
        if latest:
            ResumeUpload.objects.exclude(pk=latest.pk).update(is_active=False)
            latest.is_active = True
            latest.save(update_fields=["is_active"])
            resume_upload = latest
    profile_image_url = static('assets/profile.png')

    if portfolio_profile and portfolio_profile.profile_image:
        profile_image_url = portfolio_profile.profile_image.url
    
    context = {
        'projects': projects,
        'certifications': certifications,
        'timeline_items': timeline_items,
        'portfolio_profile': portfolio_profile,
        'profile_image_url': profile_image_url,
        'resume_upload': resume_upload,
    }
    return render(request, 'index.html', context)

@require_POST
def contact_form_view(request):
    """Validate, store, and notify the owner about a portfolio enquiry."""
    name = request.POST.get('name', '').strip()
    email = request.POST.get('email', '').strip()
    subject = request.POST.get('subject', '').strip()
    message = request.POST.get('message', '').strip()

    if not all([name, email, subject, message]):
        return JsonResponse({
            'status': 'error',
            'message': 'Please complete all fields.',
        }, status=400)

    if len(name) > 200 or len(subject) > 300 or len(message) > 10000:
        return JsonResponse({
            'status': 'error',
            'message': 'One or more fields are too long.',
        }, status=400)

    try:
        validate_email(email)
    except ValidationError:
        return JsonResponse({
            'status': 'error',
            'message': 'Please enter a valid email address.',
        }, status=400)

    # Save first: an SMTP outage must not discard a recruiter's enquiry.
    contact = ContactMessage.objects.create(
        name=name,
        email=email,
        subject=subject,
        message=message,
    )

    email_subject = f'Portfolio Contact: {subject}'
    email_message = (
        f'Name: {name}\\n'
        f'Email: {email}\\n'
        f'Message ID: {contact.pk}\\n\\n'
        f'Message:\\n{message}'
    )
    try:
        sent = send_mail(
            email_subject,
            email_message,
            settings.DEFAULT_FROM_EMAIL,
            [settings.CONTACT_EMAIL],
            fail_silently=False,
        )
        if not sent:
            logger.warning("Portfolio enquiry %s saved, but notification email was not sent.", contact.pk)
    except Exception:
        # The enquiry is safely stored in Django admin even when SMTP is unavailable.
        logger.exception("Portfolio enquiry %s saved, but notification email failed.", contact.pk)

    return JsonResponse({
        'status': 'success',
        'message': 'Thanks! Your message has been received.',
    })
