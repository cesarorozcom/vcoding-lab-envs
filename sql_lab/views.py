import re
import time
import json
from django.shortcuts import render
from django.http import JsonResponse, HttpResponseForbidden
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_http_methods
from django.db import connection, DatabaseError
from django.contrib import messages
from django.core.paginator import Paginator
from django.utils.decorators import method_decorator
from django.views import View
from .models import QueryHistory, SavedQuery, Customer, Product, Order, OrderItem


def validate_sql_query(sql):
    """
    Validate SQL query to ensure it's safe for execution.
    Only allows SELECT statements and prevents modification queries.
    """
    # Remove comments and normalize whitespace
    sql_clean = re.sub(r'--.*$', '', sql, flags=re.MULTILINE)
    sql_clean = re.sub(r'/\*.*?\*/', '', sql_clean, flags=re.DOTALL)
    sql_clean = sql_clean.strip()
    
    # Check for disallowed keywords
    disallowed_patterns = [
        r'\b(INSERT|UPDATE|DELETE|DROP|ALTER|CREATE|TRUNCATE|REPLACE)\b',
        r'\b(EXEC|EXECUTE|CALL)\b',
        r'\b(GRANT|REVOKE)\b',
        r'\b(BACKUP|RESTORE)\b',
    ]
    
    for pattern in disallowed_patterns:
        if re.search(pattern, sql_clean, re.IGNORECASE):
            return False, f"Query contains disallowed operation: {pattern}"
    
    # Must start with SELECT
    if not re.match(r'^\s*SELECT\b', sql_clean, re.IGNORECASE):
        return False, "Only SELECT queries are allowed"
    
    return True, "Query is valid"


def get_database_schema():
    """Get database schema information for the table browser"""
    schema_info = {}
    
    with connection.cursor() as cursor:
        # Get all tables
        cursor.execute("""
            SELECT name FROM sqlite_master 
            WHERE type='table' AND name NOT LIKE 'sqlite_%' 
            AND name NOT LIKE 'django_%'
            AND name NOT LIKE 'auth_%'
            ORDER BY name
        """)
        tables = [row[0] for row in cursor.fetchall()]
        
        for table in tables:
            # Get column information for each table
            cursor.execute(f"PRAGMA table_info({table})")
            columns = []
            for row in cursor.fetchall():
                columns.append({
                    'name': row[1],
                    'type': row[2],
                    'not_null': bool(row[3]),
                    'primary_key': bool(row[5])
                })
            
            # Get row count
            cursor.execute(f"SELECT COUNT(*) FROM {table}")
            row_count = cursor.fetchone()[0]
            
            schema_info[table] = {
                'columns': columns,
                'row_count': row_count
            }
    
    return schema_info


def sql_lab_home(request):
    """Main SQL Lab interface"""
    schema_info = get_database_schema()
    
    # Get recent query history
    recent_queries = QueryHistory.objects.filter(
        session_key=request.session.session_key
    )[:10] if request.session.session_key else []
    
    # Get saved queries
    saved_queries = SavedQuery.objects.filter(
        session_key=request.session.session_key
    ) if request.session.session_key else []
    
    context = {
        'schema_info': schema_info,
        'recent_queries': recent_queries,
        'saved_queries': saved_queries,
        'sample_queries': [
            {
                'name': 'All Customers',
                'sql': 'SELECT * FROM customers LIMIT 10;'
            },
            {
                'name': 'Products by Category',
                'sql': 'SELECT category, COUNT(*) as product_count FROM products GROUP BY category;'
            },
            {
                'name': 'Customer Orders',
                'sql': '''SELECT c.name, c.email, COUNT(o.id) as order_count, 
                         SUM(o.total_amount) as total_spent
                         FROM customers c 
                         LEFT JOIN orders o ON c.id = o.customer_id 
                         GROUP BY c.id, c.name, c.email 
                         ORDER BY total_spent DESC;'''
            },
            {
                'name': 'Top Products',
                'sql': '''SELECT p.name, p.price, SUM(oi.quantity) as total_sold
                         FROM products p
                         JOIN order_items oi ON p.id = oi.product_id
                         GROUP BY p.id, p.name, p.price
                         ORDER BY total_sold DESC
                         LIMIT 10;'''
            }
        ]
    }
    
    return render(request, 'sql_lab/index.html', context)


@csrf_exempt
@require_http_methods(["POST"])
def execute_query(request):
    """Execute SQL query and return results"""
    try:
        sql = request.POST.get('sql', '').strip()
        
        if not sql:
            return JsonResponse({
                'success': False,
                'error': 'No SQL query provided'
            })
        
        # Validate the query
        is_valid, validation_message = validate_sql_query(sql)
        if not is_valid:
            return JsonResponse({
                'success': False,
                'error': validation_message
            })
        
        # Execute the query
        start_time = time.time()
        
        with connection.cursor() as cursor:
            cursor.execute(sql)
            
            # Get column names
            columns = [col[0] for col in cursor.description] if cursor.description else []
            
            # Fetch results (limit to prevent memory issues)
            results = cursor.fetchmany(1000)  # Limit to 1000 rows
            
            execution_time = time.time() - start_time
            
            # Save to query history
            if not request.session.session_key:
                request.session.create()
            
            QueryHistory.objects.create(
                user=request.user if request.user.is_authenticated else None,
                sql_query=sql,
                execution_time=execution_time,
                result_count=len(results),
                success=True,
                session_key=request.session.session_key
            )
            
            return JsonResponse({
                'success': True,
                'columns': columns,
                'results': results,
                'execution_time': round(execution_time, 4),
                'row_count': len(results),
                'message': f'Query executed successfully. {len(results)} rows returned in {round(execution_time, 4)} seconds.'
            })
            
    except DatabaseError as e:
        # Save failed query to history
        if not request.session.session_key:
            request.session.create()
            
        QueryHistory.objects.create(
            user=request.user if request.user.is_authenticated else None,
            sql_query=sql,
            execution_time=0,
            result_count=0,
            success=False,
            error_message=str(e),
            session_key=request.session.session_key
        )
        
        return JsonResponse({
            'success': False,
            'error': str(e)
        })
    
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': f'Unexpected error: {str(e)}'
        })


@csrf_exempt
@require_http_methods(["POST"])
def save_query(request):
    """Save a SQL query for later use"""
    try:
        data = json.loads(request.body)
        name = data.get('name', '').strip()
        sql = data.get('sql', '').strip()
        description = data.get('description', '').strip()
        
        if not name or not sql:
            return JsonResponse({
                'success': False,
                'error': 'Name and SQL query are required'
            })
        
        if not request.session.session_key:
            request.session.create()
        
        saved_query = SavedQuery.objects.create(
            user=request.user if request.user.is_authenticated else None,
            name=name,
            description=description,
            sql_query=sql,
            session_key=request.session.session_key
        )
        
        return JsonResponse({
            'success': True,
            'message': f'Query "{name}" saved successfully',
            'query_id': saved_query.id
        })
        
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': f'Error saving query: {str(e)}'
        })


def query_history(request):
    """Display query execution history"""
    history_list = QueryHistory.objects.filter(
        session_key=request.session.session_key
    ) if request.session.session_key else QueryHistory.objects.none()
    
    paginator = Paginator(history_list, 20)  # Show 20 queries per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'total_queries': history_list.count()
    }
    
    return render(request, 'sql_lab/history.html', context)


def saved_queries(request):
    """Display saved queries"""
    queries_list = SavedQuery.objects.filter(
        session_key=request.session.session_key
    ) if request.session.session_key else SavedQuery.objects.none()
    
    context = {
        'saved_queries': queries_list
    }
    
    return render(request, 'sql_lab/saved_queries.html', context)


@csrf_exempt
@require_http_methods(["POST"])
def load_saved_query(request):
    """Load a saved query"""
    try:
        query_id = request.POST.get('query_id')
        
        saved_query = SavedQuery.objects.get(
            id=query_id,
            session_key=request.session.session_key
        )
        
        return JsonResponse({
            'success': True,
            'name': saved_query.name,
            'description': saved_query.description,
            'sql': saved_query.sql_query
        })
        
    except SavedQuery.DoesNotExist:
        return JsonResponse({
            'success': False,
            'error': 'Saved query not found'
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'error': f'Error loading query: {str(e)}'
        })
