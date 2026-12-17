
from django.urls import path
from . import views

urlpatterns = [

    # Add Product to Cart
    path(
        'add/<int:product_id>/',
        views.add_to_cart,
        name='add_to_cart'
    ),

    # Cart Page
    path(
        '',
        views.cart_detail,
        name='cart_detail'
    ),

    # Update Cart Quantity
    path(
        'update/<int:item_id>/',
        views.update_cart,
        name='update_cart'
    ),

    # Remove Product from Cart
    path(
        'remove/<int:item_id>/',
        views.remove_from_cart,
        name='remove_from_cart'
    ),

]
