import jwt
import requests
from django.http import JsonResponse
from django.conf import settings

class ClerkAuthMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        self.jwks_url = settings.CLERK_JWKS_URL
        self.jwks = requests.get(self.jwks_url).json()

    def __call__(self, request):
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            request.clerk_user = None
            return self.get_response(request)

        token = auth_header.split(" ")[1]

        try:
            unverified_header = jwt.get_unverified_header(token)
            key = next(
                (k for k in self.jwks["keys"] if k["kid"] == unverified_header["kid"]),
                None
            )
            if not key:
                return JsonResponse({"error": "Invalid key ID"}, status=401)

            public_key = jwt.algorithms.RSAAlgorithm.from_jwk(key)
            decoded = jwt.decode(token, public_key, algorithms=["RS256"], audience=None)

            request.clerk_user = decoded
        except Exception as e:
            print(f"JWT validation failed: {e}")
            request.clerk_user = None

        return self.get_response(request)
