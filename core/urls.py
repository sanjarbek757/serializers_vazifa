from django.urls import path
from core import views

urlpatterns = [
    path("telefon", views.TelefonListCreateView.as_view(), name='telefonlar'),
    path("telefon/<int:id>", views.TelefonDetailView.as_view(), name='telefon-detail'),
]
