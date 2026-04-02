import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'myproject.settings')
django.setup()

from django.contrib.auth.models import User
from reports.models import IssueReport

def create_test_users():
    thabo, created1 = User.objects.get_or_create(
        username='thabo_mokoena',
        defaults={'email': 'thabo@example.com', 'first_name': 'Thabo', 'last_name': 'Mokoena'}
    )
    if created1:
        thabo.set_password('Thabo123!')
        thabo.save()
        print("✅ Created: thabo_mokoena / Thabo123!")
    else:
        print("⚠️ User thabo_mokoena already exists")
    
    nomsa, created2 = User.objects.get_or_create(
        username='nomsa_dlamini',
        defaults={'email': 'nomsa@example.com', 'first_name': 'Nomsa', 'last_name': 'Dlamini'}
    )
    if created2:
        nomsa.set_password('Nomsa123!')
        nomsa.save()
        print("✅ Created: nomsa_dlamini / Nomsa123!")
    else:
        print("⚠️ User nomsa_dlamini already exists")
    
    return thabo, nomsa

def create_test_reports(user, user_name):
    reports = [
        {'category': 'pothole', 'desc': 'Large pothole on Main Street', 'lat': -28.7385, 'lng': 24.7645, 'status': 'in_progress'},
        {'category': 'pavement_crack', 'desc': 'Broken pavement on sidewalk', 'lat': -28.7400, 'lng': 24.7650, 'status': 'pending'},
        {'category': 'road_sign', 'desc': 'Stop sign missing at intersection', 'lat': -28.7350, 'lng': 24.7620, 'status': 'resolved'}
    ]
    
    count = 0
    for r in reports:
        report, created = IssueReport.objects.get_or_create(
            submitted_by=user,
            description=r['desc'],
            defaults={
                'category': r['category'],
                'location_lat': r['lat'],
                'location_lng': r['lng'],
                'status': r['status']
            }
        )
        if created:
            count += 1
            print(f"  📝 {user_name}: {report.reference_number} - {r['category']}")
    return count

def run():
    print("\n" + "="*50)
    print("ROADFIX TEST DATA CREATOR")
    print("="*50)
    
    print("\n📋 Creating test users...")
    thabo, nomsa = create_test_users()
    
    print("\n📋 Creating test reports...")
    t_count = create_test_reports(thabo, "Thabo")
    n_count = create_test_reports(nomsa, "Nomsa")
    
    print("\n" + "="*50)
    print("TEST SCENARIO")
    print("="*50)
    print("""
USER 1: thabo_mokoena / Thabo123! (Delivery Driver)
USER 2: nomsa_dlamini / Nomsa123! (Stay-at-home parent)

TASKS:
1. Login to RoadFix
2. Report a pothole with GPS
3. Check existing reports
4. View dashboard
5. Track report status

MEASURE:
- Time to submit report (target: <60 sec)
- Any errors?
- User rating (1-5)
    """)
    print(f"\n✅ Created {t_count + n_count} test reports")
    print("\nRun: python manage.py runserver")
    print("Then login with test users above\n")

if __name__ == '__main__':
    run()