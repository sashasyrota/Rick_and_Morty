from django.contrib import admin
from django.urls import path
from rest_framework.urls import app_name

from rick_and_morty_api.views import get_random_character


app_name="character_api"

urlpatterns = [
    path("characters/random/", get_random_character, name="random_character"),
]
