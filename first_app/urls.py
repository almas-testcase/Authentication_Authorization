from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('signup', views.signup, name='signup'),
    path('login', views.user_login, name='login'),
    path('logout', views.user_logout, name='logout'),
    path('profile', views.profile, name='profile'),
    path('change_pass', views.change_pass, name='change_pass'),
    path('change_pass_without_old_pass', views.change_pass_without_old_pass, name='change_pass_without_old_pass'),
]
