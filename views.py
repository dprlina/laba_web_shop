from django.shortcuts import render
from .models import Cart

def carts_list(request):
    carts = Cart.objects.all()
    return render(request, 'shop/carts_list.html', {'carts': carts})
