from rest_framework import serializers
from .models import Complaint, Location, UserProfile, Comment
from rest_framework_gis.serializers import GeoFeatureModelSerializer

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['clerk_id', 'first_name', 'last_name', 'email', 'created_at']

class LocationSerializer(GeoFeatureModelSerializer):
    class Meta:
        model = Location
        geo_field = "point"
        fields = ['location_id', 'region', 'point']


class ComplaintSerializer(serializers.ModelSerializer):
    location = LocationSerializer()

    class Meta:
        model = Complaint
        fields = ['complaint_id','user_id', 'title', 'description', 'category', 'status', 'photo', 'created_at','location']

    def create(self, validated_data):
        location_data = validated_data.pop('location')
        location_instance, created = Location.objects.get_or_create(
            point = location_data.get('point'),
            defaults={'region': location_data.get('region')}
        )

        complaint = Complaint.objects.create(
            location=location_instance, 
            **validated_data
        )

        return complaint
    
class UpdateComplaintSerializer(serializers.ModelSerializer):
    location = LocationSerializer()

    class Meta:
        model = Complaint
        fields = ['complaint_id','user_id', 'title', 'description', 'category', 'status', 'photo', 'created_at' ,'location']

    def create(self, validated_data):
        location_data = validated_data.pop('location')
        location_instance, created = Location.objects.get_or_create(
            point = location_data.get('point'),
            defaults={'region': location_data.get('region')}
        )

        complaint = Complaint.objects.create(
            location=location_instance, 
            **validated_data
        )

        return complaint
    
    def update(self, instance, validated_data):
        location_data = validated_data.pop('location', None)
    
        if location_data:
            location, created = Location.objects.get_or_create(
                region=location_data.get('region'),
                point=location_data.get('point')
            )
            instance.location = location
    
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
    
        instance.save()
        return instance
    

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
        fields = ['comment_id','complaint_id','user_id', 'description', 'created_at']
        read_only_fields = ("comment_id", "created_at", "user_id")
