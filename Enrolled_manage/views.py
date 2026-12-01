from django.shortcuts import render,get_object_or_404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework import permissions
from rest_framework.generics import RetrieveUpdateDestroyAPIView

from course_manage.models import Course

from Enrolled_manage.serializers import EnrollmentSerializer
from Enrolled_manage.models import Enrollment
from Enrolled_manage.permissions import IsEnrolled

class EnrollmentCreateView(APIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [permissions.IsAuthenticated]

    def post(self,request,pk=None):

        course_id = pk

        course_object =  get_object_or_404(Course,id=course_id)
        self.check_object_permissions(request,course_object)
        form_data = request.data

        serializer_instance = EnrollmentSerializer(data=form_data)

        if serializer_instance.is_valid():

            serializer_instance.save(created_by=request.user,course=course_object)

            return Response(data=serializer_instance.data)

        return Response(data=serializer_instance.errors)

class EnrollmentRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):

    authentication_classes = [JWTAuthentication]

    permission_classes = [IsEnrolled]

    serializer_class = EnrollmentSerializer

    queryset = Enrollment.objects.all()