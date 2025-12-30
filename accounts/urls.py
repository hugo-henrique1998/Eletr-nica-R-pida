from django.contrib.auth import views as auth_views
from django.urls import path
from .forms import CustomLoginForm
from . import views

urlpatterns = [
    path(
        'login/',
        auth_views.LoginView.as_view(
            authentication_form=CustomLoginForm
        ),
        name='login'
    ),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    path('users/', views.user_list, name='user_list'),
    path('users/create/', views.user_create, name='user_create'),
    path('users/<int:pk>/edit/', views.user_update, name='user_update'),
    path('users/<int:pk>/delete/', views.user_delete, name='user_delete'),

    path('acesso-negado/', views.acesso_negado, name='acesso_negado'),
]
