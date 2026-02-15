from django.urls import path
from . import views

app_name = 'announcements'
urlpatterns = [
    path('announcements/', views.announcement_list, name='list'),
    path('announcements/add/', views.announcement_create, name='create'),
    path('announcements/<int:pk>/edit/', views.announcement_edit, name='edit'),
    path('announcements/<int:pk>/delete/', views.announcement_delete, name='delete'),
]
