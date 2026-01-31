from django.urls import path
from . import views

urlpatterns=[
    path('',views.index,name='index'),
    path('event/',views.event,name='event'),
    path('booking/',views.booking,name='booking'),
    path('mybookings/',views.my_bookings,name='my_bookings'),
    path('about/',views.about,name='about'),
    path('contact/',views.contact,name='contact'),
]