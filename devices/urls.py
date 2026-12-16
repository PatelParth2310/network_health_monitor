from django.urls import path
from . import views

urlpatterns = [
    path('', views.device_list, name='device_list'),
    path('add/', views.add_device, name='add_device'),
    path('edit/<int:id>/', views.edit_device, name='edit_device'),
    path('delete/<int:id>/', views.delete_device, name='delete_device'),
    path('download-pdf/', views.download_pdf, name='download_pdf'),
    path("history/", views.history, name="history"),

    path("topology/", views.topology, name="topology"),
]