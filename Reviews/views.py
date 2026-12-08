from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from rest_framework_simplejwt.authentication import JWTAuthentication
from Reviews.permissions import IsReview
from Reviews.models import Review
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from Reviews.serializers import ReviewSerializer
from course_manage.models import Course
from rest_framework.generics import RetrieveUpdateDestroyAPIView
# Create your views here.

class ReviewList(APIView):
      authentication_classes = [JWTAuthentication]
      permission_classes = [IsAuthenticated]

      
      def get(self,request):

        instance = Review.objects.all()

        serializer_instance = ReviewSerializer(instance,many=True)

        return Response(data=serializer_instance.data)
     
class ReviewcreateView(APIView):
        authentication_classes = [JWTAuthentication]
        permission_classes = [IsAuthenticated]
        
        def post(self,request,pk=None):
            course_id=pk
            form_data=request.data
            course_obj=get_object_or_404(Course,id=course_id)
            self.check_object_permissions(request,course_obj)
            seializer_instance=ReviewSerializer(data=form_data)
            if seializer_instance.is_valid():
                seializer_instance.save(course=course_obj,student=request.user)
                return Response(data=seializer_instance.data)
            else:
                return Response(data=seializer_instance.errors)

class ReviewRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsReview]

    serializer_class = ReviewSerializer

    queryset = Review.objects.all()
    