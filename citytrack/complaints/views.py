from django.shortcuts import render
from rest_framework import generics, permissions, viewsets
from .models import Location, Complaint, UserProfile
from .serializers import LocationSerializer, ComplaintSerializer, UpdateComplaintSerializer
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework import status


# Create your views here.

class ComplaintView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        user = request.user_profile
        if not user:
            return Response({'error: Unauthorized'}, status = status.HTTP_401_UNAUTHORIZED)
        
        data = request.data.copy()
        data['user'] = user.id

        serializer_class = ComplaintSerializer(data=data)
        if(serializer_class.is_valid()):
            serializer_class.save()
            return Response(serializer_class.data, status=status.HTTP_201_CREATED)
        return Response(serializer_class.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def get(self, request):
        user = request.user_profile
        if not user:
            return Response({'error: Unauthorized'}, status = status.HTTP_401_UNAUTHORIZED)
        complaint = Complaint.objects.filter(user=user)
        serializer_class = ComplaintSerializer(complaint, many=True)
        return Response(serializer_class.data, status=status.HTTP_200_OK)
    
    def put(self, request, complaint_id):
        user = request.user_profile
        if not user:
            return Response({'error: Unauthorized'}, status = status.HTTP_401_UNAUTHORIZED)
        
        try:
            complaint = Complaint.objects.get(complaint_id=complaint_id, user=user)
        except Complaint.DoesNotExist:
            return Response({'error: Complaint not found'}, status=status.HTTP_404_NOT_FOUND)

        serializer_class = ComplaintSerializer(complaint, data=request.data, partial=True)
        if serializer_class.is_valid():
            serializer_class.save()
            return Response(serializer_class.data, status=status.HTTP_200_OK)
        return Response(serializer_class.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def delete(self, request, complaint_id):
        user = request.user_profile
        if not user:
            return Response({'error: Unauthorized'}, status = status.HTTP_401_UNAUTHORIZED)
        
        try:
            complaint = Complaint.objects.get(complaint_id=complaint_id, user=user)
        except Complaint.DoesNotExist:
            return Response({'error: Complaint not found'}, status=status.HTTP_404_NOT_FOUND)
        
        complaint.delete()
        return Response({'status: Deleted succesfully'}, status=status.HTTP_204_NO_CONTENT)
        

        

        



