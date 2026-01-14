from django.contrib import admin
from .models import Complaint, UserProfile, Comment
# Register your models here.
admin.site.register(Complaint)
admin.site.register(UserProfile)

admin.site.register(Comment)