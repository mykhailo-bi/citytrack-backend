from rest_framework.permissions import BasePermission
from .models import UserProfile

class IsCustomAdmin(BasePermission):
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        try:
            profile = UserProfile.objects.get(clerk_id = request.user.id)
            return profile.is_admin
        except UserProfile.DoesNotExist:
            return False