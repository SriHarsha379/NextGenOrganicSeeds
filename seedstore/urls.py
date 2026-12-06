from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from products.sitemaps import SeedSitemap, StaticSitemap
from django.views.generic import TemplateView
from django.urls import path, include

from cart.views import order_success, phonepe_webhook
from products.views import home_redirect

# 👇 ADD THESE TWO IMPORTS
from django.conf import settings
from django.conf.urls.static import static


sitemaps = {
    "seeds": SeedSitemap,
    "static": StaticSitemap,
}

urlpatterns = [
    path('sitemap.xml', sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('', home_redirect, name='home'),
    path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type='text/plain'), name='robots'),

    # Built-in Django admin
    path('django-admin/', admin.site.urls),

    # Custom admin panel
    path('admin/', include('adminpanel.urls')),

    # Other apps
    path('seeds/', include('products.urls')),
    path('cart/', include('cart.urls')),
    path('accounts/', include('accounts.urls')),
    path('orders/', include('orders.urls')),

    # Misc endpoints
    path('order/success/<str:phonepe_order_id>/', order_success, name='order_success'),
    path('phonepe/webhook/', phonepe_webhook, name='phonepe_webhook'),
    path('payment/response/', phonepe_webhook, name='phonepe_payment_response'),
]

# 👇 ADD THIS BLOCK AT THE VERY BOTTOM
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)