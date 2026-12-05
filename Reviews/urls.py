from django.urls import path
from Reviews.views import ReviewListcreateView,ReviewRetrieveUpdateDeleteView

urlpatterns=[

    path('<int:pk>/create',ReviewListcreateView.as_view()),
    path('retrieve/<int:pk>',ReviewRetrieveUpdateDeleteView.as_view())

]