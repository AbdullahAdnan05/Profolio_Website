from django.shortcuts import render

from core import content
from core.utils import get_or_404


def research_list(request):
    return render(request, "research/research_list.html", {"items": content.get_research()})


def research_detail(request, slug):
    item = get_or_404(content.find(content.get_research(), slug))
    return render(request, "research/research_detail.html", {"item": item})
