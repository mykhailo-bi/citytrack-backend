from django.shortcuts import render
from rest_framework import generics, permissions, viewsets
from .models import Location, Complaint, UserProfile, Comment
from .serializers import LocationSerializer, ComplaintSerializer, UpdateComplaintSerializer, UpdateAdminStatusSerializer, ComplaintStatusSerializer, CommentSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from .permissions import IsCustomAdmin, IsAdminOrCustomAdmin
from rest_framework import status


# Create your views here.

class ComplaintView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        clerk_user = request.user
        user_profile, _ = UserProfile.objects.get_or_create(
            clerk_id=clerk_user.id,
            defaults={
                'email': clerk_user.email,
                'first_name': clerk_user.first_name or '',
                'last_name': clerk_user.last_name or ''
            }
        )

        data = request.data.copy()
        data['user_id'] = user_profile.pk

        serializer = ComplaintSerializer(data=data)
        if(serializer.is_valid()):
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request):
        clerk_user = request.user
        user_profile =  UserProfile.objects.filter(clerk_id=clerk_user.id).first()
        if not user_profile:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        
        complaint = Complaint.objects.filter(user_id=user_profile)
        serializer = ComplaintSerializer(complaint, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def put(self, request, complaint_id):
        clerk_user = request.user
        user_profile =  UserProfile.objects.filter(clerk_id=clerk_user.id).first()
        if not user_profile:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        
        try:
            complaint = Complaint.objects.get(complaint_id=complaint_id, user_id=user_profile)
        except Complaint.DoesNotExist:
            return Response({'error': 'Complaint not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer = UpdateComplaintSerializer(complaint, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, complaint_id):
        clerk_user = request.user
        user_profile =  UserProfile.objects.filter(clerk_id=clerk_user.id).first()
        if not user_profile:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)

        try:
            complaint = Complaint.objects.get(complaint_id=complaint_id, user_id=user_profile)
        except Complaint.DoesNotExist:
            return Response({'error': 'Complaint not found'}, status=status.HTTP_404_NOT_FOUND)
        
        complaint.delete()
        return Response({'status': 'Deleted succesfully'}, status=status.HTTP_204_NO_CONTENT)
    

class UserView(APIView):
    permission_classes = [IsAdminUser]
    def patch(self, request, user_id):
        try:
            user_profile = UserProfile.objects.get(clerk_id = user_id)
        except UserProfile.DoesNotExist:
            return Response({'error': 'User not found'}, status = status.HTTP_404_NOT_FOUND)
        
        serializer = UpdateAdminStatusSerializer(
            user_profile,
            data = request.data,
            partial=True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)        
    

class AdminComplaintStatusView(APIView):
    permission_classes = [IsAdminOrCustomAdmin]

    def patch(self, request, complaint_id):
        try:
            complaint = Complaint.objects.get(complaint_id=complaint_id)
        except Complaint.DoesNotExist:
            return Response({'error': 'Complaint not found'}, status=status.HTTP_404_NOT_FOUND)
        
        serializer = ComplaintStatusSerializer(
            complaint,
            data = request.data,
            partial = True
        )

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status = status.HTTP_200_OK)

        return Response(serializer.errors, status = status.HTTP_400_BAD_REQUEST)    


class CommentView(APIView):
    permission_classes = [IsAuthenticated]
    def post(self, request, complaint_id):
        clerk_user = request.user
        user_profile = UserProfile.objects.filter(clerk_id=clerk_user.id).first()

        if not user_profile:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        
        try:
            complaint = Complaint.objects.get(complaint_id=complaint_id)
        except Complaint.DoesNotExist:
            return Response({'error': 'Complaint not found'}, status=status.HTTP_404_NOT_FOUND)
        

        data = request.data.copy()
        data['user_id'] = user_profile.pk
        data['complaint_id'] = complaint.pk

        serializer = CommentSerializer

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request, complaint_id):
        try:
            complaint = Complaint.objects.get(complaint_id=complaint_id)
        except Complaint.DoesNotExist:
            return Response({'error': 'Complaint not found'}, status=status.HTTP_404_NOT_FOUND)
        
        comments = Comment.objects.filter(
            complaint_id=complaint
        ).order_by("created_at")
        
        serializer = CommentSerializer(comments, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    

    def delete(self, request, comment_id):
        clerk_user = request.user
        user_profile = UserProfile.objects.filter(clerk_id=clerk_user.id).first()
        
        if not user_profile:
            return Response({'error': 'Unauthorized'}, status=status.HTTP_401_UNAUTHORIZED)
        
        try:
            comment = Comment.objects.get(comment_id=comment_id)
        except Comment.DoesNotExist:
            return Response(
                {'error': 'Comment not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        if comment.user_id != user_profile or not user_profile.is_admin:
            return Response({'error': 'Permission denied'},status=status.HTTP_403_FORBIDDEN)

        comment.delete()
        return Response({'status': 'Deleted successfully'},status=status.HTTP_204_NO_CONTENT)


