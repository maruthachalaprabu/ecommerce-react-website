#views.py

from django.http import JsonResponse

from rest_framework.decorators import api_view
from rest_framework.response import Response
from.products import products
from.models import Product

from .serializers import ProductSerializer



@api_view(["GET"])
def getRoutes(request):
    routes = [
        '/api/products/',
        '/api/products/create/',
        '/api/products/upload/',
        '/api/products/<id>/reviews/',
        '/api/products/top/',
        '/api/products/<id>/',
        '/api/products/delete/<id>/',
        '/api/products/update/<id>/',
    ]
    return Response(routes)

@api_view(['GET'])
def getProducts(request):
    products =Product.objects.all()
    seralizer=ProductSerializer(products,many=True)
    return Response(seralizer.data)
    #return Response(products)

    


@api_view(["GET"])
def getProduct(request, pk):
    product=Product.objects.get(_id=pk)
    serailizer=ProductSerializer(product,many=False)
    return Response(serailizer.data)
    # product = None
    # for i in products:
    #     if i['_id'] == pk:
    #         product = i
    #         break
    
    # if product:
    #     return Response(product)
    # else:
    #     return Response({'error': 'Product not found'}, status=404)
    
  



    



# from django.http import JsonResponse
# from rest_framework.decorators import api_view
# from .products import products  # Assuming products is correctly imported


# def getRoutes(request):
#     routes = [
#         '/api/products/',
#         '/api/products/create/',
#         '/api/products/upload/',
#         '/api/products/<id>/reviews/',
#         '/api/products/top/',
#         '/api/products/<id>/',
#         '/api/products/delete/<id>/',
#         '/api/products/update/<id>/',
#     ]
#     return JsonResponse(routes, safe=False)

# def getProducts(request):
#     # Assuming products is a list of dictionaries or a dictionary
#     return JsonResponse(products, safe=False)
#----------------------------------------------------------------------------------------------------------------------------------------
