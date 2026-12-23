from modeltranslation.translator import register, TranslationOptions
from .models import Category, Genre, Director, Country, Actor, Movie, MovieLanguage


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('category_name',)


@register(Genre)
class GenreTranslationOptions(TranslationOptions):
    fields = ('genre_name',)


@register(Director)
class DirectorTranslationOptions(TranslationOptions):
    fields = ('director_name', 'bio')


@register(Country)
class CountryTranslationOptions(TranslationOptions):
    fields = ('country_name',)


@register(Actor)
class ActorTranslationOptions(TranslationOptions):
    fields = ('actor_name', 'bio')


@register(Movie)
class MovieTranslationOptions(TranslationOptions):
    fields = ('movie_name', 'slogan', 'desc')


@register(MovieLanguage)
class MovieLanguageTranslationOptions(TranslationOptions):
    fields = ('language_name',)