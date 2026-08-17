import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'buildsync_backend.settings')
django.setup()
from rest_framework.test import APIClient
from users.models import User

admin = User.objects.get(email='admin@buildsync.ai')
client = APIClient()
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

print("=== TESTING MODULE 9 REPORTS & ANALYTICS REST APIS ===")
for ep in endpoints:
    res = client.get(ep)
    print(f"Endpoint: {ep} -> Status: {res.status_code}")

print("\n=== TESTING EXPORT ENDPOINTS WITH FOLLOW ===")
for fmt in ['csv', 'pdf', 'excel']:
    res = client.get(f'/api/reports/export/?format={fmt}&report_type=projects', follow=True)
    print(f"Export format={fmt} -> Status: {res.status_code}, Content-Type: {res.headers.get('Content-Type')}")

print("\n=== SAMPLE DASHBOARD SUMMARY PAYLOAD ===")
res_sum = client.get('/api/reports/dashboard-summary/')
print(res_sum.data)
