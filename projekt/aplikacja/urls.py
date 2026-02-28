from . import views
from django.urls import path

app_name = 'aplikacja'

urlpatterns = [
    path('', views.glowny_widok, name='glowny_widok')
]