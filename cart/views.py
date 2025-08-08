from django.shortcuts import render, redirect

from ecommerceapp.models import Product


# Create your views here.



from django.shortcuts import render, get_object_or_404
from .models import Product  # Adjust this if your model name is different

def addtocart(request,product_id):
    cart=request.session.get('cart', {})

    if(str(product_id) in cart):
        cart[str(product_id)] += 1
    else:
        cart[str(product_id)] =1

    request.session['cart']=cart

    return redirect('viewcart')


def viewcart(request):
    cart = request.session.get('cart', {})  # should be a dict
    cart_items = []
    total_price = 0

    for product_id_str, quantity in cart.items():
        try:
            product_id = int(product_id_str)
            product = get_object_or_404(Product, pk=product_id)
            item_total = product.price * quantity
            total_price += item_total

            cart_items.append({
                'product': product,
                'quantity': quantity,
                'item_total': item_total
            })

        except (Product.DoesNotExist, ValueError):
            continue  # skip if ID is invalid or product not found

    context = {
        'cart_items': cart_items,
        'total_price': total_price
    }

    return render(request, 'cart.html', context)

def deletecart(request,product_id):
    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        del cart[str(product_id)]

    request.session['cart']=cart
    return redirect('viewcart')

def minuscart(request,product_id):
    cart=request.session.get('cart', {})

    if(str(product_id) in cart):
        cart[str(product_id)]-=1

    request.session['cart'] = cart

    return redirect('viewcart')

def index(request):
    return render(request, 'cart.html')

def checkout(request):
    return render(request, 'checkout.html')