import os

from django.db import IntegrityError

from rick_and_morty_api.models import Character

from celery import shared_task

from rick_and_morty_api.scrapper import sync_characters

os.environ.setdefault("FORKED_BY_MULTIPROCESSING", "1")

@shared_task
def run_sync_with_api():
    try:
        sync_characters()
    except IntegrityError as e:
        print(e)