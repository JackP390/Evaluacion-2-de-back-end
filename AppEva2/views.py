from django.shortcuts import render
from .models import Producto
from django.db.models import Q

# Create your views here.
def main(request):
    context = {}
    query = request.GET.get('q')
    figuras = Producto.objects.all()
    if query:
        figuras = figuras.filter(Q(nombreProducto__icontains=query) | Q(descripcion__icontains=query)).distinct()
    context["figuras"] = figuras
    return render(request, 'main.html', context)

def detail(request, id):
    context = {}
    figuras = Producto.objects.get(id = id)
    context["figura"] = figuras
    return render(request, 'detail_figure.html', context)

def armaduras(request, calidadArmadura):
    context = {}
    figuras_filtradas = Producto.objects.filter(calidadArmadura = calidadArmadura)
    context['figuras'] = figuras_filtradas
    context['armadura'] = calidadArmadura
    return render(request, "quality_armor.html", context)