from django.shortcuts import render

from core import content


def home(request):
    projects = content.get_projects()
    research = content.get_research()
    subjects = content.get_subjects()
    latest = sorted(
        (a for s in subjects for a in s["articles"]), key=lambda a: a.get("date", ""), reverse=True
    )[:3]
    return render(request, "home/home.html", {
        "home": content.load_json("home.json", {}),
        "featured_projects": [p for p in projects if p.get("featured")][:3],
        "research_items": research[:2],
        "latest_articles": latest,
        "counts": {"projects": len(projects), "research": len(research), "subjects": len(subjects)},
    })
