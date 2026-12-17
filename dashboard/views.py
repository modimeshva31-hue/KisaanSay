
from django.shortcuts import render
from products.models import Category, Product


def home(request):
    categories = Category.objects.all()

    products = Product.objects.filter(
        is_available=True
    )

    context = {
        'categories': categories,
        'products': products,
    }

    return render(request, 'home.html', context)
