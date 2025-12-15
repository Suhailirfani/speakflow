from django.db import models


class CarouselImage(models.Model):
    """
    Model for managing carousel images on the homepage
    Admin can upload, reorder, and toggle images
    """
    image = models.ImageField(upload_to='carousel/', help_text="Recommended size: 1920x1080px")
    title = models.CharField(max_length=200, blank=True, help_text="Optional title overlay")
    subtitle = models.CharField(max_length=300, blank=True, help_text="Optional subtitle overlay")
    is_active = models.BooleanField(default=True, help_text="Show this image in carousel")
    order = models.PositiveIntegerField(default=0, help_text="Display order (lower numbers first)")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', '-created_at']
        verbose_name = "Carousel Image"
        verbose_name_plural = "Carousel Images"
    
    def __str__(self):
        return self.title or f"Carousel Image #{self.id}"
