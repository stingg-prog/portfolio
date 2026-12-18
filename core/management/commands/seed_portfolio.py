from django.core.management.base import BaseCommand

from core.models import Certification, Project, TimelineItem


PROJECTS = [
    {
        "title": "SYAFRA — Fashion E-commerce Platform",
        "description": (
            "A live vintage-clothing ecommerce platform built and operated by Syamraj. "
            "The portfolio describes Django-backed checkout and stock handling, payment "
            "webhooks, and order email notifications."
        ),
        "live_url": "https://syafra.com",
        "image": "assets/syafra.png",
        "tags": "Python, Django, PostgreSQL, E-commerce, Payment Webhooks",
        "order": 1,
    },
    {
        "title": "Wedding Invitation Website — Demo",
        "description": (
            "A personal demo website created to showcase a digital wedding invitation."
        ),
        "live_url": "https://wedding-invitation-drab-seven.vercel.app/#home",
        "image": "assets/wedding-demo.svg",
        "tags": "Website, Demo Project, Frontend",
        "order": 2,
    },
    {
        "title": "Client Website",
        "description": (
            "A separate website built and delivered for a client. The client's identity "
            "is not displayed."
        ),
        "live_url": "https://client-project-six-zeta.vercel.app/",
        "image": "assets/client-project.svg",
        "tags": "Website, Client Project",
        "order": 3,
    },
]

CERTIFICATIONS = [
    {
        "title": "Certified Ethical Hacker (CEH)",
        "issuer": "EC-Council",
        "badge_icon": "🛡️",
        "description": "Ethical hacking certification listed in the portfolio history.",
        "order": 1,
    },
]

TIMELINE = [
    {
        "period": "6-month training",
        "title": "Python Full Stack Web Development",
        "description": (
            "Six-month full-stack web development training, as listed in the portfolio "
            "history. No dates or training provider were recorded."
        ),
        "order": 1,
    },
    {
        "period": "Education",
        "title": "Advanced Diploma in Cyber Defence",
        "description": (
            "Advanced Diploma in Cyber Defence listed in the portfolio history. "
            "No completion date was recorded."
        ),
        "order": 2,
    },
    {
        "period": "Current",
        "title": "SYAFRA Live Platform",
        "description": (
            "Developed and actively operates SYAFRA, a live ecommerce brand, with "
            "real product, order, and fulfilment workflows."
        ),
        "order": 3,
    },
    {
        "period": "Project work",
        "title": "Demo and client websites",
        "description": (
            "Built a wedding-invitation demo website and delivered a separate website "
            "for a client."
        ),
        "order": 4,
    },
]


class Command(BaseCommand):
    help = "Add the portfolio's initial public content without replacing existing records."

    def handle(self, *args, **options):
        created = {"projects": 0, "certifications": 0, "timeline": 0}

        for item in PROJECTS:
            _, was_created = Project.objects.get_or_create(
                title=item["title"],
                defaults=item,
            )
            created["projects"] += int(was_created)

        for item in CERTIFICATIONS:
            _, was_created = Certification.objects.get_or_create(
                title=item["title"],
                defaults=item,
            )
            created["certifications"] += int(was_created)

        for item in TIMELINE:
            _, was_created = TimelineItem.objects.get_or_create(
                period=item["period"],
                title=item["title"],
                defaults=item,
            )
            created["timeline"] += int(was_created)

        self.stdout.write(
            self.style.SUCCESS(
                "Initial portfolio content ready: "
                f"{created['projects']} projects, "
                f"{created['certifications']} certifications, "
                f"{created['timeline']} timeline entries added; existing rows kept."
            )
        )
