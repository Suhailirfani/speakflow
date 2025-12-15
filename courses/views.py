from django.shortcuts import render, get_object_or_404
from django.views.decorators.http import require_http_methods
from .models import Course


def course_list(request):
    """
    Display all available courses
    """
    courses = Course.objects.filter(is_available=True).order_by('level', 'name')
    
    context = {
        'courses': courses,
    }
    return render(request, 'courses/list.html', context)


def course_detail(request, slug):
    """
    Display detailed information about a specific course
    """
    course = get_object_or_404(Course, slug=slug, is_available=True)
    
    context = {
        'course': course,
        'key_features': course.get_key_features_list(),
        'target_audience': course.get_target_audience_list(),
    }
    return render(request, 'courses/detail.html', context)
