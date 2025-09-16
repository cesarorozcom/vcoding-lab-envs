# Development Labs Platform

A Django-based interactive learning platform that provides hands-on experience with various development technologies through practical labs.

## 🚀 Features

- **Interactive SQL Lab** - Query interface with syntax highlighting and database exploration
- **Extensible Architecture** - Easy to add new labs (Docker Lab, API Lab, etc.)
- **Professional UI** - Modern Bootstrap 5 interface with responsive design
- **Sample Data** - Pre-populated database with realistic test data
- **Real-time Execution** - Live query execution with performance metrics

## 📋 Prerequisites

- Python 3.8+
- Django 5.2.6
- SQLite (included with Python)

## 🛠️ Installation

1. **Clone or download the project**
   ```bash
   cd django_project
   ```

2. **Install dependencies**
   ```bash
   pip install django
   ```

3. **Run database migrations**
   ```bash
   python manage.py migrate
   ```

4. **Populate sample data**
   ```bash
   python manage.py populate_sample_data --customers 100 --products 300 --orders 1000
   ```

5. **Start the development server**
   ```bash
   python manage.py runserver
   ```

6. **Access the platform**
   - Open your browser and navigate to: `http://127.0.0.1:8000/`

## 🎯 Available Labs

### SQL Lab ✅ Available
Interactive SQL query interface with:
- **Database Schema Browser** - Explore tables and relationships
- **Syntax Highlighting** - CodeMirror-powered SQL editor
- **Query Execution** - Real-time query processing with results
- **Sample Queries** - Pre-built examples to get started
- **Performance Metrics** - Execution time tracking

**Sample Data Included:**
- 100 Customers with realistic names and contact info
- 300 Products across various categories
- 1000 Orders with random customer assignments
- 2968 Order Items linking products to orders

### Docker Lab 🔄 Coming Soon
Container management and orchestration lab featuring:
- Container creation and management
- Dockerfile creation and optimization
- Docker Compose orchestration
- Image registry operations

### API Lab 🔄 Coming Soon
REST API development and testing lab with:
- API endpoint testing
- Request/response inspection
- Authentication testing
- API documentation generation

## 📁 Project Structure

```
django_project/
├── myproject/              # Main Django project
│   ├── settings.py         # Project settings
│   ├── urls.py            # URL routing
│   └── wsgi.py            # WSGI configuration
├── main/                   # Main application
│   ├── views.py           # Home page and lab selection
│   └── urls.py            # Main app URLs
├── sql_lab/               # SQL Lab application
│   ├── models.py          # Database models
│   ├── views.py           # SQL Lab functionality
│   ├── urls.py            # SQL Lab URLs
│   └── management/        # Management commands
│       └── commands/
│           └── populate_sample_data.py
├── templates/             # HTML templates
│   ├── base.html          # Base template
│   ├── home.html          # Landing page
│   └── sql_lab/
│       └── index.html     # SQL Lab interface
├── static/                # Static files
│   ├── css/
│   │   └── style.css      # Custom styles
│   └── js/
│       └── script.js      # JavaScript functionality
└── db.sqlite3            # SQLite database
```

## 🎨 Technologies Used

- **Backend**: Django 5.2.6, Python 3.x
- **Frontend**: Bootstrap 5, HTML5, CSS3, JavaScript
- **Database**: SQLite
- **Code Editor**: CodeMirror (SQL syntax highlighting)
- **Icons**: Font Awesome
- **Styling**: Custom CSS with gradient themes

## 🔧 Management Commands

### Populate Sample Data
Generate realistic test data for the SQL Lab:

```bash
# Default: 50 customers, 100 products, 200 orders
python manage.py populate_sample_data

# Custom amounts
python manage.py populate_sample_data --customers 100 --products 300 --orders 1000

# Help
python manage.py populate_sample_data --help
```

## 🚦 Getting Started

1. **Visit the Home Page** - Navigate to `http://127.0.0.1:8000/`
2. **Explore Available Labs** - View lab descriptions and features
3. **Launch SQL Lab** - Click "Launch SQL Lab" to start learning
4. **Browse Database Schema** - Explore tables in the left panel
5. **Try Sample Queries** - Use pre-built queries or write your own
6. **Execute Queries** - Click "Execute" to run SQL commands

### Sample SQL Queries to Try

```sql
-- View all customers
SELECT * FROM sql_lab_customer LIMIT 10;

-- Products by category
SELECT category, COUNT(*) as product_count 
FROM sql_lab_product 
GROUP BY category;

-- Customer orders with totals
SELECT c.name, COUNT(o.id) as order_count, SUM(o.total_amount) as total_spent
FROM sql_lab_customer c
JOIN sql_lab_order o ON c.id = o.customer_id
GROUP BY c.id, c.name
ORDER BY total_spent DESC
LIMIT 10;

-- Top selling products
SELECT p.name, SUM(oi.quantity) as total_sold
FROM sql_lab_product p
JOIN sql_lab_orderitem oi ON p.id = oi.product_id
GROUP BY p.id, p.name
ORDER BY total_sold DESC
LIMIT 10;
```

## 🔒 Security Features

- **SQL Injection Prevention** - Only SELECT queries allowed
- **Query Validation** - Server-side query sanitization
- **CSRF Protection** - Django CSRF tokens for AJAX requests
- **Safe Execution** - Controlled database access

## 🎯 Adding New Labs

To add a new lab to the platform:

1. **Create a new Django app**
   ```bash
   python manage.py startapp new_lab
   ```

2. **Add to INSTALLED_APPS** in `settings.py`

3. **Update main/views.py** - Add lab configuration to the `labs` list

4. **Create templates and views** for the new lab functionality

5. **Add URL routing** in the main `urls.py`

## 🐛 Troubleshooting

### Common Issues

**Server won't start:**
- Ensure you're in the `django_project` directory
- Check that Django is installed: `pip install django`
- Verify Python version: `python --version`

**Database errors:**
- Run migrations: `python manage.py migrate`
- Regenerate sample data: `python manage.py populate_sample_data`

**Static files not loading:**
- Check `STATIC_URL` and `STATICFILES_DIRS` in settings.py
- Ensure static files exist in the `static/` directory

## 📝 License

This project is open source and available under the MIT License.

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📞 Support

For questions or issues:
- Check the troubleshooting section above
- Review Django documentation: https://docs.djangoproject.com/
- Create an issue in the project repository

---

**Happy Learning! 🎓**

Start with the SQL Lab and explore the power of interactive database querying. More labs coming soon!
