from django.conf import settings


def site(request):
    return {
        "use_tailwind_cdn": getattr(settings, "USE_TAILWIND_CDN", True),
        "school_phone": "+966 50 534 0002",
        "school_email": "Green.Leaves661@gmail.com",
    }
