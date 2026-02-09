from django.shortcuts import render
from rest_framework import generics
from .models import Vehicle
from .serializers import VehicleSerializer
# Create your views here.
class VehicleListCreate(generics.ListCreateAPIView):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer

class VehicleDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Vehicle.objects.all()
    serializer_class = VehicleSerializer
# Create your views here.
