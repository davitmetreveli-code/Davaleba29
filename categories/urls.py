from django.urls import path
from .views import ReviewListCreateView, ReviewDetailDeleteView

urlpatterns = [
    path('reviews/', ReviewListCreateView.as_view()),
    path('reviews/<uuid:uuid>/', ReviewDetailDeleteView.as_view()),
]