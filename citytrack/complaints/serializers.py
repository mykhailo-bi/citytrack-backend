from rest_framework import serializers
from .models import Complaint, UserProfile, Comment, DormitoryBuilding, DormitoryFloor, DormitoryRoom, ComplaintCategory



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
    room = DormitoryRoomSerializer(read_only=True)
    class Meta:
        model = UserProfile
        fields = ['user', 'first_name', 'last_name', 'email', 'room', 'photo_url', 'is_admin']


class UpdateUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'email', 'photo_url']


class UpdateUserRoomSerializer(serializers.Serializer):
    building_number = serializers.CharField()
    floor_number = serializers.IntegerField()
    room_number = serializers.CharField()


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ComplaintCategory
        fields = ['name']


class UserComplaintSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['first_name', 'last_name', 'photo_url']

class ComplaintSerializer(serializers.ModelSerializer):
    category = CategorySerializer(read_only=True)
    room = DormitoryRoomSerializer(read_only=True)
    user = UserComplaintSerializer(read_only=True)
    class Meta:
        model = Complaint
        fields = ['complaint_id', 'user', 'title', 'description', 'category', 'status', 'photo_url', 'created_at', 'counter','room']
        read_only_fields = ['counter', 'complaint_id', 'created_at', 'user', 'status']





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
        fields = ['comment_id','complaint','user','user_name', 'description', 'created_at']
        read_only_fields = ("created_at", "user",'complaint')

    def get_user_name(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}".strip()


class ComplaintCountSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = ['counter']
        read_only_fields = ['counter']

from django.contrib.auth.models import User

class UserRegistrationSerializer(serializers.Serializer):
    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
    first_name = serializers.CharField(max_length=50)
    last_name = serializers.CharField(max_length=50)
    building_number = serializers.CharField()
    floor_number = serializers.IntegerField()
    room_number = serializers.CharField()

    def create(self, validated_data):
        # Extract room data
        building_num = validated_data.pop('building_number')
        floor_num = validated_data.pop('floor_number')
        room_num = validated_data.pop('room_number')

        # Get or create room
        try:
            building = DormitoryBuilding.objects.get(number=building_num)
        except DormitoryBuilding.DoesNotExist:
            raise serializers.ValidationError({"building_number": "Building not found."})

        floor, _ = DormitoryFloor.objects.get_or_create(building=building, floor_number=floor_num)
        room, _ = DormitoryRoom.objects.get_or_create(floor=floor, room_number=room_num)

        # Create user
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        # Create user profile
        UserProfile.objects.create(
            user=user,
            first_name=validated_data['first_name'],
            last_name=validated_data['last_name'],
            email=validated_data['email'],
            room=room
        )
        return user
