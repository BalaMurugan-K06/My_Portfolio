from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from django.http import JsonResponse

from .models import Profile, SkillCategory, Project, Education, Certification
from .forms import ContactForm


def home(request):
    profile = Profile.objects.first()
    skill_categories = SkillCategory.objects.prefetch_related("skills").all()
    projects = Project.objects.all()
    education = Education.objects.all()
    certifications = Certification.objects.all()
    form = ContactForm()

    node_labels = [skill.name for cat in skill_categories for skill in cat.skills.all()][:9]
    if not node_labels:
        node_labels = ["Python", "Django", "React", "MySQL", "JWT", "TensorFlow", "OpenCV", "Git"]

    context = {
        "profile": profile,
        "skill_categories": skill_categories,
        "projects": projects,
        "education": education,
        "certifications": certifications,
        "form": form,
        "node_labels": node_labels,
    }
    return render(request, "core/home.html", context)


def project_detail(request, slug):
    project = get_object_or_404(Project.objects.prefetch_related("screenshots"), slug=slug)
    other_projects = Project.objects.exclude(slug=slug)[:3]
    profile = Profile.objects.first()
    return render(
        request,
        "core/project_detail.html",
        {"project": project, "other_projects": other_projects, "profile": profile},
    )


@require_http_methods(["POST"])
def contact_submit(request):
    form = ContactForm(request.POST)
    is_ajax = request.headers.get("x-requested-with") == "XMLHttpRequest"

    if form.is_valid():
        form.save()
        if is_ajax:
            return JsonResponse({"ok": True, "message": "Thanks! Your message has been saved — I'll reply soon."})
        messages.success(request, "Thanks! Your message has been saved - I'll reply soon.")
        return redirect("/#contact")

    if is_ajax:
        return JsonResponse({"ok": False, "errors": form.errors}, status=400)
    messages.error(request, "Please fix the errors below.")
    return redirect("/#contact")
