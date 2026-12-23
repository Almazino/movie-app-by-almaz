from rest_framework import generics, filters
from rest_framework.permissions import (AllowAny,IsAdminUser,IsAuthenticated,IsAuthenticatedOrReadOnly,)
from django_filters.rest_framework import DjangoFilterBackend
from .filters import MovieFilter
from .models import (
    Actor,
    Category,
    Country,
    Director,
    Favorite,
    Genre,
    Movie,
    MovieLanguage,
    Rating,
    Review,
    UserProfile,
)
from .pagination import MovieSetPagination, GenreSetPagination, CategorySetPagination
from .permissions import IsOwnerOrReadOnly, IsSelfOrAdmin
from .serializers import (
    UserProfileDetailSerializer,
    UserProfileListSerializer,
    ActorDetailSerializer,
    ActorListSerializer,
    CategoryDetailSerializer,
    CategoryListSerializer,
    CountryDetailSerializer,
    CountryListSerializer,
    DirectorDetailSerializer,
    DirectorListSerializer,
    FavoriteSerializer,
    GenreListSerializer,
    GenreDetailSerializer,
    MovieDetailSerializer,
    MovieLanguageSerializer,
    MovieListSerializer,
    RatingSerializer,
    ReviewListSerializer,
    ReviewDetailSerializer,
)


class UserProfileListAPIView(generics.ListAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileListSerializer
    permission_classes = [IsAdminUser]


class UserProfileDetailAPIView(generics.RetrieveAPIView):
    queryset = UserProfile.objects.all()
    serializer_class = UserProfileDetailSerializer
    permission_classes = [IsSelfOrAdmin]


class CategoryListAPIView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryListSerializer
    pagination_class = CategorySetPagination
    permission_classes = [AllowAny]


class CategoryDetailAPIView(generics.RetrieveAPIView):
    queryset = Category.objects.all()
    serializer_class = CategoryDetailSerializer
    permission_classes = [AllowAny]


class GenreListAPIView(generics.ListAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreListSerializer
    pagination_class = GenreSetPagination
    permission_classes = [AllowAny]


class GenreDetailAPIView(generics.RetrieveAPIView):
    queryset = Genre.objects.all()
    serializer_class = GenreDetailSerializer
    permission_classes = [AllowAny]


class DirectorListAPIView(generics.ListAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorListSerializer
    permission_classes = [AllowAny]


class DirectorDetailAPIView(generics.RetrieveAPIView):
    queryset = Director.objects.all()
    serializer_class = DirectorDetailSerializer
    permission_classes = [AllowAny]


class CountryListAPIView(generics.ListAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryListSerializer
    permission_classes = [AllowAny]


class CountryDetailAPIView(generics.RetrieveAPIView):
    queryset = Country.objects.all()
    serializer_class = CountryDetailSerializer
    permission_classes = [AllowAny]


class ActorListAPIView(generics.ListAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorListSerializer
    permission_classes = [AllowAny]


class ActorDetailAPIView(generics.RetrieveAPIView):
    queryset = Actor.objects.all()
    serializer_class = ActorDetailSerializer
    permission_classes = [AllowAny]


class MovieListAPIView(generics.ListAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieListSerializer
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = MovieFilter
    search_fields = ['movie_name']
    ordering_fields = ['year']
    pagination_class = MovieSetPagination
    permission_classes = [AllowAny]


class MovieDetailAPIView(generics.RetrieveAPIView):
    queryset = Movie.objects.all()
    serializer_class = MovieDetailSerializer
    permission_classes = [AllowAny]


class MovieLanguageAPIView(generics.ListAPIView):
    queryset = MovieLanguage.objects.all()
    serializer_class = MovieLanguageSerializer
    permission_classes = [AllowAny]


class RatingListAPIView(generics.ListAPIView):
    queryset = Rating.objects.all()
    serializer_class = RatingSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ReviewListAPIView(generics.ListAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewListSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]


class ReviewDetailAPIView(generics.RetrieveAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewDetailSerializer
    permission_classes = [IsOwnerOrReadOnly]


class FavoriteAPIView(generics.ListAPIView):
    queryset = Favorite.objects.all()
    serializer_class = FavoriteSerializer
    permission_classes = [IsAuthenticated]