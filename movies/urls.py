from django.urls import path
from . import views

urlpatterns = [
    path('home', views.home, name='home'),
    path('register', views.register, name='register'),
    path('login_page', views.login_page, name='login_page'),
    path('logout', views.logout_page, name='logout'),
    path('gener',views.gener,name='gener'),
    path('gener/<str:name>/',views.genreview,name='gener'),
]