from ecommerceapp.models import category


def layout_data(request):
    cat = category.objects.all()
    cart = request.session.get('cart', {})
    cart_count=sum(cart.values())
    return {
        'cart_item_count': cart_count,
        'category': cat,
    }