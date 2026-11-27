#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

echo "🧹 Clearing existing container networks and caching volumes..."
docker compose down -v --remove-orphans

echo "🚀 Spinning up secure target database instance..."
docker compose up -d spot_pick_db

CONTAINER_NAME=$(docker compose ps -q spot_pick_db | xargs docker inspect --format='{{.Name}}' | sed 's/\///')

echo "⏳ Polling initialization sequence health for container: [$CONTAINER_NAME]..."
until [ "$(docker inspect --format='{{.State.Health.Status}}' "$CONTAINER_NAME" 2>/dev/null)" == "healthy" ]; do
    printf "."
    sleep 1
done
echo -e "\n✅ Database ready. Proceeding to connect suite"

if [ ! -d "venv" ]; then
    echo "📦 Packaging isolated virtual system..."
    python3 -m venv venv
fi

source venv/bin/activate
pip install --upgrade pip
pip install -r spot_pick_minimal/requirements.txt

export DATABASE_URL="postgresql+psycopg://postgres:secret_password@localhost:5433/spot_pick_minimal_dev"

echo "🧪 Running full suite metrics..."
pytest spot_pick_minimal/tests/modules/sw001_identity/test_identity.py -v
