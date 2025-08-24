from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('admissions/', views.admissions, name='admissions'),
    path('academics/', views.academics, name='academics'),
    path('sslc-result/', views.sslc_result, name='sslc_result'),
    path('achievements/', views.achievements, name='achievements'),
    path('faculties/', views.faculties, name='faculties'),
    path('facilities/', views.facilities, name='facilities'),
    path('contact/', views.contact, name='contact'),

]
