from django.urls import path
from . import views

urlpatterns = [path("", views.index, name="index"),
               path("close/<int:pk>/", views.close, name="close")]
