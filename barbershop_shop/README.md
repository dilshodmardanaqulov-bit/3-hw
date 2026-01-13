# Classic Barbershop Django Website

A fully functional Django website for a barbershop with integrated online shop, booking system, and admin panel.

## Features

### 1. Services Management
- Display barber services (Haircut, Beard Trim, Shave, etc.)
- Each service includes name, price
- Admin can add/edit/delete services via Django admin

### 2. Online Booking System
- Users can book appointments online
- Booking form with name, phone, email, service selection, date, and time
- Automatic time slot conflict detection
- Admin can view and update booking status (Pending, Confirmed, Completed)

### 3. Online Shop
- Product catalog with images, descriptions, prices, and stock management
- Shopping cart using Django sessions
- Checkout system with order management
- Admin can manage products and view orders

### 4. Admin Panel
- Full Django admin integration
- Manage services, products, bookings, and orders
- Update booking status and product stock
- View all orders and order items

### 5. Responsive Frontend
- Modern, clean design with CSS styling
- Mobile-responsive layout
- User-friendly navigation
- Success messages for bookings and orders

## Installation and Setup

### Prerequisites
- Python 3.8+
- Django 5.2.4 (included)
- pip package manager

### Step 1: Navigate to Project Directory
```bash
cd "c:/Users/Asus/Desktop/AI/hw AI/3-hw/barbershop_shop"
```

### Step 2: Create Virtual Environment (Recommended)
```bash
python -m venv venv
venv\Scripts\activate
```

### Step 3: Install Dependencies
```bash
pip install django pillow
```

### Step 4: Run Migrations
```bash
python manage.py makemigrations
python manage.py migrate
```

### Step 5: Create Superuser (Admin Account)
```bash
python manage.py createsuperuser
```
Follow the prompts to create your admin username and password.

### Step 6: Collect Static Files
```bash
python manage.py collectstatic
```

### Step 7: Run Development Server
```bash
python manage.py runserver
```

The website will be available at: http://127.0.0.1:8000/

## Admin Panel Access

Access the admin panel at: http://127.0.0.1:8000/admin/

Use the superuser credentials you created in Step 5.

## Admin Usage Guide

### Managing Services
1. Go to Admin panel → Services
2. Click "Add service" to create new services
3. Fill in name, price
4. Services will automatically appear on the website

### Managing Products
1. Go to Admin panel → Products
2. Click "Add product" to create new products
3. Upload product images (optional)
4. Set stock quantity - products with 0 stock will show as "Out of Stock"
5. Products will appear in the shop

### Managing Bookings
1. Go to Admin panel → Bookings
2. View all customer bookings
3. Update booking status (Pending → Confirmed → Completed)
4. Filter by date, service, or status

### Managing Orders
1. Go to Admin panel → Orders
2. View all customer orders
3. Click on an order to see order items
4. Update order status as needed

## User Guide

### Booking an Appointment
1. Navigate to "Book" page
2. Fill in personal details (name, phone, email)
3. Select a service from dropdown
4. Choose date and time
5. Submit form - you'll see a success message

### Shopping for Products
1. Navigate to "Shop" page
2. Browse available products
3. Click "View Details" for more information
4. Click "Add to Cart" to add products
5. View cart by clicking cart icon in navigation

### Checkout Process
1. Go to cart page
2. Review items and quantities
3. Click "Proceed to Checkout"
4. Fill in shipping information
5. Submit order - you'll see an order confirmation

## URL Structure

- `/` - Home page
- `/services/` - Services listing
- `/shop/` - Product shop
- `/product/<id>/` - Product detail page
- `/cart/` - Shopping cart
- `/checkout/` - Checkout page
- `/book/` - Booking form
- `/about/` - About page
- `/contact/` - Contact page
- `/admin/` - Admin panel

## File Structure

```
barbershop_shop/
├── barbershop_shop/
│   ├── __init__.py
│   ├── settings.py          # Django settings
│   ├── urls.py             # Main URL configuration
│   └── wsgi.py
├── main/
│   ├── __init__.py
│   ├── admin.py            # Admin configuration
│   ├── models.py           # Database models
│   ├── views.py            # View functions
│   ├── urls.py             # App URL configuration
│   └── templates/main/     # HTML templates
│       ├── base.html
│       ├── home.html
│       ├── services.html
│       ├── shop.html
│       ├── product_detail.html
│       ├── cart.html
│       ├── checkout.html
│       ├── book.html
│       ├── about.html
│       └── contact.html
├── static/
│   └── css/
│       └── style.css       # CSS styling
├── media/                  # User uploaded files
├── manage.py
└── db.sqlite3             # SQLite database
```

## Database Models

### Service
- name: CharField
- price: DecimalField


### Product
- name: CharField
- description: TextField
- price: DecimalField
- image: ImageField
- stock: PositiveIntegerField

### Booking
- name, phone, email: Contact information
- service: ForeignKey to Service
- date, time: Appointment scheduling
- status: Choices (pending, confirmed, completed, cancelled)

### Order
- name, phone, address, email: Customer information
- total_amount: DecimalField
- status: CharField
- created_at: DateTimeField

### OrderItem
- order: ForeignKey to Order
- product: ForeignKey to Product
- quantity: PositiveIntegerField
- price: DecimalField (price at time of order)

## Customization

### Adding New Pages
1. Create template in `main/templates/main/`
2. Add view function in `main/views.py`
3. Add URL pattern in `main/urls.py`

### Styling
- Modify `static/css/style.css` for custom styling
- Add new CSS files in `static/css/`

### Images
- Product images go to `media/products/`
- Static images go to `static/images/`

## Deployment Notes

For production deployment:
1. Set `DEBUG = False` in settings.py
2. Configure `ALLOWED_HOSTS`
3. Set up proper database (PostgreSQL recommended)
4. Configure static files serving
5. Set up email backend for notifications
6. Configure security settings

## Troubleshooting

### Common Issues

1. **Static files not loading**: Run `python manage.py collectstatic`
2. **Images not displaying**: Ensure `MEDIA_ROOT` and `MEDIA_URL` are configured
3. **Database errors**: Run migrations again
4. **Admin panel not accessible**: Create superuser with `createsuperuser`

### Getting Help

- Check Django documentation: https://docs.djangoproject.com/
- Review error messages in development server
- Ensure all dependencies are installed

## License

This project is for educational purposes. Feel free to modify and use as needed.
