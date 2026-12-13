from django.urls import path

from . import views

urlpatterns = [
    path("health/", views.health),
    path("api/v1/tickets/", views.tickets),
    path("api/v1/tickets/<int:pk>/close/", views.close),
]
