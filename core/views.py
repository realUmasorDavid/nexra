from django.shortcuts import render
from products.models import Product
# Create your views here.

def index(request):
    featured_products = Product.objects.filter(is_featured=True)
    return render(request, 'core/index.html', {'featured_products': featured_products})


def privacy_policy(request):
    return render(request, 'core/privacy_policy.html')


def terms_of_service(request):
    return render(request, 'core/terms_of_service.html')


def shipping_returns(request):
    return render(request, 'core/shipping_returns.html')