from rest_framework import serializers
from .models import Complaint, UserProfile, Comment
from rest_framework_gis.serializers import GeoFeatureModelSerializer

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['user', 'first_name', 'last_name', 'email', 'created_at']




class ComplaintSerializer(serializers.ModelSerializer):

    class Meta:
        model = Complaint
        fields = ['complaint_id','user', 'title', 'description', 'category', 'status', 'photo', 'created_at']

    
class UpdateComplaintSerializer(serializers.ModelSerializer):


    class Meta:
        model = Complaint
        fields = ['complaint_id','user', 'title', 'description', 'category', 'status', 'photo', 'created_at']

    

class UpdateAdminStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['is_admin']
        read_only_fields = []


class ComplaintStatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = ['status']

    
class CommentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Comment
        fields = ['comment_id','complaint','user', 'description', 'created_at']
        read_only_fields = ("comment", "created_at", "user")
