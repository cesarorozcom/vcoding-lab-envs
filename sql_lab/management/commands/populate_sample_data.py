from django.core.management.base import BaseCommand
from django.db import transaction
from decimal import Decimal
import random
from sql_lab.models import Customer, Product, Order, OrderItem


class Command(BaseCommand):
    help = 'Populate the database with sample data for SQL Lab'

    def add_arguments(self, parser):
        parser.add_argument(
            '--customers',
            type=int,
            default=50,
            help='Number of customers to create (default: 50)'
        )
        parser.add_argument(
            '--products',
            type=int,
            default=30,
            help='Number of products to create (default: 30)'
        )
        parser.add_argument(
            '--orders',
            type=int,
            default=100,
            help='Number of orders to create (default: 100)'
        )

    def handle(self, *args, **options):
        customers_count = options['customers']
        products_count = options['products']
        orders_count = options['orders']

        self.stdout.write('Creating sample data for SQL Lab...')

        with transaction.atomic():
            # Clear existing data
            self.stdout.write('Clearing existing data...')
            OrderItem.objects.all().delete()
            Order.objects.all().delete()
            Customer.objects.all().delete()
            Product.objects.all().delete()

            # Create customers
            self.stdout.write(f'Creating {customers_count} customers...')
            customers = []
            customer_names = [
                'John Smith', 'Jane Doe', 'Michael Johnson', 'Emily Davis', 'David Wilson',
                'Sarah Brown', 'Robert Jones', 'Lisa Garcia', 'William Miller', 'Jennifer Martinez',
                'James Anderson', 'Mary Taylor', 'Christopher Thomas', 'Patricia Jackson', 'Daniel White',
                'Linda Harris', 'Matthew Martin', 'Barbara Thompson', 'Anthony Garcia', 'Susan Martinez',
                'Mark Rodriguez', 'Nancy Lewis', 'Steven Lee', 'Betty Walker', 'Paul Hall',
                'Helen Allen', 'Andrew Young', 'Sandra King', 'Joshua Wright', 'Donna Lopez',
                'Kenneth Hill', 'Carol Scott', 'Kevin Green', 'Ruth Adams', 'Brian Baker',
                'Sharon Gonzalez', 'George Nelson', 'Michelle Carter', 'Edward Mitchell', 'Laura Perez',
                'Ronald Roberts', 'Kimberly Turner', 'Timothy Phillips', 'Deborah Campbell', 'Jason Parker',
                'Dorothy Evans', 'Jeffrey Edwards', 'Lisa Collins', 'Ryan Stewart', 'Nancy Sanchez'
            ]
            
            cities = ['New York', 'Los Angeles', 'Chicago', 'Houston', 'Phoenix', 'Philadelphia', 
                     'San Antonio', 'San Diego', 'Dallas', 'San Jose', 'Austin', 'Jacksonville',
                     'Fort Worth', 'Columbus', 'Charlotte', 'San Francisco', 'Indianapolis', 'Seattle']
            
            countries = ['USA', 'Canada', 'Mexico', 'UK', 'Germany', 'France', 'Spain', 'Italy']

            for i in range(customers_count):
                name = customer_names[i % len(customer_names)]
                email = f"{name.lower().replace(' ', '.')}@email.com"
                customer = Customer.objects.create(
                    name=name,
                    email=email,
                    phone=f"+1-555-{random.randint(100, 999)}-{random.randint(1000, 9999)}",
                    address=f"{random.randint(100, 9999)} {random.choice(['Main St', 'Oak Ave', 'Pine Rd', 'Elm St', 'Park Ave'])}",
                    city=random.choice(cities),
                    country=random.choice(countries),
                    is_active=random.choice([True, True, True, False])  # 75% active
                )
                customers.append(customer)

            # Create products
            self.stdout.write(f'Creating {products_count} products...')
            products = []
            product_data = [
                ('Laptop Pro 15"', 'High-performance laptop with 16GB RAM', 'Electronics', 'TechBrand'),
                ('Wireless Mouse', 'Ergonomic wireless mouse with USB receiver', 'Electronics', 'TechBrand'),
                ('Coffee Maker', 'Programmable coffee maker with timer', 'Appliances', 'HomeBrand'),
                ('Running Shoes', 'Lightweight running shoes for athletes', 'Sports', 'SportsBrand'),
                ('Smartphone X', 'Latest smartphone with advanced camera', 'Electronics', 'TechBrand'),
                ('Desk Chair', 'Ergonomic office chair with lumbar support', 'Furniture', 'OfficeBrand'),
                ('Bluetooth Speaker', 'Portable speaker with excellent sound quality', 'Electronics', 'AudioBrand'),
                ('Yoga Mat', 'Non-slip yoga mat for exercise', 'Sports', 'FitnessBrand'),
                ('Backpack', 'Durable backpack for travel and work', 'Accessories', 'TravelBrand'),
                ('Water Bottle', 'Insulated water bottle keeps drinks cold', 'Accessories', 'OutdoorBrand'),
                ('Tablet 10"', 'Lightweight tablet for reading and browsing', 'Electronics', 'TechBrand'),
                ('Headphones', 'Noise-canceling over-ear headphones', 'Electronics', 'AudioBrand'),
                ('Desk Lamp', 'LED desk lamp with adjustable brightness', 'Furniture', 'OfficeBrand'),
                ('Fitness Tracker', 'Wearable device to track health metrics', 'Electronics', 'FitnessBrand'),
                ('Kitchen Knife Set', 'Professional knife set for cooking', 'Kitchen', 'ChefBrand'),
                ('Gaming Keyboard', 'Mechanical keyboard for gaming', 'Electronics', 'GameBrand'),
                ('Throw Pillow', 'Decorative pillow for home comfort', 'Home', 'DecorBrand'),
                ('Protein Powder', 'Whey protein supplement for fitness', 'Health', 'NutritionBrand'),
                ('Sunglasses', 'UV protection sunglasses', 'Accessories', 'FashionBrand'),
                ('Power Bank', 'Portable charger for mobile devices', 'Electronics', 'TechBrand'),
                ('Book Light', 'Clip-on LED light for reading', 'Accessories', 'ReadBrand'),
                ('Travel Mug', 'Insulated mug for hot beverages', 'Kitchen', 'TravelBrand'),
                ('Phone Case', 'Protective case for smartphones', 'Accessories', 'TechBrand'),
                ('Resistance Bands', 'Exercise bands for strength training', 'Sports', 'FitnessBrand'),
                ('Notebook', 'Lined notebook for writing and notes', 'Office', 'PaperBrand'),
                ('USB Cable', 'High-speed USB charging cable', 'Electronics', 'TechBrand'),
                ('Candle', 'Scented candle for relaxation', 'Home', 'DecorBrand'),
                ('Pen Set', 'Professional pen set for writing', 'Office', 'WriteBrand'),
                ('Face Mask', 'Moisturizing face mask for skincare', 'Beauty', 'BeautyBrand'),
                ('Car Charger', 'Fast charging adapter for vehicles', 'Electronics', 'AutoBrand')
            ]

            categories = ['Electronics', 'Appliances', 'Sports', 'Furniture', 'Accessories', 
                         'Kitchen', 'Home', 'Health', 'Office', 'Beauty']

            for i in range(products_count):
                if i < len(product_data):
                    name, desc, category, brand = product_data[i]
                else:
                    name = f"Product {i+1}"
                    desc = f"Description for product {i+1}"
                    category = random.choice(categories)
                    brand = f"Brand{i+1}"

                product = Product.objects.create(
                    name=name,
                    description=desc,
                    price=Decimal(str(round(random.uniform(9.99, 999.99), 2))),
                    stock=random.randint(0, 100),
                    category=category,
                    brand=brand,
                    is_available=random.choice([True, True, True, False])  # 75% available
                )
                products.append(product)

            # Create orders
            self.stdout.write(f'Creating {orders_count} orders...')
            statuses = ['pending', 'processing', 'shipped', 'delivered', 'cancelled']
            status_weights = [0.1, 0.2, 0.3, 0.35, 0.05]  # Most orders are delivered

            for i in range(orders_count):
                customer = random.choice(customers)
                status = random.choices(statuses, weights=status_weights)[0]
                
                order = Order.objects.create(
                    customer=customer,
                    status=status,
                    total_amount=Decimal('0.00'),  # Will be calculated after adding items
                    shipping_address=f"{customer.address}, {customer.city}, {customer.country}",
                    notes=f"Order notes for order {i+1}" if random.random() < 0.3 else ""
                )

                # Add 1-5 items to each order
                num_items = random.randint(1, 5)
                total_amount = Decimal('0.00')
                
                selected_products = random.sample(products, min(num_items, len(products)))
                
                for product in selected_products:
                    quantity = random.randint(1, 3)
                    unit_price = product.price
                    
                    OrderItem.objects.create(
                        order=order,
                        product=product,
                        quantity=quantity,
                        unit_price=unit_price,
                        total_price=quantity * unit_price
                    )
                    
                    total_amount += quantity * unit_price

                # Update order total
                order.total_amount = total_amount
                order.save()

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully created:\n'
                f'  - {customers_count} customers\n'
                f'  - {products_count} products\n'
                f'  - {orders_count} orders\n'
                f'  - {OrderItem.objects.count()} order items'
            )
        )
