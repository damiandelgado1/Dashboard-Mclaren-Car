from django.shortcuts import render
from car.models import Car


# Main page of the Dashboard
def main_page(request):
    cars = Car.objects.all()
    return render(request, "home/base.html", {"cars": cars})