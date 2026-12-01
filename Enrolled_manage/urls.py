from django.urls import path

from Enrolled_manage.views import EnrollmentCreateView,EnrollmentRetrieveUpdateDeleteView


urlpatterns = [

    path('course/<int:pk>/enroll/',EnrollmentCreateView.as_view()),
    path('enroll/<int:pk>/',EnrollmentRetrieveUpdateDeleteView.as_view())

]