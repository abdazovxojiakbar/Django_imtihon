from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .forms import ProductForm, OrderForm, OrderForm
from .models import Product


@login_required
def product_create(request):
    # 🔐 ROLE CHECK
    if request.user.role not in ['admin', 'seller']:
        return HttpResponseForbidden("Siz product qo‘sha olmaysiz")

    if request.method == 'POST':
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            product = form.save(commit=False)
            product.created_by = request.user  # MUHIM
            product.save()
            return redirect('product_list')
    else:
        form = ProductForm()

    return render(request, 'products/product_create.html', {'form': form})

def product_list(request):
    products = Product.objects.all()

    context = {
        'products': products,
    }

    return render(request, 'products/list.html', context)

def product_detail(request, pk):
    product = Product.objects.get(pk=pk)
    context = {
        'product': product,
    }
    return render(request, 'product/detail.html', context)

def create_order(request):
    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            form.user = request.user
            form.save()
            return redirect('product_list')
    form = OrderForm()
    # if request.user.role not in ['admin', 'seller']:
    #     form = OrderForm(request.POST or None)
    return render(request, 'order/create.html', {'form': form})
