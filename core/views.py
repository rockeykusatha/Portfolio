from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_POST

from .forms import ContactForm
from .models import Experience, Profile, Project, Skill


def index(request):
    profile = Profile.objects.first()
    skills = Skill.objects.all()
    grouped = {}
    for s in skills:
        grouped.setdefault(s.get_category_display(), []).append(s)

    context = {
        "profile": profile,
        "skill_groups": grouped,
        "projects": Project.objects.all(),
        "work": Experience.objects.filter(kind="work"),
        "education": Experience.objects.filter(kind="education"),
        "stats": {
            "projects": Project.objects.count(),
            "skills": skills.count(),
            "experience": Experience.objects.filter(kind="work").count(),
        },
    }
    return render(request, "index.html", context)


@require_POST
def contact(request):
    form = ContactForm(request.POST)
    if form.is_valid():
        form.save()
        return JsonResponse({"ok": True, "message": "Message sent. I will get back to you soon."})
    errors = {field: errs[0] for field, errs in form.errors.items()}
    return JsonResponse({"ok": False, "errors": errors}, status=400)
