from django.db import models


class Profile(models.Model):
    """Single record that drives the hero, about and contact sections."""

    name = models.CharField(max_length=80)
    roles = models.CharField(
        max_length=300,
        help_text="Comma-separated. These rotate under your name in the hero, e.g. Backend Developer, Django Builder",
    )
    tagline = models.CharField(max_length=220)
    about = models.TextField(help_text="Separate paragraphs with a blank line.")
    photo = models.ImageField(upload_to="profile/", blank=True)
    resume = models.FileField(upload_to="resume/", blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    location = models.CharField(max_length=120, blank=True)
    github = models.URLField(blank=True)
    linkedin = models.URLField(blank=True)
    twitter = models.URLField(blank=True)
    available = models.BooleanField(default=True, help_text="Shows the 'open to work' badge in the hero.")

    def __str__(self):
        return self.name

    @property
    def role_list(self):
        return [r.strip() for r in self.roles.split(",") if r.strip()]

    @property
    def about_paragraphs(self):
        return [p.strip() for p in self.about.replace("\r\n", "\n").split("\n\n") if p.strip()]

    @property
    def initials(self):
        return "".join(w[0] for w in self.name.split()[:2]).upper()


class Skill(models.Model):
    CATEGORIES = [
        ("backend", "Backend"),
        ("frontend", "Frontend"),
        ("tools", "Tools"),
    ]
    name = models.CharField(max_length=60)
    category = models.CharField(max_length=20, choices=CATEGORIES, default="backend")
    level = models.PositiveSmallIntegerField(default=70, help_text="0 to 100")
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["category", "order", "name"]

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=100)
    summary = models.TextField()
    tech = models.CharField(max_length=200, help_text="Comma-separated, e.g. Django, PostgreSQL, REST")
    image = models.ImageField(upload_to="projects/", blank=True)
    live_url = models.URLField(blank=True)
    repo_url = models.URLField(blank=True)
    featured = models.BooleanField(default=False)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["order", "-id"]

    def __str__(self):
        return self.title

    @property
    def tech_list(self):
        return [t.strip() for t in self.tech.split(",") if t.strip()]


class Experience(models.Model):
    KINDS = [("work", "Experience"), ("education", "Education")]
    kind = models.CharField(max_length=10, choices=KINDS, default="work")
    title = models.CharField(max_length=120)
    organization = models.CharField(max_length=120)
    period = models.CharField(max_length=60, help_text="e.g. Nov 2026 or 2023 to Present")
    description = models.TextField(blank=True)
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ["kind", "order", "-id"]

    def __str__(self):
        return f"{self.title} at {self.organization}"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ["-created"]

    def __str__(self):
        return f"{self.name} ({self.created:%Y-%m-%d})"
