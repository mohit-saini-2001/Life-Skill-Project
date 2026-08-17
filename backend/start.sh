#!/bin/bash
set -e

echo "Starting Life Skills App Backend..."

if [ ! -d "migrations" ]; then
    echo "Initializing database for first time..."
    flask db init
    flask db migrate -m "Initial Migration"
fi

echo "Running database migrations..."
flask db upgrade

chown -R 1000:1000 /app/backend/life_skills_app.db

echo "populating database with initial values"
flask seed-db

echo "Starting Flask application..."
exec python app.py
