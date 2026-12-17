
from django.shortcuts import get_object_or_404, redirect, render
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.contrib import messages

from products.models import Product
from .models import Cart, CartItem


@login_required
@require_POST
def add_to_cart(request, product_id):

    product = get_object_or_404(
        Product,
        id=product_id,
        is_available=True
    )

    if product.stock <= 0:
        messages.error(request, 'Product is out of stock.')
        return redirect('home')

    cart, created = Cart.objects.get_or_create(
        user=request.user
    )

    cart_item, created = CartItem.objects.get_or_create(
        cart=cart,
        product=product,
        defaults={'quantity': 1}
    )

    if not created:
        if cart_item.quantity < product.stock:
            cart_item.quantity += 1
            cart_item.save()
        else:
            messages.error(
                request,
                'You cannot add more than available stock.'
            )
            return redirect('home')

    messages.success(
        request,
        f'{product.name} added to your cart!'
    )

    return redirect('home')


@login_required
def cart_detail(request):

    cart = Cart.objects.filter(
        user=request.user
    ).first()

    cart_items = []
    total_amount = 0

    if cart:
        cart_items = cart.items.select_related('product').all()

        for item in cart_items:
            item.total_price = item.product.price * item.quantity
            total_amount += item.total_price

    context = {
        'cart': cart,
        'cart_items': cart_items,
        'total_amount': total_amount,
    }

    return render(
        request,
        'cart/cart_detail.html',
        context
    )


@login_required
@require_POST
def update_cart(request, item_id):

    cart_item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    action = request.POST.get('action')

    if action == 'increase':

        if cart_item.quantity < cart_item.product.stock:
            cart_item.quantity += 1
            cart_item.save()
        else:
            messages.error(request, 'Available stock limit reached.')

    elif action == 'decrease':

        if cart_item.quantity > 1:
            cart_item.quantity -= 1
            cart_item.save()
        else:
            cart_item.delete()

    return redirect('cart_detail')


@login_required
@require_POST
def remove_from_cart(request, item_id):

    cart_item = get_object_or_404(
        CartItem,
        id=item_id,
        cart__user=request.user
    )

    cart_item.delete()

    messages.success(request, 'Product removed from cart.')

    return redirect('cart_detail')
