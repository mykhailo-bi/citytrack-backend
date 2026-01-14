from django.db import models
from django.contrib.auth.models import User


COMPLAINT_STATUS = [
    ('pending', 'На розгляді'),
    ('published', 'Опубліковано'),
    ('denied', 'Відхилено')
]



class UserProfile(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='profile', 
        primary_key=True
    )
    email = models.EmailField()
    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    class Meta:
        db_table = "user_profile"



class Complaint(models.Model):
    complaint_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.IntegerField()
    status = models.CharField(max_length=50, choices=COMPLAINT_STATUS, default='pending')
    photo_url = models.ImageField(upload_to='complaint_photos/', blank=True, null=True)
    

    def __str__(self):
        return f"{self.title}, ({self.category})"
    
    class Meta:
        db_table = 'complaint'


class Comment(models.Model):
    comment_id = models.AutoField(primary_key=True)
    complaint = models.ForeignKey(Complaint, on_delete=models.CASCADE)
    user = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'comment'

    
