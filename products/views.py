from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib import messages
from django.http import JsonResponse
from .models import Product, Cart
from .forms import ProductForm

def home(request):
    products = Product.objects.all()
    return render(request, 'products/home.html', {'products': products})

def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    tax_rate = 0.08
    tax_amount = round(float(product.price) * tax_rate, 2)
    total_with_tax = round(float(product.price) + tax_amount, 2)
    
    return render(request, 'products/product_detail.html', {
        'product': product,
        'tax_amount': tax_amount,
        'total_with_tax': total_with_tax
    })

def is_staff(user):
    return user.is_staff

@login_required
@user_passes_test(is_staff)
def product_create(request):
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.created_by = request.user
            product.save()
            messages.success(request, 'Product created successfully!')
            return redirect('admin_products')
    else:
        form = ProductForm()
    return render(request, 'products/product_form.html', {'form': form, 'action': 'Create'})

@login_required
@user_passes_test(is_staff)
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES, instance=product)
        if form.is_valid():
            form.save()
            messages.success(request, 'Product updated successfully!')
            return redirect('admin_products')
    else:
        form = ProductForm(instance=product)
    return render(request, 'products/product_form.html', {'form': form, 'action': 'Update', 'product': product})

@login_required
@user_passes_test(is_staff)
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    if request.method == 'POST':
        product.delete()
        messages.success(request, 'Product deleted successfully!')
        return redirect('admin_products')
    return render(request, 'products/product_confirm_delete.html', {'product': product})

@login_required
@user_passes_test(is_staff)
def admin_products(request):
    products = Product.objects.all()
    return render(request, 'products/admin_products.html', {'products': products})

@login_required
def add_to_cart(request, product_id):
    if request.method == 'POST':
        product = get_object_or_404(Product, id=product_id)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity > product.stock:
            return JsonResponse({'success': False, 'message': 'Not enough stock'})
        
        cart_item, created = Cart.objects.get_or_create(
            user=request.user,
            product=product,
            defaults={'quantity': quantity}
        )
        
        if not created:
            cart_item.quantity += quantity
            if cart_item.quantity > product.stock:
                return JsonResponse({'success': False, 'message': 'Exceeds available stock'})
            cart_item.save()
        
        cart_count = Cart.objects.filter(user=request.user).count()
        return JsonResponse({'success': True, 'cart_count': cart_count})
    
    return JsonResponse({'success': False})

@login_required
def cart_view(request):
    cart_items = Cart.objects.filter(user=request.user).select_related('product')
    
    subtotal = sum(item.subtotal for item in cart_items)
    tax = round(subtotal * 0.08, 2)
    total = round(subtotal + tax, 2)
    
    return render(request, 'products/cart.html', {
        'cart_items': cart_items,
        'subtotal': subtotal,
        'tax': tax,
        'total': total
    })

@login_required
def update_cart(request, cart_id):
    if request.method == 'POST':
        cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
        quantity = int(request.POST.get('quantity', 1))
        
        if quantity <= 0:
            cart_item.delete()
        elif quantity <= cart_item.product.stock:
            cart_item.quantity = quantity
            cart_item.save()
        else:
            return JsonResponse({'success': False, 'message': 'Not enough stock'})
        
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})

@login_required
def remove_from_cart(request, cart_id):
    if request.method == 'POST':
        cart_item = get_object_or_404(Cart, id=cart_id, user=request.user)
        cart_item.delete()
        return JsonResponse({'success': True})
    return JsonResponse({'success': False})
