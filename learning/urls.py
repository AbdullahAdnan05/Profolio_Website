from django.urls import path

from . import views

urlpatterns = [
    path("", views.subject_list, name="learning"),
    path("<slug:subject>/", views.subject_detail, name="learning_subject"),
    path("<slug:subject>/<slug:article>/", views.article_detail, name="learning_article"),
]
