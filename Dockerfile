FROM python:3.10.8-slim

LABEL author="sasha.syrota15@gmail.com"

ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY . /app

RUN pip install -r requirements.txt
