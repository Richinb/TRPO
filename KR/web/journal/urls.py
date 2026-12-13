from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("health/", views.health),
    path("tickets/<int:pk>/close/", views.close, name="close"),
]
