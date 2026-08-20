from django.contrib import admin
from django.urls import path, include
from .views import main_page


urlpatterns = [
    path('', main_page, name="home"),
    path('car/', include("car.urls", namespace="car")),
    path('admin/', admin.site.urls),
]