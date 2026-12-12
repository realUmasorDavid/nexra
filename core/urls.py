from django.urls import path
from .views import (
    index,
    privacy_policy,
    shipping_returns,
    terms_of_service,
)

app_name = 'core'

urlpatterns = [
    path('', index, name='index'),
    path('privacy/', privacy_policy, name='privacy_policy'),
    path('terms/', terms_of_service, name='terms_of_service'),
    path('shipping-returns/', shipping_returns, name='shipping_returns'),
]