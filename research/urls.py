from django.urls import path

from . import views

urlpatterns = [
    path("", views.research_list, name="research"),
    path("<slug:slug>/", views.research_detail, name="research_detail"),
]
