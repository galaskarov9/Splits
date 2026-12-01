# Splits

[![CI](https://github.com/galaskarov9/Splits/actions/workflows/ci.yml/badge.svg)](https://github.com/galaskarov9/Splits/actions/workflows/ci.yml)

Splits is a fitness tracking app that imports your Garmin activity files and breaks each workout down into splits, routes and stats. It's built with a FastAPI backend, Postgres with PostGIS for the route data, and a React Native mobile app.

## Getting started

You need [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running.

1. Create your local settings file from the template, then set your own password in it:

   ```bash
   cp .env.example .env
   ```

2. Start the database (Postgres with PostGIS) and Redis:

   ```bash
   docker compose up -d
   ```

3. Check that both containers are running:

   ```bash
   docker compose ps
   ```

To stop them, run `docker compose down`. Your database data is kept in a Docker volume, so it survives restarts.

## Running the backend

You need Python 3.11. Run these commands from the `backend/` folder.

1. Create a virtual environment and activate it:

   ```bash
   cd backend
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the development server:

   ```bash
   fastapi dev app/main.py
   ```

   It reloads when you change the code. Open http://127.0.0.1:8000/health to check it's running, or http://127.0.0.1:8000/docs for the interactive API docs.

4. Run the tests:

   ```bash
   pytest
   ```

Each time you open a new terminal, activate the virtual environment again with `source .venv/bin/activate`.

## Contributing

The repo uses pre-commit to run ruff (linting and formatting) and mypy (type checks) before every commit. With the virtual environment active, install the hooks once:

```bash
pre-commit install
```

The same checks, plus the tests, run on GitHub for every pull request.
