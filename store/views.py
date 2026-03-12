from django.shortcuts import render,redirect
from .models import Product, Cart, CartItem, Order, OrderItem


def product_list(request):

    products = Product.objects.all()

    return render(request,'product_list.html',{'products':products})


def add_to_cart(request,product_id):

    product = Product.objects.get(id=product_id)

    cart, created = Cart.objects.get_or_create(user=request.user)

    item, created = CartItem.objects.get_or_create(cart=cart,product=product)

    if not created:
        item.quantity += 1
        item.save()

    return redirect('cart')


def cart_view(request):

    cart = Cart.objects.get(user=request.user)

    items = CartItem.objects.filter(cart=cart)

    return render(request,'cart.html',{'items':items})


def checkout(request):

    cart = Cart.objects.get(user=request.user)

    items = CartItem.objects.filter(cart=cart)

    order = Order.objects.create(user=request.user,address="Customer Address")

    for item in items:

        OrderItem.objects.create(
            order=order,
            product=item.product,
            quantity=item.quantity,
            price=item.product.price
        )

    items.delete()

    return redirect('/')
def search(request):

    query = request.GET.get('q')

    products = Product.objects.filter(name__icontains=query)

    return render(request,'search.html',{'products':products})
def search(request):

    query = request.GET.get('q')

    products = Product.objects.filter(name__icontains=query)

    return render(request,'product_list.html',{'products':products})