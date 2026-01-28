from django.urls import path
from . import views

urlpatterns = [
    path('', views.event_list, name='event_list'),
    path('event/<int:id>/', views.event_detail, name='event_detail'),
    path('event/<int:id>/book/', views.book_ticket, name='book_ticket'),
]
