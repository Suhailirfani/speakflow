from django.db import models
from courses.models import Course


class ScreeningSessionLead(models.Model):
    """
    Model to store leads from the Free Screening Session form
    """
    LEARNING_GOAL_CHOICES = [
        ('career', 'Career Advancement'),
        ('education', 'Academic/Education'),
        ('confidence', 'Build Confidence'),
        ('travel', 'Travel & Communication'),
        ('business', 'Business Communication'),
        ('exam', 'Exam Preparation'),
        ('daily', 'Daily Conversation'),
        ('other', 'Other'),
    ]
    
    # Contact Information
    name = models.CharField(max_length=200)
    phone = models.CharField(max_length=20, help_text="Phone/WhatsApp number")
    email = models.EmailField()
    
    # Course Interest
    preferred_course = models.ForeignKey(
        Course,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='screening_leads',
        help_text="Preferred course selected by the lead"
    )
    
    # Learning Goals
    learning_goal = models.CharField(
        max_length=20,
        choices=LEARNING_GOAL_CHOICES,
        help_text="Primary learning goal"
    )
    learning_goal_other = models.TextField(
        blank=True,
        help_text="Additional details if 'Other' is selected"
    )
    
    # Status tracking
    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('scheduled', 'Scheduled'),
        ('completed', 'Completed'),
        ('converted', 'Converted'),
        ('not_interested', 'Not Interested'),
    ]
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )
    
    # Admin notes
    admin_notes = models.TextField(
        blank=True,
        help_text="Internal notes for admin use"
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Screening Session Lead"
        verbose_name_plural = "Screening Session Leads"
    
    def __str__(self):
        return f"{self.name} - {self.phone} ({self.get_status_display()})"


class ContactMessage(models.Model):
    """
    Model to store contact form submissions
    """
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    
    # Status
    is_read = models.BooleanField(default=False)
    responded = models.BooleanField(default=False)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"
    
    def __str__(self):
        return f"{self.subject} - {self.name} ({self.created_at.strftime('%Y-%m-%d')})"
