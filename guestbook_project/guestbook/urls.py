from django.urls import path
from . import views
 
urlpatterns = [
    path('', views.guestbook_list, name='guestbook_list'),
    path('add/', views.guestbook_create, name='guestbook_create'),
    path('edit/<int:id>/', views.guestbook_edit, name='guestbook_edit'),
    path('delete/<int:id>/', views.guestbook_delete, name='guestbook_delete'),
]