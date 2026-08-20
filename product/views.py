
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import Product

@api_view(['POST'])
def product_create(request):
    name = request.data.get('name')
    desc = request.data.get('desc')
    price = request.data.get('price')

    product = Product(
        name = name,
        desc = desc,
        price = price
    )

    product.save()
    return Response(
        {
            'msg':'product created',
            'status':status.HTTP_201_CREATED
        }
    )
    

@api_view(["GET"])
def product_list(request):
    products = Product.objects.all()#[obj1, obj2, obj3]

    data = []

    for product in products:
        data.append({
            'id':product.id,
            'name':product.name,
            'desc':product.desc,
            'price':product.price
            })
    return Response({
        'msg':'product fetched successfully',
        'count': len(data),
        'products': data
        },status=status.HTTP_200_OK
    )


@api_view(['GET'])
def product_detail(request, id):
    try:
        product = Product.objects.get(id =id)
    except Product.DoesNotExist:
        return Response({'msg':'Product not found'},
        status=status.HTTP_404_NOT_FOUND)
    
    data = {
        'id':product.id,
        'name':product.name,
        'desc':product.desc,
        'price':product.price
    }
    return Response(
        {
            'msg':'product fetched successfully',
            'product':data
        },
        status=status.HTTP_200_OK
    ) 







