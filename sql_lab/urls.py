from django.urls import path
from . import views

app_name = 'sql_lab'

urlpatterns = [
    path('', views.sql_lab_home, name='home'),
    path('execute/', views.execute_query, name='execute_query'),
    path('save/', views.save_query, name='save_query'),
    path('load/', views.load_saved_query, name='load_saved_query'),
    path('history/', views.query_history, name='query_history'),
    path('saved/', views.saved_queries, name='saved_queries'),
]
