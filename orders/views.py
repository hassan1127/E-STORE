from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Order, OrderItem
from cart.cart import Cart

@login_required
def order_create(request):
    cart = Cart(request)

    if len(cart) == 0:
        return redirect('cart_detail')

    if request.method == 'POST':
        address = request.POST.get('address', '').strip()
        if address:
            order = Order.objects.create(
                user=request.user,
                address=address
            )
            for item in cart:
                OrderItem.objects.create(
                    order=order,
                    product=item['product'],
                    quantity=item['quantity'],
                    price=item['price']
                )
            cart.clear()
            return redirect('order_list')

    return render(request, 'orders/order_create.html', {'cart': cart})


@login_required
def order_list(request):
    orders = Order.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'orders/order_list.html', {'orders': orders})
