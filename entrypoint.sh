echo "Waiting for API to be ready..."
./wait-for-it.sh mysql:3306 --timeout=30 --strict

echo "Applying database migrations..."
python manage.py migrate

echo "Starting Django server..."
python manage.py runserver 0.0.0.0:8000