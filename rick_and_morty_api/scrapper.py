import requests

from django.conf import settings
from rick_and_morty_api.models import Character


def scrape_characters() -> list[Character]:
    next_url = settings.RICK_AND_MORTY_CHARACTER_URL
    characters_result = []
    while next_url is not None:
        characters_response = requests.get(next_url).json()
        next_url =  characters_response["info"]["next"]
        for character in characters_response["results"]:
            characters_result.append(
                Character(
                    api_id=character["id"],
                    name=character["name"],
                    status=character["status"],
                    species=character["species"],
                    gender=character["gender"],
                    image=character["image"]
                )
            )
    return characters_result


def save_characters(characters) -> None:
    for character in characters:
        character.save()


def sync_characters() -> None:
    characters = scrape_characters()
    save_characters(characters)
