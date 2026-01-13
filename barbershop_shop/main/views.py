from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from django.urls import reverse
from decimal import Decimal
from .models import Service, Product, Booking, Order, OrderItem


def home(request):
    return render(request, 'main/home.html')


def services(request):
    services_list = Service.objects.all()
    return render(request, 'main/services.html', {'services': services_list})


def shop(request):
    products = Product.objects.all()
    return render(request, 'main/shop.html', {'products': products})


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'main/product_detail.html', {'product': product})


def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart = request.session.get('cart', {})
    
    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {
            'name': product.name,
            'price': str(product.price),
            'quantity': 1
        }
    
    request.session['cart'] = cart
    messages.success(request, f'{product.name} added to cart!')
    return redirect('shop')


def cart(request):
    cart = request.session.get('cart', {})
    cart_items = []
    total = Decimal('0.00')
    
    for product_id, item in cart.items():
        product = get_object_or_404(Product, id=product_id)
        subtotal = Decimal(item['price']) * item['quantity']
        total += subtotal
        cart_items.append({
            'product': product,
            'quantity': item['quantity'],
            'price': Decimal(item['price']),
            'subtotal': subtotal
        })
    
    return render(request, 'main/cart.html', {'cart_items': cart_items, 'total': total})


def update_cart(request, product_id):
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        cart = request.session.get('cart', {})
        
        if str(product_id) in cart:
            if quantity > 0:
                cart[str(product_id)]['quantity'] = quantity
            else:
                del cart[str(product_id)]
        
        request.session['cart'] = cart
    
    return redirect('cart')


def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    
    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
        messages.success(request, 'Item removed from cart!')
    
    return redirect('cart')


def checkout(request):
    cart = request.session.get('cart', {})
    
    if not cart:
        messages.error(request, 'Your cart is empty!')
        return redirect('cart')
    
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        email = request.POST.get('email')
        
        if not all([name, phone, address, email]):
            messages.error(request, 'Please fill in all fields!')
            return render(request, 'main/checkout.html', {'cart': cart})
        
        # Calculate total
        total = Decimal('0.00')
        for product_id, item in cart.items():
            total += Decimal(item['price']) * item['quantity']
        
        # Create order
        order = Order.objects.create(
            name=name,
            phone=phone,
            address=address,
            email=email,
            total_amount=total
        )
        
        # Create order items
        for product_id, item in cart.items():
            product = get_object_or_404(Product, id=product_id)
            OrderItem.objects.create(
                order=order,
                product=product,
                quantity=item['quantity'],
                price=Decimal(item['price'])
            )
            
            # Update stock
            product.stock -= item['quantity']
            product.save()
        
        # Clear cart
        del request.session['cart']
        
        messages.success(request, f'Order #{order.id} placed successfully!')
        return redirect('home')
    
    return render(request, 'main/checkout.html', {'cart': cart})


def book(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        email = request.POST.get('email')
        service_id = request.POST.get('service')
        date = request.POST.get('date')
        time = request.POST.get('time')
        
        if not all([name, phone, email, service_id, date, time]):
            messages.error(request, 'Please fill in all fields!')
            return render(request, 'main/book.html', {'services': Service.objects.all()})
        
        service = get_object_or_404(Service, id=service_id)
        
        # Check for existing booking at same date/time
        existing_booking = Booking.objects.filter(
            date=date,
            time=time,
            status__in=['pending', 'confirmed']
        ).exists()
        
        if existing_booking:
            messages.error(request, 'This time slot is already booked!')
            return render(request, 'main/book.html', {'services': Service.objects.all()})
        
        booking = Booking.objects.create(
            name=name,
            phone=phone,
            email=email,
            service=service,
            date=date,
            time=time
        )
        
        messages.success(request, f'Booking #{booking.id} confirmed! We will contact you soon.')
        return redirect('home')
    
    services = Service.objects.all()
    return render(request, 'main/book.html', {'services': services})


def about(request):
    return render(request, 'main/about.html')


def contact(request):
    return render(request, 'main/contact.html')
