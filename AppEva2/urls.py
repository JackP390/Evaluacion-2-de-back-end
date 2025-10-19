from django.urls import path
from . import views


urlpatterns = [
    path('', views.main, name="main"),
    path('detalle/<int:id>', views.detail, name="detail"),
    path('armaduras/<str:calidadArmadura>', views.armaduras, name="armaduras")
]
