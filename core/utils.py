from django.http import Http404


def get_or_404(obj, message="Not found"):
    """Raise a 404 when a slug lookup in the content files returns nothing."""
    if obj is None:
        raise Http404(message)
    return obj
