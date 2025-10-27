from rest_framework import serializer
from .models import inventario

class inventarioserializer (serializer.modelserializer):
    class meta:
        model = inventario
        fields = ['id','nombre', 'descripcion']