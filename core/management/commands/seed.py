from django.core.management.base import BaseCommand

from core.models import Experience, Profile, Project, Skill


class Command(BaseCommand):
    help = "Fill the database with starter portfolio content. Edit everything later in /admin."

    def handle(self, *args, **options):
        if Profile.objects.exists():
            self.stdout.write(self.style.WARNING("Profile already exists, skipping seed."))
            return

        Profile.objects.create(
            name="Rockey Kusatha",
            roles="Backend Developer, Django Builder, BCA Student",
            tagline="I build reliable web backends with Python and Django, and turn them into products people enjoy using.",
            about=(
                "I am a BCA student at Samriddhi College, Tribhuvan University, with a focus on backend development.\n\n"
                "I recently completed a Python and Django internship at Nava Lumiq Tech, where I worked on "
                "real backend features, APIs and database design under mentorship.\n\n"
                "I like clean data models, readable code and small details that make an interface feel considered."
            ),
            email="rockeykusatha01@gmail.com",
            location="Bhaktapur, Nepal",
            github="https://github.com/rockeykusatha",
            linkedin="https://www.linkedin.com/in/rockey-kusatha-1356aa26a/",
            available=True,
        )

        skills = [
            ("Python", "backend", 85), ("Django", "backend", 80), ("REST APIs", "backend", 75),
            ("SQL and ORM", "backend", 75),
            ("HTML and CSS", "frontend", 80), ("JavaScript", "frontend", 65),
            ("Git and GitHub", "tools", 75), ("Linux", "tools", 60), ("Postman", "tools", 70),
        ]
        for i, (name, cat, level) in enumerate(skills):
            Skill.objects.create(name=name, category=cat, level=level, order=i)

        Project.objects.create(
            title="Task Manager API", featured=True, order=1,
            summary="A REST API for teams to create, assign and track tasks, with token auth and filtering.",
            tech="Django, DRF, SQLite",
        )
        Project.objects.create(
            title="College Notice Board", featured=True, order=2,
            summary="A web app where departments post notices and students subscribe by program and semester.",
            tech="Django, Bootstrap, PostgreSQL",
        )
        Project.objects.create(
            title="Expense Tracker", order=3,
            summary="Track daily spending by category and see monthly charts on a clean dashboard.",
            tech="Django, Chart.js, JavaScript",
        )

        Experience.objects.create(
            kind="work", title="Backend Developer Intern", organization="Nava Lumiq Tech",
            period="Nov 2026", order=1,
            description="Built Django features, wrote REST endpoints and worked with the team on database design and code review.",
        )
        Experience.objects.create(
            kind="education", title="BCA, 8th Semester", organization="Samriddhi College, Tribhuvan University",
            period="In progress", order=1,
            description="Bachelor of Computer Application with coursework in programming, databases and web technologies.",
        )

        self.stdout.write(self.style.SUCCESS("Starter content created. Visit /admin to edit it."))
