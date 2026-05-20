from django.urls import path
from .views import *

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [

    path('register/', RegisterView.as_view()),

    path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),

    path('change-password/', ChangePasswordView.as_view()),

    path('books/', BookListView.as_view()),
    path('books/<int:pk>/', BookDetailView.as_view()),

    path('books/create/', BookCreateView.as_view()),
    path('books/<int:pk>/update/', BookUpdateView.as_view()),
    path('books/<int:pk>/delete/', BookDeleteView.as_view()),

    path('books/<int:book_id>/reviews/', ReviewListView.as_view()),
    path('books/<int:book_id>/reviews/create/', ReviewCreateView.as_view()),

    path('reviews/<int:pk>/update/', ReviewUpdateView.as_view()),
    path('reviews/<int:pk>/delete/', ReviewDeleteView.as_view()),

]