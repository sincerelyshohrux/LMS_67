from django.shortcuts import render, get_object_or_404

# Create your views here.
from django.shortcuts import render
from .models import Product

# Avvalgi view (Ro'yxat uchun)
def product_list(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

# YANGI: Bitta mahsulot tafsiloti uchun
def product_detail(request, pk):
    product = get_object_or_404(Product, pk=pk)
    return render(request, 'product_detail.html', {'product': product})