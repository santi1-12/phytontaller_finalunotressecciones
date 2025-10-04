from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='catalogo-register'),
    path('login/', views.login, name='catalogo-login'),
    path('logout/', views.logout, name='catalogo-logout'),
    path('perfil/', views.perfil, name='catalogo-perfil'),
]
