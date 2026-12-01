from django.urls import path

from . import views

app_name = "challenges"

urlpatterns = [
    path("", views.home, name="home"),
    path("<slug:slug>/", views.detail, name="detail"),
    path("<slug:slug>/day/<int:n>/", views.day, name="day"),
    path("<slug:slug>/day/<int:n>/done/", views.day_done, name="day_done"),
    path("<slug:slug>/final/", views.final, name="final"),
    path("<slug:slug>/certificate/", views.certificate, name="certificate"),
]
