from django.urls import path, include

urlpatterns = [
    path('', include('gift_exchange.urls')),
]
