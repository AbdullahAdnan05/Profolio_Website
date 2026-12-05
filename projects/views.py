from django.shortcuts import render

from core import content
from core.utils import get_or_404


def project_list(request):
    return render(request, "projects/project_list.html", {"projects": content.get_projects()})


def project_detail(request, slug):
    project = get_or_404(content.find(content.get_projects(), slug))
    return render(request, "projects/project_detail.html", {"project": project})
