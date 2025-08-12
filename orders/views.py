# orders/views.py
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.core.mail import send_mail
from django.conf import settings
from .forms import OrderForm, ContactForm
from .models import Order

@login_required
def place_order(request):
    if request.method == "POST":
        form = OrderForm(request.POST)
        if form.is_valid():
            order = form.save(commit=False)
            order.user = request.user
            order.save()

            # Send order confirmation to customer
            subject = f"Order Confirmation — Order #{order.pk}"
            message = (
                f"Hi {request.user.get_full_name() or request.user.username},\n\n"
                f"Thanks for your order!\n\n"
                f"Order ID: {order.pk}\n"
                f"Total amount: ${order.total_amount}\n\n"
                "We will contact you when your order ships.\n\n"
                "Regards,\nE-Commerce Team"
            )
            from_email = settings.DEFAULT_FROM_EMAIL or settings.EMAIL_HOST_USER
            send_mail(subject, message, from_email, [order.email], fail_silently=False)

            # Optionally notify admin too (appear in logs or another address)
            admin_email = from_email
            admin_subject = f"New Order #{order.pk} by {request.user.username}"
            admin_message = f"Customer: {order.fullname}\nEmail: {order.email}\nTotal: ${order.total_amount}"
            send_mail(admin_subject, admin_message, from_email, [admin_email], fail_silently=True)

            return redirect("orders:order_success")
    else:
        form = OrderForm()
    return render(request, "orders/order_form.html", {"form": form})

@login_required
def order_success(request):
    return render(request, "orders/order_success.html")

@login_required
def my_orders(request):
    qs = Order.objects.filter(user=request.user).order_by("-created_at")
    return render(request, "orders/order_list.html", {"orders": qs})

@login_required
def contact_admin(request):
    success = False
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            subject = f"[Customer Contact] {form.cleaned_data['subject']}"
            message = form.cleaned_data["message"]
            from_email = settings.DEFAULT_FROM_EMAIL or settings.EMAIL_HOST_USER
            admin_email = from_email
            send_mail(subject, message, from_email, [admin_email], fail_silently=False)
            success = True
            form = ContactForm()
    else:
        form = ContactForm()
    return render(request, "orders/contact_form.html", {"form": form, "success": success})
