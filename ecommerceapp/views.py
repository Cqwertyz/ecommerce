from django.db.models import Q
from django.shortcuts import render

from ecommerceapp.models import category, Product


# Create your views here.



def index(request):
    cat=category.objects.all()
    allprod=Product.objects.all()
    categories = category.objects.prefetch_related('product_set').all()
    return render(request,'index.html',{'category':cat,'allproduct':allprod,'relatedcat':categories})

def product(request,id):
    cat = category.objects.all()
    product=Product.objects.filter(category=id)
    return render(request,'products.html',{'category':cat,'product':product})

def productdetail(request,id):
    cat = category.objects.all()
    product = Product.objects.get(id=id)
    relatedproducts = Product.objects.filter(category=product.category).exclude(id=id)
    return render(request, 'product-detail.html', {'relatedproducts':relatedproducts,'category':cat,'product': product})

def search(request):
    cat = category.objects.all()
    query = request.GET.get('q')
    results = []

    if query:
        results = Product.objects.filter(
            Q(name__icontains=query) |
            Q(description__icontains=query)
        )

    return render(request, 'search-results.html', {'query': query, 'product': results,'category':cat})