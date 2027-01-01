FROM python:3.12-slim

# Mise à jour des paquets système Debian
RUN apt-get update && apt-get upgrade -y && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copie des dépendances
COPY requirements.txt .

# Installation des dépendances puis retrait de pip
RUN pip install --no-cache-dir -r requirements.txt \
    && pip uninstall -y pip

# Copie de l'application
COPY app.py .
COPY templates/ templates/

# Création et utilisation d'un utilisateur non-root
RUN useradd --create-home --uid 10001 appuser
USER appuser

EXPOSE 8000
ENV METRICS_PORT=9100

CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--access-logfile", "-", "--no-control-socket", "app:app"]
