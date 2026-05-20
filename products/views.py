from django.shortcuts import render, get_object_or_404
from .models import Product
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import redirect
from .models import Cart, CartItem, Coupon
from django.contrib.admin.views.decorators import staff_member_required
from django.forms import ModelForm


def product_list(request):
    products = Product.objects.all()
    return render(request, 'product_list.html', {'products': products})


def product_detail(request, slug):
    product = get_object_or_404(Product, product_slug=slug)
    return render(request, 'product_detail.html', {'product': product})

def register_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = User.objects.create_user(username=username, password=password)
        return redirect('login')

    return render(request, 'register.html')


def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            return redirect('product_list')

    return render(request, 'login.html')


def logout_page(request):
    logout(request)
    return redirect('login')


def add_to_cart(request, uid):
    product = Product.objects.get(uid=uid)
    
    cart, _ = Cart.objects.get_or_create(user=request.user, is_paid=False)

    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


def cart_view(request):
    cart = Cart.objects.filter(user=request.user, is_paid=False).first()
    total = 0
    cart_items = []
    if cart:
        for item in cart.items.all():
            item_total = item.product.product_price * item.quantity
            total += item_total
            cart_items.append({
                'item': item,
                'total': item_total,
            })
    return render(request, 'cart.html', {'cart': cart, 'total': total, 'cart_items': cart_items})


def place_order(request):
    cart = Cart.objects.get(user=request.user, is_paid=False)

    total = 0
    for item in cart.items.all():
        total += item.product.product_price * item.quantity

    Order.objects.create(user=request.user, cart=cart, total_amount=total)

    cart.is_paid = True
    cart.save()

    return redirect('product_list')

def apply_coupon(request):
    if request.method == 'POST':
        coupon_code = request.POST.get('coupon')
        cart = Cart.objects.get(user=request.user, is_paid=False)
        
        try:
            coupon = Coupon.objects.get(code=coupon_code, is_active=True)
            # Apply discount logic here
            # For now, just redirect back to cart
            return redirect('cart')
        except Coupon.DoesNotExist:
            return redirect('cart')

def product_list(request):
    search = request.GET.get('search')
    category = request.GET.get('category')

    products = Product.objects.all()

    if search:
        products = products.filter(product_name__icontains=search)
    
    if category:
        products = products.filter(category__slug=category)

    return render(request, 'product_list.html', {'products': products})

def apply_coupon(request):
    code = request.POST.get('coupon')
    cart = Cart.objects.get(user=request.user, is_paid=False)

    coupon = Coupon.objects.filter(code=code, is_active=True).first()

    if coupon:
        request.session['discount'] = coupon.discount

    return redirect('cart')


class ProductForm(ModelForm):
    class Meta:
        model = Product
        fields = ['product_name', 'product_slug', 'product_description', 'product_price', 'product_demo_price', 'quantity', 'category']


@staff_member_required
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm()
    return render(request, 'product_form.html', {'form': form, 'title': 'Create Product'})


@staff_member_required
def product_update(request, uid):
    product = get_object_or_404(Product, uid=uid)
    if request.method == 'POST':
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect('product_list')
    else:
        form = ProductForm(instance=product)
    return render(request, 'product_form.html', {'form': form, 'title': 'Update Product'})


@staff_member_required
def product_delete(request, uid):
    product = get_object_or_404(Product, uid=uid)
    if request.method == 'POST':
        product.delete()
        return redirect('product_list')
    return render(request, 'product_confirm_delete.html', {'product': product})


