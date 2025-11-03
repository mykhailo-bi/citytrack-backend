import requests
from django.conf import settings
from .models import UserProfile

class ClerkAuthMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        auth_header = request.headers.get("Authorization")
        if auth_header and auth_header.startswith("Bearer "):
            token = auth_header.split("Bearer ")[1]
            try:
                response = requests.get(
                    "https://api.clerk.dev/v1/me",
                    headers={
                        "Authorization": f"Bearer {token}",
                        "Content-Type": "application/json"
                    },
                )
                if response.status_code == 200:
                    data = response.json()
                    clerk_id = data["id"]
                    email = data["email_addresses"][0]["email_address"]
                    first_name = data.get("first_name", "")
                    last_name = data.get("last_name", "")

                    user_profile, created = UserProfile.objects.get_or_create(
                        clerk_id=clerk_id,
                        defaults={
                            "email": email,
                            "first_name": first_name,
                            "last_name": last_name
                        },
                    )
                    request.user_profile = user_profile
            except Exception as e:
                print(f"Clerk middleware error: {e}")

        return self.get_response(request)
