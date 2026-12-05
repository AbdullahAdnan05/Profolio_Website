from django.shortcuts import render

from core import content


def about(request):
    return render(request, "about/about.html", {"about": content.load_json("about.json", {})})
