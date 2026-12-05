from django.urls import include, path

urlpatterns = [
    path("", include("home.urls")),
    path("about/", include("about.urls")),
    path("projects/", include("projects.urls")),
    path("research/", include("research.urls")),
    path("learning/", include("learning.urls")),
]
