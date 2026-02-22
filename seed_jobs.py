from config.firebase import db
from datetime import datetime
import uuid

jobs = [
    {
        'title': 'Product Manager (Returnship)',
        'company': 'TechCorp',
        'mode': 'remote',
        'type': 'returnship',
        'tags': ['#diversity', 'flexible'],
        'description': 'Lead product strategy for women-focused initiatives',
        'createdAt': datetime.now().isoformat()
    },
    {
        'title': 'UX Designer',
        'company': 'HealthTech Solutions',
        'mode': 'hybrid',
        'type': 'returnship',
        'tags': ['returnship', 'flexible'],
        'description': 'Design user experiences for healthcare apps',
        'createdAt': datetime.now().isoformat()
    },
    {
        'title': 'Marketing Manager',
        'company': 'FinanceHub',
        'mode': 'remote',
        'type': 'full-time',
        'tags': ['#remote', 'flexible'],
        'description': 'Drive marketing campaigns for financial products',
        'createdAt': datetime.now().isoformat()
    },
    {
        'title': 'Software Engineer (Returnship)',
        'company': 'CloudTech',
        'mode': 'remote',
        'type': 'returnship',
        'tags': ['#diversity', '#tech'],
        'description': 'Build scalable cloud solutions',
        'createdAt': datetime.now().isoformat()
    },
    {
        'title': 'Data Analyst',
        'company': 'RetailCo',
        'mode': 'hybrid',
        'type': 'full-time',
        'tags': ['flexible'],
        'description': 'Analyze customer data and trends',
        'createdAt': datetime.now().isoformat()
    }
]

print('Adding jobs to Firebase...')
for job in jobs:
    job_id = str(uuid.uuid4())
    db.child('jobs').child(job_id).set(job)
    print(f'Added: {job["title"]}')

print('Done! Jobs added successfully.')
