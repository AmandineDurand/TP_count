FROM python:3.12-slim

# Installer les dépendances système nécessaires
RUN apt-get update && apt-get install -y build-essential && rm -rf /var/lib/apt/lists/*

# Définir le répertoire de travail
WORKDIR /app

# Copier les fichiers de dépendances
COPY pyproject.toml uv.lock ./

# Installer pip et uv (gestionnaire de dépendances ultra-rapide)
RUN pip install --upgrade pip && pip install uv


# Installer les dépendances du projet
RUN uv pip install --system --compile pyproject.toml
# Installer fastapi, uvicorn et sqlalchemy explicitement pour garantir leur présence
RUN pip install fastapi uvicorn[standard] sqlalchemy psycopg2-binary

# Copier le code de l'application
COPY app ./app

# Exposer le port utilisé par FastAPI
EXPOSE 8000

# Commande de démarrage
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
