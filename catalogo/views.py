from django.shortcuts import render
from .models import Diseno, Categoria

def home(request):
    # 1. Capturar si el usuario seleccionó una categoría específica
    categoria_id = request.GET.get('categoria')
    
    # 2. Filtrar diseños
    if categoria_id:
        disenos = Diseno.objects.filter(categoria_id=categoria_id)
    else:
        disenos = Diseno.objects.all()

    # 3. Obtener todas las categorías para el menú
    categorias = Categoria.objects.all()
    
    contexto = {
        'lista_disenos': disenos.order_by('-creado_el'),
        'categorias': categorias,
        'filtro_actual': int(categoria_id) if categoria_id else None
    }
    return render(request, 'catalogo/home.html', contexto)
def servicios(request):
    return render(request, 'catalogo/servicios.html')

def contacto(request):
    return render(request, 'catalogo/contacto.html')