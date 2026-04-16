from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required

from .forms import DeliveryForm, RegisterForm
from .models import Delivery


def home(request):
    return render(request, 'core/home.html')


def contacts(request):
    return render(request, 'core/contacts.html')


def about(request):
    return render(request, 'core/about.html')


def delivery(request):
    if request.method == 'POST':
        form = DeliveryForm(request.POST)
        if form.is_valid():
            obj = form.save(commit=False)
            if request.user.is_authenticated:
                obj.user = request.user
            obj.save()

            messages.success(request, "Замовлення створено 🚀")
            return redirect('my_orders')
    else:
        form = DeliveryForm()

    return render(request, 'core/delivery.html', {'form': form})


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Реєстрація успішна!")
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'core/register.html', {'form': form})


@login_required
def my_orders(request):
    orders = Delivery.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'core/my_orders.html', {'orders': orders})