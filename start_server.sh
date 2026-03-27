#!/bin/bash
set -e

cd /home/emobilis/Desktop/hosp/hospital-project/groupproject

echo "================================================"
echo "Afya Hospital Management System - Starting..."
echo "================================================"
echo ""

echo "Step 1: Running database migrations..."
/home/emobilis/Desktop/hosp/hospital-project/env/bin/python3.12 manage.py migrate

echo ""
echo "Step 2: Starting Django development server..."
echo "Server will be available at: http://localhost:8000"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

/home/emobilis/Desktop/hosp/hospital-project/env/bin/python3.12 manage.py runserver 0.0.0.0:8000
