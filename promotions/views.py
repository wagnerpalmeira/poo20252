from django.shortcuts import render
from django.views.generic import ListView
from .models import Product

class ProductListView(ListView):
    queryset = Product.objects.all()
    context_object_name = 'products'

