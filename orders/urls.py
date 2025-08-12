
from django.urls import path
from . import views

app_name = "orders"

urlpatterns = [
    path("place/", views.place_order, name="place_order"),
    path("success/", views.order_success, name="order_success"),
    path("my-orders/", views.my_orders, name="my_orders"),
    path("contact/", views.contact_admin, name="contact_admin"),
]
