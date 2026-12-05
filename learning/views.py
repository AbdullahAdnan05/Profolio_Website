from django.http import Http404
from django.shortcuts import render

from core import content
from core.utils import get_or_404


def subject_list(request):
    return render(request, "learning/subject_list.html", {"subjects": content.get_subjects()})


def subject_detail(request, subject):
    subj = get_or_404(content.get_subject(subject))
    return render(request, "learning/subject_detail.html", {"subject": subj})


def article_detail(request, subject, article):
    subj = get_or_404(content.get_subject(subject))
    arts = subj["articles"]
    idx = next((i for i, a in enumerate(arts) if a["slug"] == article), None)
    if idx is None:
        raise Http404("Article not found")
    art = content.render_article(arts[idx])
    others = [a for a in arts if a["slug"] != article]
    tags = set(art.get("tags", []))
    related = [a for a in others if tags & set(a.get("tags", []))][:3] or others[:3]
    return render(request, "learning/article_detail.html", {
        "subject": subj,
        "article": art,
        "prev": arts[idx - 1] if idx > 0 else None,
        "next": arts[idx + 1] if idx + 1 < len(arts) else None,
        "related": related,
    })
