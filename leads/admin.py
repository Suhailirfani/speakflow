from django.contrib import admin
from .models import ScreeningSessionLead, ContactMessage


@admin.register(ScreeningSessionLead)
class ScreeningSessionLeadAdmin(admin.ModelAdmin):
    """
    Admin interface for managing screening session leads
    """
    list_display = ['name', 'phone', 'email', 'preferred_course', 'status', 'learning_goal', 'created_at']
    list_filter = ['status', 'learning_goal', 'preferred_course', 'created_at']
    search_fields = ['name', 'phone', 'email', 'admin_notes']
    readonly_fields = ['created_at', 'updated_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'phone', 'email')
        }),
        ('Course Interest', {
            'fields': ('preferred_course',)
        }),
        ('Learning Goals', {
            'fields': ('learning_goal', 'learning_goal_other')
        }),
        ('Status & Notes', {
            'fields': ('status', 'admin_notes')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_as_contacted', 'mark_as_scheduled', 'mark_as_converted']
    
    def mark_as_contacted(self, request, queryset):
        """Bulk action to mark leads as contacted"""
        queryset.update(status='contacted')
        self.message_user(request, f'{queryset.count()} leads marked as contacted.')
    mark_as_contacted.short_description = "Mark selected leads as contacted"
    
    def mark_as_scheduled(self, request, queryset):
        """Bulk action to mark leads as scheduled"""
        queryset.update(status='scheduled')
        self.message_user(request, f'{queryset.count()} leads marked as scheduled.')
    mark_as_scheduled.short_description = "Mark selected leads as scheduled"
    
    def mark_as_converted(self, request, queryset):
        """Bulk action to mark leads as converted"""
        queryset.update(status='converted')
        self.message_user(request, f'{queryset.count()} leads marked as converted.')
    mark_as_converted.short_description = "Mark selected leads as converted"


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    """
    Admin interface for managing contact messages
    """
    list_display = ['name', 'email', 'subject', 'is_read', 'responded', 'created_at']
    list_filter = ['is_read', 'responded', 'created_at']
    search_fields = ['name', 'email', 'subject', 'message']
    readonly_fields = ['created_at']
    date_hierarchy = 'created_at'
    
    fieldsets = (
        ('Contact Information', {
            'fields': ('name', 'email', 'phone')
        }),
        ('Message', {
            'fields': ('subject', 'message')
        }),
        ('Status', {
            'fields': ('is_read', 'responded')
        }),
        ('Timestamp', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    actions = ['mark_as_read', 'mark_as_responded']
    
    def mark_as_read(self, request, queryset):
        """Bulk action to mark messages as read"""
        queryset.update(is_read=True)
        self.message_user(request, f'{queryset.count()} messages marked as read.')
    mark_as_read.short_description = "Mark selected messages as read"
    
    def mark_as_responded(self, request, queryset):
        """Bulk action to mark messages as responded"""
        queryset.update(responded=True)
        self.message_user(request, f'{queryset.count()} messages marked as responded.')
    mark_as_responded.short_description = "Mark selected messages as responded"
