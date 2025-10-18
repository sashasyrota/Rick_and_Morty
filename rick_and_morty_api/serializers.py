from rest_framework import serializers

from rick_and_morty_api.models import Character


class CharacterSerializer(serializers.ModelSerializer):
    class Meta:
        model = Character
        fields = ("api_id", "name", "status", "species", "gender", "image")
