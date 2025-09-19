#!/bin/bash
set -e
/usr/local/bin/wait-for-it.sh "$DB_HOST:$DB_PORT" --timeout=60 --strict
python manage.py migrate --noinput

python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); \
import os; \
username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin'); \
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com'); \
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'adminpass'); \
User.objects.filter(username=username).exists() or User.objects.create_superuser(username=username, email=email, password=password)"

python manage.py runserver 0.0.0.0:8000