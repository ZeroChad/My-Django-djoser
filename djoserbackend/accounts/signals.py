
from dotenv import load_dotenv
import os
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from .models import CustomUser

load_dotenv()

@receiver(post_migrate)
def create_admin_user(sender, **kwargs):
    if sender.name == "accounts":
        admin_email = os.getenv("ADMIN_EMAIL")
        admin_password = os.getenv("ADMIN_PASSWORD")
        if not CustomUser.objects.filter(email=admin_email).exists():
            CustomUser.objects.create_superuser(
                email=admin_email,
                password=admin_password,
                first_name="Admin",
                last_name="User",
                role="admin",
            )