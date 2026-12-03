
import random
from io import BytesIO

from PIL import Image
from faker import Faker

from django.core.management.base import BaseCommand, CommandError
from django.core.files.base import ContentFile
from django.utils import timezone

from blog.models import Post, Category
from accounts.models import Profile


fake = Faker()


class Command(BaseCommand):
    help = "Create random blog posts"

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=4,
            help="Number of posts to create",
        )

    def handle(self, *args, **options):
        count = options["count"]

        if count < 1:
            raise CommandError("Count must be greater than zero.")

        authors = list(Profile.objects.all())

        if not authors:
            raise CommandError("No profiles found. Create a user first.")

        categories = list(Category.objects.all())

        for _ in range(count):
            image_buffer = BytesIO()

            image = Image.new(
                "RGB",
                (1200, 800),
                color=(
                    random.randint(50, 220),
                    random.randint(50, 220),
                    random.randint(50, 220),
                ),
            )

            image.save(image_buffer, format="JPEG")

            post = Post(
                author=authors[0],
                category=random.choice(categories) if categories else None,
                title=fake.sentence(nb_words=6),
                content=fake.paragraph(nb_sentences=15),
                status=random.choice([True, False]),
                published_date=timezone.now(),
            )

            post.image.save(
                f"post_{fake.uuid4()}.jpg",
                ContentFile(image_buffer.getvalue()),
                save=False,
            )

            post.save()

        self.stdout.write(
            self.style.SUCCESS(f"{count} posts created successfully.")
        )
