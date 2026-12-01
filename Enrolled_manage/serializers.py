from rest_framework import serializers

from Enrolled_manage.models import Enrollment

from course_manage.models import Course
from course_manage.serializers import CourseSerializer

class EnrollmentSerializer(serializers.ModelSerializer):

    course = serializers.SerializerMethodField(read_only=True)

    class Meta:

        model = Enrollment

        fields = "__all__" 

        read_only_fields = ["id","course","created_by","created_at","updated_at"]

    def get_course(self,obj):

         course_object = Course.objects.filter(course=obj)

         serializer_instance = CourseSerializer(course_object,many=True)

         return serializer_instance.data