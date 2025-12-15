from django.shortcuts import render, redirect
from django.contrib import messages
from django.views.decorators.http import require_http_methods
from courses.models import Course
from .models import ScreeningSessionLead


@require_http_methods(["GET", "POST"])
def screening_session(request):
    """
    Free Screening Session lead capture form
    """
    courses = Course.objects.filter(is_available=True).order_by('name')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        preferred_course_id = request.POST.get('preferred_course')
        learning_goal = request.POST.get('learning_goal')
        learning_goal_other = request.POST.get('learning_goal_other', '')
        
        # Validate required fields
        if not all([name, phone, email, learning_goal]):
            messages.error(request, 'Please fill in all required fields.')
            return render(request, 'leads/screening_session.html', {'courses': courses})
        
        # Get preferred course if provided
        preferred_course = None
        if preferred_course_id:
            try:
                preferred_course = Course.objects.get(id=preferred_course_id, is_available=True)
            except Course.DoesNotExist:
                pass
        
        # Create screening session lead
        ScreeningSessionLead.objects.create(
            name=name,
            phone=phone,
            email=email,
            preferred_course=preferred_course,
            learning_goal=learning_goal,
            learning_goal_other=learning_goal_other
        )
        
        messages.success(
            request,
            'Thank you! Your request for a free screening session has been submitted. '
            'We will contact you soon to schedule your session.'
        )
        return redirect('leads:screening_session')
    
    context = {
        'courses': courses,
        'learning_goals': ScreeningSessionLead.LEARNING_GOAL_CHOICES,
    }
    return render(request, 'leads/screening_session.html', context)
