import random

from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.request import Request
from rest_framework.response import Response

from rick_and_morty_api.models import Character
from rick_and_morty_api.serializers import CharacterSerializer


@api_view(["GET"])
def get_random_character(request: Request):
    pks = Character.objects.values_list('pk', flat=True)
    random_pk = random.choice(pks)
    random_obj = Character.objects.get(pk=random_pk)
    serializer = CharacterSerializer(random_obj)
    return Response(serializer.data, status=status.HTTP_200_OK)