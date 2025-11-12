from clerk_backend_api import authenticate_request, AuthenticateRequestOptions, Clerk
from django.conf import settings
import os
from django.contrib.auth import get_user_model
from rest_framework import authentication

User = get_user_model()

class ClerkAuthentication(authentication.BaseAuthentication):
    def authenticate(self, request):
        auth_header = request.headers.get('Authorization')
        print(request.headers.get('Authorization'))
        if 'Authorization' not in request.headers:
            return None
        
        try:
            request_state = authenticate_request(
                request,
                AuthenticateRequestOptions(secret_key=os.getenv('CLERK_SECRET_KEY'))
            )

            if not request_state.is_signed_in:
                print("Authentication failed!", request_state.message)
                return None

            payload = request_state.payload

            user, _ = User.objects.get_or_create(
                username=payload["sub"],
                defaults={"email": payload.get("email", "")}
            )
            return (user, None)

        except Exception as e:
            print(e)
            return None
    