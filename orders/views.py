
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db import transaction

from cart.models import Cart
from .models import Order, OrderItem


@login_required
def checkout(request):

    cart = Cart.objects.filter(user=request.user).first()

    if not cart or not cart.items.exists():
        messages.error(request, 'Your cart is empty.')
        return redirect('cart_detail')

    cart_items = cart.items.select_related('product').all()

    total_amount = sum(
        item.product.price * item.quantity
        for item in cart_items
    )

    if request.method == 'POST':

        full_name = request.POST.get('full_name', '').strip()
        phone = request.POST.get('phone', '').strip()
        address = request.POST.get('address', '').strip()
        payment_method = request.POST.get('payment_method')

        if not full_name or not phone or not address:
            messages.error(request, 'Please fill all required fields.')
            return redirect('checkout')

        if payment_method not in ['COD', 'Online']:
            messages.error(request, 'Invalid payment method.')
            return redirect('checkout')

        with transaction.atomic():

            for item in cart_items:
                if item.quantity > item.product.stock:
                    messages.error(
                        request,
                        f'Insufficient stock for {item.product.name}.'
                    )
                    return redirect('cart_detail')

            order = Order.objects.create(
                user=request.user,
                full_name=full_name,
                phone=phone,
                address=address,
                total_amount=total_amount,
                payment_method=payment_method,
                payment_status='Unpaid'
            )

            for item in cart_items:

                OrderItem.objects.create(
                    order=order,
                    product=item.product,
                    product_name=item.product.name,
                    price=item.product.price,
                    quantity=item.quantity
                )

                item.product.stock -= item.quantity
                item.product.save()

            cart_items.delete()

        return render(
            request,
            'orders/order_success.html',
            {'order': order}
        )

    context = {
        'cart_items': cart_items,
        'total_amount': total_amount
    }

    return render(request, 'orders/checkout.html', context)


@login_required
def my_orders(request):
    orders = Order.objects.filter(
        user=request.user
    ).prefetch_related('items').order_by('-created_at')

    return render(
        request,
        'orders/my_orders.html',
        {'orders': orders}
    )
