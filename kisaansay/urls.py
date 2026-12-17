
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    # Admin Panel
    path('admin/', admin.site.urls),

    # Homepage
    path('', include('dashboard.urls')),

    # User Authentication
    path('accounts/', include('accounts.urls')),

    # Products
    path('products/', include('products.urls')),

    # Shopping Cart
    path('cart/', include('cart.urls')),

    # Orders
    path('orders/', include('orders.urls')),
]


# Media Files
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )
