from django.db import models


class Profile(models.Model):
    """Single-row table holding the hero/header/footer content."""
    full_name = models.CharField(max_length=120, default="Bala")
    role_title = models.CharField(max_length=160, default="Full-Stack Developer")
    tagline = models.CharField(
        max_length=240,
        default="I build clean, data-driven web apps with Python, Django and React.",
    )
    bio = models.TextField(blank=True)
    location = models.CharField(max_length=120, default="Tenkasi, Tamil Nadu, India")
    email = models.EmailField(default="you@example.com")
    phone = models.CharField(max_length=40, blank=True)
    github_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    resume_url = models.URLField(blank=True, help_text="Link to a hosted resume PDF (optional, used if no file is uploaded)")
    resume_file = models.FileField(upload_to="resume/", blank=True, null=True, help_text="Upload your resume file directly (.pdf or .docx)")
    available_for_hire = models.BooleanField(default=True)

    @property
    def resume_link(self):
        if self.resume_file:
            return self.resume_file.url
        return self.resume_url or ""

    def __str__(self):
        return self.full_name

    class Meta:
        verbose_name = "Profile"
        verbose_name_plural = "Profile"


class SkillCategory(models.Model):
    name = models.CharField(max_length=80)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]
        verbose_name_plural = "Skill categories"

    def __str__(self):
        return self.name


class Skill(models.Model):
    category = models.ForeignKey(SkillCategory, on_delete=models.CASCADE, related_name="skills")
    name = models.CharField(max_length=60)
    proficiency = models.PositiveSmallIntegerField(
        default=80, help_text="0-100, used for the skill bar width"
    )
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "name"]

    def __str__(self):
        return f"{self.name} ({self.category})"


class Project(models.Model):
    title = models.CharField(max_length=140)
    slug = models.SlugField(unique=True)
    summary = models.CharField(max_length=240)
    description = models.TextField(blank=True)
    highlights = models.TextField(
        blank=True,
        help_text="One bullet point per line — shown on the project detail page.",
    )
    sample_code = models.TextField(
        blank=True,
        help_text="Optional representative code snippet, shown in a code block on the project's detail page.",
    )
    sample_code_language = models.CharField(
        max_length=30, blank=True, default="python",
        help_text="Language label for the snippet, e.g. python, javascript, jsx",
    )
    tech_stack = models.CharField(
        max_length=240, help_text="Comma-separated, e.g. Django, React, MySQL, JWT"
    )
    cover_image = models.ImageField(upload_to="projects/", blank=True, null=True)
    github_url = models.URLField(blank=True)
    live_url = models.URLField(blank=True)
    is_featured = models.BooleanField(default=False)
    order = models.PositiveSmallIntegerField(default=0)
    created_at = models.DateField(auto_now_add=True)

    class Meta:
        ordering = ["order", "-created_at"]

    def __str__(self):
        return self.title

    def tech_list(self):
        return [t.strip() for t in self.tech_stack.split(",") if t.strip()]

    def highlight_list(self):
        return [h.strip() for h in self.highlights.splitlines() if h.strip()]


class ProjectScreenshot(models.Model):
    """Sample output / screenshots shown on a project's detail page."""
    project = models.ForeignKey(Project, on_delete=models.CASCADE, related_name="screenshots")
    image = models.ImageField(upload_to="projects/screenshots/")
    caption = models.CharField(max_length=160, blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "id"]

    def __str__(self):
        return f"{self.project.title} screenshot #{self.pk}"


class Education(models.Model):
    degree = models.CharField(max_length=160)
    institution = models.CharField(max_length=160)
    start_year = models.CharField(max_length=10)
    end_year = models.CharField(max_length=10)
    detail = models.CharField(max_length=240, blank=True, help_text="e.g. First Class with Distinction")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "-end_year"]

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Certification(models.Model):
    title = models.CharField(max_length=160)
    issuer = models.CharField(max_length=160)
    certificate_no = models.CharField(max_length=80, blank=True)
    issue_date = models.DateField(blank=True, null=True)
    description = models.CharField(max_length=240, blank=True)
    file = models.FileField(upload_to="certificates/", help_text="Upload the certificate PDF or image")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "-issue_date"]

    def __str__(self):
        return f"{self.title} - {self.issuer}"

    def file_is_pdf(self):
        return self.file.name.lower().endswith(".pdf")


class ContactMessage(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField()
    subject = models.CharField(max_length=160, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} - {self.subject or 'No subject'}"
