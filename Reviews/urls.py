from django.urls import path
from Reviews.views import ReviewcreateView,ReviewRetrieveUpdateDeleteView,ReviewList

urlpatterns=[
    path('list/',ReviewList.as_view()),
    path('<int:pk>/create',ReviewcreateView.as_view()),
    path('retrieve/<int:pk>',ReviewRetrieveUpdateDeleteView.as_view())

]