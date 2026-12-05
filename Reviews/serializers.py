from rest_framework import serializers
from Reviews.models import Review
from course_manage.serializers import CourseSerializer

class ReviewSerializer(serializers.ModelSerializer):

    course = CourseSerializer(read_only=True)
    

    class Meta:

        model = Review

        fields='__all__'

        read_only_fields=["id","created_at","updated_at","student","course","feedback","rating"]
