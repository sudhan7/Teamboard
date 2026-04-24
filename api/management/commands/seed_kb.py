from django.core.management.base import BaseCommand
from api.models import KBEntry


KB_ENTRIES = [
    {
        'question': 'What is select_related in Django ORM?',
        'answer': 'select_related performs a SQL JOIN and fetches related objects in a single query. It is used for ForeignKey and OneToOne relationships to reduce the number of database queries.',
        'category': 'database',
    },
    {
        'question': 'How does transaction.atomic() work in Django?',
        'answer': 'transaction.atomic() creates a database transaction block. All database operations inside it are executed atomically — if an error occurs, all changes are rolled back. You can use it as a decorator or as a context manager.',
        'category': 'database',
    },
    {
        'question': 'What is a JWT token and how is it used for authentication?',
        'answer': 'JWT (JSON Web Token) is a compact, URL-safe token used for stateless authentication. It contains a header, payload, and signature. The server issues the token on login, and the client sends it in the Authorization header for subsequent requests.',
        'category': 'api',
    },
    {
        'question': 'When should I use Q objects in Django?',
        'answer': 'Q objects allow you to perform complex queries with OR, AND, and NOT conditions. Use them when you need to filter on multiple fields with OR logic, e.g. Q(question__icontains=term) | Q(answer__icontains=term).',
        'category': 'database',
    },
    {
        'question': 'What are Django signals and how do post_save signals work?',
        'answer': 'Django signals allow decoupled components to be notified when certain actions occur. The post_save signal fires after a model instance is saved. Use the created parameter to distinguish between new records and updates.',
        'category': 'framework',
    },
    {
        'question': 'How do you configure JWT authentication in Django REST Framework?',
        'answer': 'Install djangorestframework-simplejwt and add JWTAuthentication to DEFAULT_AUTHENTICATION_CLASSES in REST_FRAMEWORK settings. Use RefreshToken.for_user(user) to generate tokens programmatically.',
        'category': 'api',
    },
    {
        'question': 'What is the difference between AWS EC2 and AWS Lambda?',
        'answer': 'EC2 provides virtual machines you manage yourself — you control the OS, runtime, and scaling. Lambda is serverless — you provide a function, AWS manages the infrastructure, and you pay per invocation. Lambda suits short-lived event-driven tasks; EC2 suits long-running workloads.',
        'category': 'cloud',
    },
    {
        'question': 'How do you use prefetch_related in Django?',
        'answer': 'prefetch_related is used for ManyToMany and reverse ForeignKey relationships. It performs separate queries and joins them in Python, unlike select_related which uses SQL JOINs. Use it to avoid N+1 queries on related sets.',
        'category': 'database',
    },
    {
        'question': 'What is REST API and what are its core principles?',
        'answer': 'REST (Representational State Transfer) is an architectural style for APIs. Core principles include statelessness, client-server separation, uniform interface (standard HTTP methods), resource-based URLs, and use of HTTP status codes to communicate outcomes.',
        'category': 'api',
    },
    {
        'question': 'How does Docker containerization work?',
        'answer': 'Docker packages an application and its dependencies into a container image. Containers run in isolated environments sharing the host OS kernel. Images are built from Dockerfiles and can be orchestrated with Docker Compose or Kubernetes for multi-service setups.',
        'category': 'cloud',
    },
    {
        'question': 'What is database indexing and when should you use it?',
        'answer': 'A database index is a data structure that speeds up query lookups on specific columns. Add indexes on columns used frequently in WHERE clauses, JOIN conditions, or ORDER BY. Indexes speed up reads but slow down writes and use additional storage.',
        'category': 'database',
    },
    {
        'question': 'How does Django middleware work?',
        'answer': 'Django middleware is a hook into request/response processing. Each middleware class can process requests before they reach the view and responses before they return to the client. Middleware is configured in the MIDDLEWARE list in settings.py and executes in order.',
        'category': 'framework',
    },
]


class Command(BaseCommand):
    help = 'Seed the knowledge base with initial Q&A entries'

    def handle(self, *args, **options):
        if KBEntry.objects.exists():
            self.stdout.write(self.style.WARNING('Knowledge base already has entries. Skipping seed.'))
            return

        for entry in KB_ENTRIES:
            KBEntry.objects.create(**entry)

        self.stdout.write(self.style.SUCCESS(f'Successfully seeded {len(KB_ENTRIES)} KB entries.'))
