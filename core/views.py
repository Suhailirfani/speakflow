from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from courses.models import Course
from leads.models import ContactMessage
from .models import CarouselImage


def home(request):
    """
    Landing page with hero section, courses preview, methodology, and why choose sections
    """
    # Get featured courses or all available courses
    featured_courses = Course.objects.filter(is_available=True, is_featured=True)[:6]
    if not featured_courses:
        featured_courses = Course.objects.filter(is_available=True)[:6]
    
    # Get active carousel images
    carousel_images = CarouselImage.objects.filter(is_active=True)
    
    context = {
        'featured_courses': featured_courses,
        'carousel_images': carousel_images,
    }
    return render(request, 'core/home.html', context)


def about(request):
    """
    About Us page with mission, vision, trainer expertise, and philosophy
    """
    return render(request, 'core/about.html')


def methodology(request):
    """
    Methodology page showing step-by-step learning process
    """
    return render(request, 'core/methodology.html')


@require_http_methods(["GET", "POST"])
def contact(request):
    """
    Contact page with contact form and contact information
    """
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        phone = request.POST.get('phone', '')
        subject = request.POST.get('subject')
        message = request.POST.get('message')
        
        # Validate required fields
        if not all([name, email, subject, message]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'core/contact.html')
        
        # Create contact message
        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )
        
        messages.success(request, 'Thank you! Your message has been sent. We will get back to you soon.')
        return redirect('core:contact')
    
    return render(request, 'core/contact.html')
