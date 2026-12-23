from django.contrib import admin
from modeltranslation.admin import TabbedTranslationAdmin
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


class MovieLanguageInline(admin.TabularInline):
    model = MovieLanguage
    extra = 1


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "username",
        "first_name",
        "last_name",
        "age",
        "phoneNumber",
        "status",
        "date_registered",
    )
    list_filter = ("status", "date_registered")
    search_fields = ("username", "first_name", "last_name", "phoneNumber")


@admin.register(Category)
class CategoryAdmin(TabbedTranslationAdmin):
    list_display = ("id", "category_name")
    search_fields = ("category_name",)


@admin.register(Genre)
class GenreAdmin(TabbedTranslationAdmin):
    list_display = ("id", "genre_name", "category")
    list_filter = ("category",)
    search_fields = ("genre_name",)


@admin.register(Director)
class DirectorAdmin(TabbedTranslationAdmin):
    list_display = ("id", "director_name", "age", "birth_date")
    search_fields = ("director_name",)


@admin.register(Country)
class CountryAdmin(TabbedTranslationAdmin):
    list_display = ("id", "country_name")
    search_fields = ("country_name",)


@admin.register(Actor)
class ActorAdmin(TabbedTranslationAdmin):
    list_display = ("id", "actor_name", "age", "birth_date")
    search_fields = ("actor_name",)


@admin.register(Movie)
class MovieAdmin(TabbedTranslationAdmin):
    list_display = ("id", "movie_name", "year", "types", "movie_time", "status")
    list_filter = ("status", "types", "year", "genre", "country")
    search_fields = ("movie_name", "slogan", "desc")
    filter_horizontal = ("country", "genre", "director", "actors")
    inlines = [MovieLanguageInline]


@admin.register(MovieLanguage)
class MovieLanguageAdmin(TabbedTranslationAdmin):
    list_display = ("id", "language_name", "movie", "video_file")
    list_filter = ("language_name",)
    search_fields = ("language_name", "movie__movie_name")


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "movie", "star")
    list_filter = ("star",)
    search_fields = ("user__username", "movie__movie_name")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "movie", "parent", "created_date")
    list_filter = ("created_date",)
    search_fields = ("user__username", "movie__movie_name", "comment")


@admin.register(ReviewLike)
class ReviewLikeAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "review", "like")
    list_filter = ("like",)
    search_fields = ("user__username", "review__comment")


@admin.register(Favorite)
class FavoriteAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "movie")
    search_fields = ("user__username", "movie__movie_name")


@admin.register(History)
class HistoryAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "movie", "viewed")
    list_filter = ("viewed",)
    search_fields = ("user__username", "movie__movie_name")