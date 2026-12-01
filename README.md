# Splits

[![CI](https://github.com/galaskarov9/Splits/actions/workflows/ci.yml/badge.svg)](https://github.com/galaskarov9/Splits/actions/workflows/ci.yml)

A fitness tracking program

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
