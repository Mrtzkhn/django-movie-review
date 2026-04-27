from django.contrib import admin
from .models import Genre, Person, Media, Review

admin.site.register(Genre)
admin.site.register(Person)
admin.site.register(Media)
admin.site.register(Review)
