from rest_framework import status
from rest_framework.response import Response
from rest_framework.decorators import api_view
from .models import Product
from django.shortcuts import get_object_or_404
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
            'msg':'well done product is created'
        },
        status=status.HTTP_201_CREATED
    )

@api_view(['GET'])
def product_list(request):
    products = Product.objects.all()
    data = []
    for product in products:
        data.append({
            'id':product.id,
            'name':product.name,
            'desc':product.desc,
            'price':product.price
        })
    return Response(
        {
            'msg':'product fetched successfully',
            'count':len(data),
            'products':data
        },
        status=status.HTTP_200_OK

        )

@api_view(['GET'])
def product_detail(request, pk):
    product = get_object_or_404(Product, pk =pk)
    return Response(
        {
            'msg':'product detail',
            'product':{
                
                'name':product.name,
                'desc':product.desc,
                'price':product.price
            }
        }, 
        status = status.HTTP_200_OK
    )
@api_view(['PUT'])
def product_update(request, pk):
    product = get_object_or_404(Product, pk=pk)
    name = request.data.get('name')
    desc = request.data.get('desc')
    price = request.data.get('price')

    product.name = name
    product.desc = desc
    product.price = price

    product.save()

    return Response(
        {
            'msg':'product updated',
            'product':{
                'id': product.id,
                'name': product.name,
                'desc': product.desc,
                'price': product.price
            }
        },
        status=status.HTTP_200_OK
    )

@api_view(['DELETE'])
def product_delete(request, pk):
    product = get_object_or_404(Product, pk=pk)
    product.delete()
    return Response(
        {
            'msg':'product deleted successfully'
        },
        status=status.HTTP_200_OK
    )





