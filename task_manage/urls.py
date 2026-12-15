from django.urls import path
from task_manage.views import TaskCreateview,TaskRetrieveUpdateDeleteView

urlpatterns=[
    path('<int:pk>/manage',TaskCreateview.as_view()),
    path('manage/<int:pk>',TaskRetrieveUpdateDeleteView.as_view())
]