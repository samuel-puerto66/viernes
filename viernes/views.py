from django.shortcuts import render
from rest_framework import generics
from .models import inventario
from .serialiers import inventarioserializer

class invevntariolistcreatieview(generics.listcreateAPIview):

    queryset = inventario.objects.all()
    serializer_class = inventarioserializer
    
