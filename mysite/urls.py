from django.conf import settings
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path,include
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView


from movie_app.views import (
    UserProfileDetailAPIView,
    UserProfileListAPIView,
    CategoryDetailAPIView,
    CategoryListAPIView,
    ActorListAPIView,
    ActorDetailAPIView,
    CountryListAPIView,
    CountryDetailAPIView,
    DirectorDetailAPIView,
    DirectorListAPIView,
    FavoriteAPIView,
    GenreListAPIView,
    GenreDetailAPIView,
    MovieLanguageAPIView,
    MovieListAPIView,
    MovieDetailAPIView,
    ReviewListAPIView,
    RatingListAPIView,
    ReviewDetailAPIView,
)

urlpatterns = [
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('swagger/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger'),
]

urlpatterns += i18n_patterns(
    path('api/token/', TokenObtainPairView.as_view(), name='token'),
    path('api/token/refresh/', TokenRefreshView.as_view(), name='token-refresh'),
    path('admin/', admin.site.urls),
    path('genres/', GenreListAPIView.as_view(), name='genres'),
    path('genres/<int:pk>/', GenreDetailAPIView.as_view(), name='genre-detail'),
    path('directors/', DirectorListAPIView.as_view(), name='directors'),
    path('directors/<int:pk>/', DirectorDetailAPIView.as_view(), name='director-detail'),
    path('countries/', CountryListAPIView.as_view(), name='countries'),
    path('countries/<int:pk>/', CountryDetailAPIView.as_view(), name='country-detail'),
    path('actors/', ActorListAPIView.as_view(), name='actor-list'),
    path('actors/<int:pk>/', ActorDetailAPIView.as_view(), name='actor-detail'),
    path('categories/', CategoryListAPIView.as_view(), name='categories-list'),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'),
    path('users/', UserProfileListAPIView.as_view(), name='UserProfileListAPIView'),
    path('users/<int:pk>/', UserProfileDetailAPIView.as_view(), name='UserProfileDetailAPIView'),
    path('movies/', MovieListAPIView.as_view(), name='movie-list'),
    path('movies/<int:pk>/', MovieDetailAPIView.as_view(), name='movie-detail'),
    path('movie_languages/', MovieLanguageAPIView.as_view(), name='movie-language-list'),
    path('ratings/', RatingListAPIView.as_view(), name='rating-list'),
    path('reviews/', ReviewListAPIView.as_view(), name='review-list'),
    path('reviews/<int:pk>/', ReviewDetailAPIView.as_view(), name='review-detail'),
    path('favorite/', FavoriteAPIView.as_view(), name='favorite'),
    path('accounts/', include('allauth.urls')),
)

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)