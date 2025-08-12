# ecommerce_project/urls.py
from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from django.views.generic import RedirectView
from orders import views as order_views

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="orders:my_orders", permanent=False)),
    path("admin/", admin.site.urls),
    path("orders/", include("orders.urls", namespace="orders")),

    # password reset flow with exact URLs requested:
    path("password-reset/", auth_views.PasswordResetView.as_view(
        template_name="registration/password_reset_form.html"
    ), name="password_reset"),
    path("password-reset/done/", auth_views.PasswordResetDoneView.as_view(
        template_name="registration/password_reset_done.html"
    ), name="password_reset_done"),
    path("reset/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(
        template_name="registration/password_reset_confirm.html"
    ), name="password_reset_confirm"),
    path("reset/done/", auth_views.PasswordResetCompleteView.as_view(
        template_name="registration/password_reset_complete.html"
    ), name="password_reset_complete"),

    # login/logout and password change views:
    path("accounts/", include("django.contrib.auth.urls")),
]
