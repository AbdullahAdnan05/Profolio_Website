from . import content

NAV = [
    ("Home", "home"),
    ("About", "about"),
    ("Projects", "projects"),
    ("Research Work", "research"),
    ("Learning Stuff", "learning"),
]


def site(request):
    section = (request.resolver_match.url_name or "") if request.resolver_match else ""
    return {"profile": content.get_profile(), "nav_items": NAV, "active_section": section.split("_")[0]}
