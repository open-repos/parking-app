FROM python:3.10-slim

ENV PYTHONDONTWRITEBYTECODE 1
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# ✅ Installer les outils nécessaires AVANT les pip install
RUN apt-get update && apt-get install -y \
    build-essential gcc libpq-dev binutils \
    libproj-dev gdal-bin libgdal-dev libgeos-dev \
    && pip install --upgrade pip setuptools wheel

ARG ENV=production

COPY requirements.txt .
COPY requirements-dev.txt .

RUN pip install -r requirements.txt
RUN if [ "$ENV" = "development" ]; then pip install -r requirements-dev.txt; fi

COPY . /app

COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

ENTRYPOINT ["/entrypoint.sh"]