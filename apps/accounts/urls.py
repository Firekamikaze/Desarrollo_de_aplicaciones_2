"""
Enrutador de la app accounts.
Todas las URLs de esta app comenzarán con /accounts/ (definido en core/urls.py).
"""

from django.urls import path
from . import views

# Namespace para poder usar {% url 'accounts:login' %} en templates
app_name = 'accounts'

urlpatterns = [
    # /accounts/register/
    path('register/', views.registro_view, name='register'),

    # /accounts/login/
    path('login/', views.login_view, name='login'),

    # /accounts/logout/
    path('logout/', views.logout_view, name='logout'),

    # /accounts/profile/
    path('profile/', views.editar_perfil_view, name='profile'),
]