from django.shortcuts import render,get_object_or_404

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework import permissions
from rest_framework import serializers
from Enrolled_manage.models import Enrollment
from rest_framework.generics import RetrieveUpdateDestroyAPIView
from review.serializers import ReviewSerilazers
from review.models import Review
from review.permissions import IsEnroll


class ReviewListView(APIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def get(self,request):

        instance = Review.objects.all()

        serializer_instance = ReviewSerilazers(instance,many=True)

        return Response(data=serializer_instance.data)

class ReviewCreateView(APIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def post(self,request,pk=None):
    
            enrollement_id = pk
    
            enrollement_object = get_object_or_404(Enrollment,id=enrollement_id)
            
            if enrollement_object.created_by != request.user:
    
                raise serializers.ValidationError("You cannot review this enrollment")
    
            form_data = request.data
    
            serializer_instantce = ReviewSerilazers(data=form_data)

            if serializer_instantce.is_valid():
    
                serializer_instantce.save(enrollment=enrollement_object)

                response_data = {

                     'message':"Review submitted successfully",
                     "data":serializer_instantce.data
                }
        
                return Response(data=response_data)

            return Response(data=serializer_instantce.errors)
        
class ReviewRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsEnroll]

    serializer_class = ReviewSerilazers

    queryset = Review.objects.all()