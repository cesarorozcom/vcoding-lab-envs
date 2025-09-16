from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    """
    Home page view - Lab selection interface
    """
    context = {
        'title': 'Development Labs',
        'welcome_message': 'Welcome to the Development Labs Platform',
        'description': 'Explore and experiment with different technologies through interactive labs.',
        'labs': [
            {
                'title': 'SQL Lab',
                'description': 'Interactive SQL query interface with syntax highlighting, database schema browser, and query execution capabilities. Perfect for learning SQL and exploring database relationships.',
                'icon': 'fas fa-database',
                'url': 'sql_lab:home',
                'status': 'active',
                'features': [
                    'Interactive SQL editor with syntax highlighting',
                    'Database schema browser',
                    'Query execution and results display',
                    'Sample data with customers, products, and orders'
                ],
                'getting_started': [
                    'Click on "SQL Lab" to access the interface',
                    'Browse the database schema on the left panel',
                    'Write SQL queries in the editor',
                    'Click "Execute Query" to see results',
                    'Try sample queries like: SELECT * FROM sql_lab_customer LIMIT 10'
                ]
            },
            {
                'title': 'Docker Lab',
                'description': 'Learn Docker containerization, image management, and container orchestration through hands-on exercises and interactive tutorials.',
                'icon': 'fab fa-docker',
                'url': '#',
                'status': 'coming_soon',
                'features': [
                    'Container creation and management',
                    'Dockerfile creation and optimization',
                    'Docker Compose orchestration',
                    'Image registry operations'
                ],
                'getting_started': [
                    'Access the Docker Lab interface',
                    'Follow guided tutorials',
                    'Practice with real containers',
                    'Build and deploy applications'
                ]
            },
            {
                'title': 'API Lab',
                'description': 'Design, test, and document REST APIs with interactive tools for API development and testing workflows.',
                'icon': 'fas fa-code',
                'url': '#',
                'status': 'coming_soon',
                'features': [
                    'API endpoint testing',
                    'Request/response inspection',
                    'Authentication testing',
                    'API documentation generation'
                ],
                'getting_started': [
                    'Open the API testing interface',
                    'Import or create API collections',
                    'Test endpoints with different methods',
                    'Analyze responses and debug issues'
                ]
            }
        ]
    }
    return render(request, 'home.html', context)

def about(request):
    """
    About page view
    """
    context = {
        'title': 'About',
        'project_info': {
            'name': 'Django Project',
            'version': '1.0.0',
            'description': 'A basic Django project structure with modern features',
            'technologies': [
                'Django 5.2.6',
                'Bootstrap 5',
                'SQLite',
                'HTML5',
                'CSS3',
                'JavaScript'
            ]
        }
    }
    return render(request, 'about.html', context)

def health_check(request):
    """
    Simple health check endpoint
    """
    return HttpResponse("OK", content_type="text/plain")
