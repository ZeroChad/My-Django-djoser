
from dotenv import load_dotenv
import os
import logging
from django.utils.timezone import now, localdate
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from .models import CustomUser

load_dotenv()
logger = logging.getLogger(__name__)

@receiver(post_migrate)
def create_admin_user(sender, **kwargs):
    admin_email = os.getenv("ADMIN_EMAIL")
    admin_password = os.getenv("ADMIN_PASSWORD")
    if not admin_email or not admin_password:
        logging.warning("ADMIN_EMAIL or ADMIN_PASSWORD not set in environment variables.")
        return
    
    users = [
        {
            "email":os.getenv("ADMIN_EMAIL"),
            "role": "admin",
            "admin": True,
        }, {
            "email": "stocker@test.com",
            "role": "Stocker",
            "is_staff": True,
        }, {
            "email": "client@test.com",
            "role": "Client",
            "is_staff":  False,
        }, {
            "email": "user@test.com",
            "role": "user",
            "is_staff":  False,
        },
    ]

    for user in users:
        if CustomUser.objects.filter(email=user["email"]).exists():
            continue
    
    if user.get("is_superuser"):
        created_user = CustomUser.objects.create_superuser(
            email=user["email"],
            username=user["email"],
            password=admin_password,
            sex="Male",
            birthday=localdate(now()),
            role=user["role"],
        )
    else:
        created_user = CustomUser.objects.create_user(
            email=user["email"],
            username=user["email"],
            password=admin_password,
            sex="Male",
            birthday=localdate(now()),
            role=user["role"],
        )

    created_user.is_active = True
    created_user.first_name = f"DEBUG_USER:{created_user.email}"
    created_user.save()
    
    logger.info(f"Created {user['role']} account: {created_user.email}")
            