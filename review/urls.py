from django.urls import path

from review.views import ReviewListView
from review.views import ReviewCreateView
from review.views import ReviewRetrieveUpdateDeleteView

urlpatterns = [

    path('list/',ReviewListView.as_view()),

    path('<int:pk>/enroll/',ReviewCreateView.as_view()),

    path('enroll/<int:pk>/',ReviewRetrieveUpdateDeleteView.as_view()),
]