from django.urls import path # type: ignore
from . import views  

urlpatterns = [
    path('', views.front_view, name='front'),
    path('awareness/', views.awareness, name='awareness'),
    path('home/', views.home_view, name='home'),  
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('profile/', views.profile_view, name='profile'),
    path('contact/', views.contact_view, name='contact'),
    path('biodegradable/', views.biodegradable_view, name='biodegradable'),
    path('biocalc/', views.biocalc_view, name='biocalc'),
    path('non-biodegradable/', views.nonbiodegradable_view, name='non-biodegradable'),
    path('nonbiocalc/', views.nonbiocalc_view, name='nonbiocalc'),   
    path('haz/', views.hazardous_pickup_view, name='haz'),
    path('hazbiocalc/', views.hazbiocalc_view, name='hazcalc'),
    path('logout/', views.logout_view, name='logout'),
    path('paymentbio/', views.paymentbio, name='paymentbio'),
    path('paymentnonbio/', views.paymentnonbio, name='paymentnonbio'),
    path('paymenthaz/', views.paymenthaz, name='paymenthaz'),

]






