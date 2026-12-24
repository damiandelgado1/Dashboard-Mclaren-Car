from django.shortcuts import render, redirect
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Car


# Display all Car in the Dashboard
class ListCar(ListView):
    model = Car
    template_name = "car/list_car.html"
    context_objects_name = "cars"


# Show detail a Car in the Dashboard
class DetailCar(DetailView):
    model = Car
    template_name = "car/detail_car.html"
    context_objects_name = "car"


# Create new Car in the Dashboard
class CreateCar(CreateView):
    model = Car
    fields = [
        "brand",
        "model",
        "description",
        "motor",
        "dimenssion",
        "weight",
        "tank",
        "consumption",
        "external_color",
        "internal_color",
        "stock",
        "price"
    ]
    template_name = "car/create_car.html"
    success_url = reverse_lazy("home")


# Modify state a Car in the Dashboard
class ModifyCar(UpdateView):
    model = Car
    fields = [
        "stock",
        "price"
    ]
    template_name = "car/modify_car.html"
    success_url = reverse_lazy("home")


# Delete a Car in the Dashboard
class DeleteCar(DeleteView):
    model = Car
    template_name = "car/delete_car.html"
    success_url = reverse_lazy("home")