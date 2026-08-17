import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'buildsync_backend.settings')
django.setup()

from rest_framework.test import APIClient
from users.models import User

print("==================================================")
print("MODULE 9: REPORTS & ANALYTICS FULL VERIFICATION")
print("==================================================")

admin = User.objects.get(email='admin@buildsync.ai')
pm = User.objects.filter(role=User.Role.PROJECT_MANAGER).first()
engineer = User.objects.filter(role=User.Role.SITE_ENGINEER).first()

from django.urls import resolve
try:
    match = resolve('/api/reports/export/')
    print(f"Resolved /api/reports/export/ -> func={match.func}, url_name={match.url_name}")
except Exception as e:
    print(f"FAILED TO RESOLVE /api/reports/export/: {e}")

client = APIClient()

# 1. Admin Full Access Tests
print("\n--- 1. Testing Admin Access & All Endpoints ---")
client.force_authenticate(user=admin)

endpoints = [
    '/api/reports/dashboard-summary/',
    '/api/reports/projects/',
    '/api/reports/workers/',
    '/api/reports/attendance/',
    '/api/reports/tasks/',
    '/api/reports/budget/',
    '/api/reports/daily-progress/',
    '/api/reports/ai-prediction/',
]

for ep in endpoints:
    res = client.get(ep)
    print(f"GET {ep} -> Status: {res.status_code}")
    assert res.status_code == 200, f"Expected 200 for {ep}"

print("\n--- 2. Testing Export Endpoints (PDF, Excel, CSV) for Admin ---")
report_types = ['projects', 'workers', 'attendance', 'tasks', 'budget', 'dailylogs', 'ai-prediction']
formats = ['csv', 'excel', 'pdf']

for r_type in report_types:
    for fmt in formats:
        res = client.get('/api/reports/export/', {'export_format': fmt, 'report_type': r_type})
        print(f"GET /api/reports/export/?export_format={fmt}&report_type={r_type} -> Status: {res.status_code}")
        assert res.status_code == 200, f"Export failed for {r_type} as {fmt}: {res.content}"

print("\n--- 3. Testing Role Permissions & Export Restriction ---")
if engineer:
    client.force_authenticate(user=engineer)
    # Site Engineer can view reports
    res_projects = client.get('/api/reports/projects/')
    print(f"Site Engineer GET /api/reports/projects/ -> Status: {res_projects.status_code}")
    assert res_projects.status_code == 200

    res_fin = client.get('/api/reports/export/', {'export_format': 'csv', 'report_type': 'budget'})
    print(f"Site Engineer GET /api/reports/export/?export_format=csv&report_type=budget -> Status: {res_fin.status_code}")
    assert res_fin.status_code == 403, "Expected 403 Forbidden for Site Engineer financial export"

if pm:
    client.force_authenticate(user=pm)
    res_pm = client.get('/api/reports/projects/')
    print(f"Project Manager GET /api/reports/projects/ -> Status: {res_pm.status_code}")
    assert res_pm.status_code == 200

print("\n==================================================")
print("ALL MODULE 9 BACKEND TESTS PASSED SUCCESSFULLY!")
print("==================================================")
