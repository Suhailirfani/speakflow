from django.urls import path
from . import views

app_name = 'leads'

urlpatterns = [
    path('screening-session/', views.screening_session, name='screening_session'),
]

