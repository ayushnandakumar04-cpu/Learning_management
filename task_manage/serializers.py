from rest_framework import serializers
from task_manage.models import Task

class TaskSerializer(serializers.ModelSerializer):

    class Meta:

        model=Task

        fields="__all__"

        read_only_fields=["id","module","created_by","created_at","updated_at"]