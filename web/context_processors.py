from .models import Course, Site


def main_context(request):
    site = Site.objects.last()

    context = {"site": site, "h_courses": Course.objects.all()}
    return context
