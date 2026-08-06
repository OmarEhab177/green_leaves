from django.urls import path

from . import views

app_name = "pages"

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("programs/", views.programs, name="programs"),
    path("admissions/", views.admissions, name="admissions"),
    path("contact/", views.contact, name="contact"),
]
