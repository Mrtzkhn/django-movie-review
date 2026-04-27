from django.db import models
from django.utils.text import slugify

from account.models import User


# Genre model
class Genre(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


# Person model
class Person(models.Model):
    name = models.CharField(max_length=255)

    def __str__(self):
        return self.name


# Media model
class Media(models.Model):
    type = models.CharField(max_length=255, help_text='movie or serial')
    title = models.CharField(max_length=255, unique=True)
    slug = models.SlugField(unique=True, blank=True)
    genre = models.ManyToManyField(Genre, related_name='movies')
    director = models.ForeignKey(
        Person, on_delete=models.SET_NULL, null=True, related_name='directed_movies'
    )
    top_cast = models.ManyToManyField(Person, related_name='acted_movies')
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    IMDb = models.DecimalField(max_digits=4, decimal_places=2, help_text="Rating out of 10. Example: 8.5")
    country_of_production = models.CharField(max_length=255)
    release_year = models.PositiveIntegerField(help_text="Year the movie was released")
    description = models.TextField(blank=True, help_text="Optional description about the movie")
    image = models.ImageField(
        upload_to='static/pics/posters/',
        null=True,
        blank=True,
        help_text="Upload a poster or image"
    )

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug or slugify(self.title) != self.slug:  # Only generate slug if it's not set
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)  # This calls the parent class's save method


# Review model
class Review(models.Model):
    media = models.ForeignKey(
        Media, on_delete=models.CASCADE, related_name="reviews"
    )
    user = models.ForeignKey(
        User, on_delete=models.CASCADE, related_name="reviews"
    )
    review_content = models.TextField(help_text="Write your review here")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ("media", "user")  # Ensure a user can only review a media once
        ordering = ["-created_at"]

    def __str__(self):
        return f"Review by {self.user.username}"
