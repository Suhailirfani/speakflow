from django.contrib import admin
from .models import Course


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    """
    Admin interface for Course model with enhanced functionality
    """
    list_display = ['name', 'level', 'duration', 'is_available', 'is_featured', 'created_at']
    list_filter = ['level', 'is_available', 'is_featured', 'created_at']
    search_fields = ['name', 'short_description', 'full_description']
    prepopulated_fields = {'slug': ('name',)}
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'level', 'duration')
        }),
        ('Content', {
            'fields': ('short_description', 'full_description', 'key_features', 'target_audience')
        }),
        ('Settings', {
            'fields': ('is_available', 'is_featured', 'price')
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description'),
            'classes': ('collapse',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    def get_queryset(self, request):
        """Optimize queryset with select_related if needed"""
        return super().get_queryset(request)
