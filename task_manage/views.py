from django.shortcuts import render,get_object_or_404
from rest_framework.views import APIView
from rest_framework import authentication,permissions
from rest_framework import serializers
from task_manage.serializers import TaskSerializer
from task_manage.permissions import IsTask
from rest_framework.response import Response
from module_manage.models import Module
from task_manage.models import Task
from rest_framework.generics import RetrieveUpdateDestroyAPIView
# Create your views here.

class TaskCreateview(APIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[permissions.IsAuthenticated]
    def post(self,request,pk=None):
        module_obj=get_object_or_404(Module,id=pk)
        if module_obj.trainer != request.user:

            raise serializers.ValidationError("You can't add task in this module")

        serializers_instance = TaskSerializer(data=request.data)

        if serializers_instance.is_valid():

            serializers_instance.save(created_by=request.user,module=module_obj)

            return Response(data=serializers_instance.data)
        else:

           return Response(data=serializers_instance.errors)
    
class TaskRetrieveUpdateDeleteView(RetrieveUpdateDestroyAPIView):
    authentication_classes=[authentication.TokenAuthentication]
    permission_classes=[IsTask]

    serializer_class=TaskSerializer

    queryset=Task.objects.all()