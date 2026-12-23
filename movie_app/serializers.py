from rest_framework import serializers

from .models import (
    Actor,
    Category,
    Country,
    Director,
    Favorite,
    Genre,
    History,
    Movie,
    MovieLanguage,
    Rating,
    Review,
    ReviewLike,
    UserProfile,
)


def calc_avg_rating(movie):
    stars = [r.star for r in movie.ratings.all() if r.star is not None]
    if not stars:
        return None
    return round(sum(stars) / len(stars), 1)


class UserProfileListSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ["id", "username", "avatar"]
        read_only_fields=("id","date_registered")

class UserProfileDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = (
            "id",
            "username",
            "email",
            "first_name",
            "last_name",
            "age",
            "avatar",
            "phoneNumber",
            "status",
            "date_registered",
        )


class MovieShortSerializer(serializers.ModelSerializer):

    class Meta:
        model = Movie
        fields = ["id", "movie_name", "movie_image"]

#Сериализер жанров
class GenreListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Genre
        fields = ["id", "genre_name"]
        read_only_fields = ("id",)

class GenreDetailSerializer(serializers.ModelSerializer):
    movie_list = MovieShortSerializer(source="movies", many=True, read_only=True)

    class Meta:
        model = Genre
        fields = ["id", "genre_name", "movie_list"]
        read_only_fields = ("id",)

#Сериализер категорий
class CategoryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "category_name"]
        read_only_fields = ("id",)

class CategoryDetailSerializer(serializers.ModelSerializer):
    genre_list = GenreListSerializer(source="genres", many=True, read_only=True)

    class Meta:
        model = Category
        fields = ["id", "category_name", "genre_list"]
        read_only_fields = ("id",)

#Сериализер Режисеров
class DirectorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = ["id", "director_name"]
        read_only_fields = ("id",)

class DirectorDetailSerializer(serializers.ModelSerializer):
    movie_list = MovieShortSerializer(source="movies", many=True, read_only=True)

    class Meta:
        model = Director
        fields = [
            "id",
            "director_name",
            "bio",
            "age",
            "birth_date",
            "director_image",
            "movie_list",
        ]
        read_only_fields = ("id",)

#Сериализер стран
class CountryListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Country
        fields = ["id", "country_name"]
        read_only_fields = ("id",)

class CountryDetailSerializer(serializers.ModelSerializer):
    movie_list = MovieShortSerializer(source="movies", many=True, read_only=True)
    class Meta:
        model = Country
        fields = ["country_name", "movie_list"]

#Сериализер актеров
class ActorListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = ["id", "actor_name"]
        read_only_fields = ("id",)

class ActorDetailSerializer(serializers.ModelSerializer):
    movie_list = MovieShortSerializer(source="movies", many=True, read_only=True)

    class Meta:
        model = Actor
        fields = [
            "id",
            "actor_name",
            "bio",
            "age",
            "birth_date",
            "actor_image",
            "movie_list",
        ]
        read_only_fields = ("id",)


class MovieLanguageSerializer(serializers.ModelSerializer):
    class Meta:
        model = MovieLanguage
        fields = ["id", "language_name", "video_file", "movie"]
        read_only_fields = ("id",)


class RatingSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Rating
        fields = ["id", "user", "movie", "star"]
        read_only_fields = ("id", "user")


class ReviewListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ["id", "user", "movie", "parent", "comment", "created_date"]
        read_only_fields = ["id", "user", "created_date"]

class ReviewDetailSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    likes_count = serializers.SerializerMethodField()

    class Meta:
        model = Review
        fields = [
            "id",
            "user",
            "movie",
            "parent",
            "comment",
            "created_date",
            "likes_count",
        ]
        read_only_fields = ["id", "user", "created_date"]

    def get_likes_count(self, obj):
        return sum(1 for like in obj.likes.all() if like.like)

class ReviewLikeSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = ReviewLike
        fields = ["id", "user", "review", "like"]
        read_only_fields = ("id", "user")


class FavoriteSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = Favorite
        fields = ["id", "user", "movie"]
        read_only_fields = ("id", "user")


class HistorySerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    movie = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = History
        fields = ["id", "user", "movie", "viewed"]
        read_only_fields = ("id", "user", "viewed")


class MovieListSerializer(serializers.ModelSerializer):
    avg_rating = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = [
            "id",
            "movie_name",
            "status",
            "movie_image",
            "avg_rating",
        ]
        read_only_fields = ("id",)

    def get_avg_rating(self, obj):
        return calc_avg_rating(obj)

class MovieDetailSerializer(serializers.ModelSerializer):
    country = CountryListSerializer(many=True, read_only=True)
    genre = GenreListSerializer(many=True, read_only=True)
    director = DirectorDetailSerializer(many=True, read_only=True)
    actors = ActorDetailSerializer(many=True, read_only=True)
    languages = MovieLanguageSerializer(many=True, read_only=True)
    reviews = ReviewListSerializer(many=True, read_only=True)
    avg_rating = serializers.SerializerMethodField()

    class Meta:
        model = Movie
        fields = ["id","movie_name","slogan","year","country","genre","director","actors","types","movie_time","desc","trailer","status","movie_image","languages","reviews","avg_rating",]
        read_only_fields = ("id",)

    def get_avg_rating(self, obj):
        return calc_avg_rating(obj)