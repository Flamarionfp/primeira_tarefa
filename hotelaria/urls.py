from django.urls import path

from . import views

app_name = "hotelaria"

urlpatterns = [
    path("", views.index, name="index"),
    path("funcionarios/", views.funcionarios, name="funcionarios"),
    path("hoteis/", views.hoteis, name="hoteis"),
]
