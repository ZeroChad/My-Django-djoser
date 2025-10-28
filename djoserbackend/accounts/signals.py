
from dotenv import load_dotenv
import os
from django.utils.timezone import now, localdate
from django.db.models.signals import post_migrate
from django.dispatch import receiver
from .models import CustomUser

load_dotenv()

@receiver(post_migrate)
def create_admin_user(sender, **kwargs):
    if sender.name == "accounts":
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
            USER = CustomUser.objects.filter(email=user["email"]).first()
            if not USER:
                USER = CustomUser.objects.create_superuser(
                    email=user["email"],
                    username=user["email"],
                    password=os.getenv("ADMIN_PASSWORD"),
                    sex="Male",
                    birthday=localdate(now()),
                    role=user["role"],
                )
            else:
                USER = CustomUser.objects.create_user(  
                    email=user["email"],
                    username=user["email"],
                    password=os.getenv("ADMIN_PASSWORD"),
                    sex="Male",
                    birthday=localdate(now()),
                    role=user["role"],
                )
            print(f"Created{user['role']}account: {USER.email}")

            USER.first_name = f"DEBUG_USER:{USER.email}"
            USER.is_active = True
            USER.save()
        
            