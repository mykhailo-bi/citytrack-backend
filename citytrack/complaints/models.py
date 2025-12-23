from django.db import models
from django.contrib.gis.db import models as gis_models

CATEGORY_CHOICES = [
    ('pothole', 'Ями'),
    ('lights', 'Аварійне освітлення'),
    ('traffic', 'Затори'),
    ('other', 'Інше')
]

COMPLAINT_STATUS = [
    ('pending', 'На розгляді'),
    ('published', 'Опубліковано'),
    ('denied', 'Відхилено')
]

REGION_CHOICES = [
    ('Halytskyi', 'Галицький'),
    ('Lychakivskyi', 'Личаківський'),
    ('Shevchenkivskyi', 'Шевченківський'),
    ('Frankivskyi', 'Франківський'),
    ('Sykhivskyi', 'Сихівський'),
    ('Zaliznychnyi', 'Залізничний')
]

class UserProfile(models.Model):
    clerk_id = models.CharField(max_length=100, primary_key=True, unique=True)
    email = models.EmailField()
    first_name = models.CharField(max_length=50, blank=True)
    last_name = models.CharField(max_length=50, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    is_admin = models.BooleanField(default=False)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
    class Meta:
        db_table = "user_profile"


class Location(models.Model):
    location_id = gis_models.AutoField(primary_key=True)
    region = gis_models.CharField(max_length=100, choices=REGION_CHOICES, null=True, blank=True)
    point = gis_models.PointField(geography=True, null=True, blank=True)

    def __str__(self):
        return f"{self.region}, ({self.point})"
    
    class Meta:
        db_table = 'location'

class Complaint(models.Model):
    complaint_id = models.AutoField(primary_key=True)
    user_id = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    location = models.ForeignKey(Location, on_delete=models.CASCADE)
    title = models.CharField(max_length=200)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.CharField(max_length=100, choices=CATEGORY_CHOICES)
    status = models.CharField(max_length=50, choices=COMPLAINT_STATUS, default='pending')
    photo = models.ImageField(upload_to='complaint_photos/', blank=True, null=True)
    

    def __str__(self):
        return f"{self.title}, ({self.category})"
    
    class Meta:
        db_table = 'complaints'


class Comment(models.Model):
    comment_id = models.AutoField(primary_key=True)
    complaint_id = models.ForeignKey(Complaint, on_delete=models.CASCADE)
    user_id = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    
