from django.db import models
from django.urls import reverse


class Course(models.Model):
    """
    Course model to store all courses offered by SpeakFlow Global
    """
    COURSE_LEVEL_CHOICES = [
        ('beginner', 'Beginner'),
        ('basic', 'Basic'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('students', 'Students'),
        ('mothers', 'Mothers'),
    ]
    
    name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True, help_text="URL-friendly version of the course name")
    level = models.CharField(max_length=20, choices=COURSE_LEVEL_CHOICES)
    duration = models.CharField(max_length=100, help_text="e.g., '12 weeks', '3 months'")
    short_description = models.TextField(max_length=300, help_text="Brief description for course cards")
    full_description = models.TextField(help_text="Detailed description for course detail page")
    
    # Key features displayed as bullet points
    key_features = models.TextField(
        help_text="Enter each feature on a new line. They will be displayed as bullet points."
    )
    
    # Target audience
    target_audience = models.CharField(
        max_length=500,
        help_text="Comma-separated list of target audience groups"
    )
    
    # Course availability
    is_available = models.BooleanField(default=True, help_text="Toggle to show/hide course")
    is_featured = models.BooleanField(default=False, help_text="Feature on homepage")
    
    # Pricing (optional, can be set later)
    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        help_text="Course price (optional)"
    )
    
    # SEO and display
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.TextField(max_length=300, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['level', 'name']
        verbose_name = "Course"
        verbose_name_plural = "Courses"
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        """Return the URL for the course detail page"""
        return reverse('courses:detail', kwargs={'slug': self.slug})
    
    def get_key_features_list(self):
        """Convert key_features text to a list"""
        return [feature.strip() for feature in self.key_features.split('\n') if feature.strip()]
    
    def get_target_audience_list(self):
        """Convert target_audience to a list"""
        return [audience.strip() for audience in self.target_audience.split(',') if audience.strip()]
