from django.contrib.auth.models import AbstractUser
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

STATUS_CHOICES = (
    ("simple", "simple"),
    ("pro", "pro"),
)


class UserProfile(AbstractUser):
    age = models.PositiveIntegerField(
        null=True,
        blank=True,
        validators=[MinValueValidator(18), MaxValueValidator(100)],
    )
    avatar = models.ImageField(upload_to="userAvatar/", null=True, blank=True)
    phoneNumber = PhoneNumberField(null=True, blank=True)
    status = models.CharField(default="simple", choices=STATUS_CHOICES, max_length=12)
    date_registered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        full_name = f"{self.first_name} {self.last_name}".strip()
        return full_name or self.username


class Category(models.Model):
    category_name = models.CharField(max_length=32)

    def __str__(self):
        return self.category_name


class Genre(models.Model):
    genre_name = models.CharField(max_length=32)
    category = models.ForeignKey(
        Category, on_delete=models.CASCADE, related_name="genres"
    )

    def __str__(self):
        return self.genre_name


class Director(models.Model):
    director_name = models.CharField(max_length=32)
    bio = models.TextField(null=True, blank=True)
    age = models.PositiveIntegerField(
        validators=[MinValueValidator(18), MaxValueValidator(100)],
        null=True,
        blank=True,
    )
    birth_date = models.DateField(null=True, blank=True)
    director_image = models.ImageField(upload_to="directorImage/", null=True, blank=True)

    def __str__(self):
        return self.director_name


class Country(models.Model):
    country_name = models.CharField(max_length=32)

    def __str__(self):
        return self.country_name


class Actor(models.Model):
    actor_name = models.CharField(max_length=32)
    bio = models.TextField(null=True, blank=True)
    age = models.PositiveIntegerField(
        validators=[MaxValueValidator(100)], null=True, blank=True
    )
    birth_date = models.DateField(null=True, blank=True)
    actor_image = models.ImageField(upload_to="actorImage/", null=True, blank=True)

    def __str__(self):
        return self.actor_name


class Movie(models.Model):
    TYPE_CHOICES = (
        ("144p", "144p"),
        ("480p", "480p"),
        ("720p", "720p"),
        ("1080p", "1080p"),
    )
    movie_name = models.CharField(max_length=100)
    slogan = models.CharField(max_length=100)
    year = models.DateField()
    country = models.ManyToManyField(Country, related_name="movies")
    genre = models.ManyToManyField(Genre, related_name="movies")
    director = models.ManyToManyField(Director, related_name="movies")
    actors = models.ManyToManyField(Actor, related_name="movies")
    types = models.CharField(choices=TYPE_CHOICES, max_length=12)
    movie_time = models.PositiveIntegerField()
    desc = models.TextField()
    trailer = models.URLField()
    status = models.CharField(choices=STATUS_CHOICES, max_length=12)
    movie_image = models.ImageField(upload_to="movieImage/")

    def __str__(self):
        return self.movie_name


class MovieLanguage(models.Model):
    language_name = models.CharField(max_length=32)
    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name="languages"
    )
    video_file = models.FileField(upload_to="movie/")

    def __str__(self):
        return f"{self.movie.movie_name} ({self.language_name})"


class Rating(models.Model):
    user = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name="ratings"
    )
    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name="ratings"
    )
    star = models.PositiveSmallIntegerField(
        choices=[(i, str(i)) for i in range(1, 11)], null=True, blank=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "movie"], name="unique_user_movie_rating"
            )
        ]

    def __str__(self):
        return f"{self.movie.movie_name} - {self.user.username} ({self.star})"


class Review(models.Model):
    user = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name="reviews"
    )
    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name="reviews"
    )
    parent = models.ForeignKey(
        "self",
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="replies",
    )
    comment = models.TextField(null=True, blank=True)
    created_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.created_date:%Y-%m-%d} - {self.movie.movie_name} ({self.user.username})"


class ReviewLike(models.Model):
    user = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name="review_likes"
    )
    review = models.ForeignKey(
        Review, on_delete=models.CASCADE, related_name="likes"
    )
    like = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "review"], name="unique_user_review_like"
            )
        ]

    def __str__(self):
        short_comment = (self.review.comment or "")[:20]
        return f"{short_comment} - {self.user.username}"


class Favorite(models.Model):
    user = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name="favorites"
    )
    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name="favorited_by"
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "movie"], name="unique_user_favorite_movie"
            )
        ]

    def __str__(self):
        return f"{self.user.username} -> {self.movie.movie_name}"


class History(models.Model):
    user = models.ForeignKey(
        UserProfile, on_delete=models.CASCADE, related_name="history"
    )
    movie = models.ForeignKey(
        Movie, on_delete=models.CASCADE, related_name="history_entries"
    )
    viewed = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} watched {self.movie.movie_name}"