#!/usr/bin/env bash
set -euo pipefail

python -m pip install -r requirements.txt
python student_information_system/manage.py collectstatic --noinput
python student_information_system/manage.py migrate --noinput
python student_information_system/manage.py bootstrap_portal_admin
