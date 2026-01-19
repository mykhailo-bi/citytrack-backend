from rest_framework import serializers
from .models import Complaint, UserProfile, Comment, DormitoryBuilding, DormitoryFloor, DormitoryRoom



class DormitoryBuildingSerializer(serializers.ModelSerializer):
    class Meta:
        model = DormitoryBuilding
        fields = ("number", "address")


class DormitoryFloorSerializer(serializers.ModelSerializer):
    building = DormitoryBuildingSerializer()

    class Meta:
        model = DormitoryFloor
        fields = ("floor_number", "building")


class DormitoryRoomSerializer(serializers.ModelSerializer):
    floor = DormitoryFloorSerializer()

    class Meta:
        model = DormitoryRoom
        fields = ("room_number", "floor")


class UserSerializer(serializers.ModelSerializer):
    room = DormitoryRoomSerializer()
    class Meta:
        model = UserProfile
        fields = ['user', 'first_name', 'last_name', 'email', 'created_at', 'room']

class UpdateUserSerializer(serializers.ModelSerializer):
    room = DormitoryRoomSerializer()
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'email']


class ComplaintSerializer(serializers.ModelSerializer):

    class Meta:
        model = Complaint
        fields = ['complaint_id','user', 'title', 'description', 'category', 'status', 'photo_url', 'created_at']

    
class UpdateComplaintSerializer(serializers.ModelSerializer):


    class Meta:
        model = Complaint
        fields = ['complaint_id','user', 'title', 'description', 'category', 'status', 'photo_url', 'created_at']

    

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
    user_name = serializers.SerializerMethodField()
    class Meta:
        model = Comment
        fields = ['comment_id','complaint','user_name', 'description', 'created_at']
        read_only_fields = ("comment", "created_at", "user")

    def get_user_name(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}".strip()
