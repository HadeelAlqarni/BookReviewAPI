from rest_framework import generics, permissions
from django.contrib.auth.models import User
from .models import Book, Review
from .serializers import RegisterSerializer, BookSerializer, ReviewSerializer, ChangePasswordSerializer
from .permissions import IsOwnerOrReadOnly
from rest_framework.response import Response


class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer


class BookListView(generics.ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookDetailView(generics.RetrieveAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer


class BookCreateView(generics.CreateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAdminUser]


class BookUpdateView(generics.UpdateAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAdminUser]


class BookDeleteView(generics.DestroyAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    permission_classes = [permissions.IsAdminUser]


class ReviewCreateView(generics.CreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):

        book_id = self.kwargs['book_id']

        book = Book.objects.get(id=book_id)

        serializer.save(
            user=self.request.user,
            book=book
        )


class ReviewListView(generics.ListAPIView):
    serializer_class = ReviewSerializer

    def get_queryset(self):

        book_id = self.kwargs['book_id']

        return Review.objects.filter(book_id=book_id)


class ReviewUpdateView(generics.UpdateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]


class ReviewDeleteView(generics.DestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated, IsOwnerOrReadOnly]

class ChangePasswordView(generics.UpdateAPIView):

    serializer_class = ChangePasswordSerializer

    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

    def update(self, request, *args, **kwargs):

        user = self.get_object()

        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():

            if not user.check_password(serializer.data.get("old_password")):

                return Response(
                    {"old_password": "Wrong password"},
                    status=400
                )

            user.set_password(serializer.data.get("new_password"))

            user.save()

            return Response(
                {"message": "Password updated successfully"},
                status=200
            )

        return Response(serializer.errors, status=400)