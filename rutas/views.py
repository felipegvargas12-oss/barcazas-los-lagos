from django.db.models import Prefetch, Q
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticatedOrReadOnly

from .map_data import buscar_punto_mapa
from .models import Horario, Ruta
from .serializers import RutaSerializer

# ==========================================
# 1. VISTAS WEB BÁSICAS (HTML)
# ==========================================

def inicio(request):
    return render(request, 'rutas/inicio.html')

def horarios(request):
    busqueda = request.GET.get('q', '').strip()
    salidas_vigentes = Horario.objects.filter(
        activo=True,
        salida__gte=timezone.now(),
    ).order_by('salida')

    trayectos = Ruta.objects.prefetch_related(
        Prefetch('horarios', queryset=salidas_vigentes)
    )

    if busqueda:
        trayectos = trayectos.filter(
            Q(origen__icontains=busqueda) | Q(destino__icontains=busqueda)
        )

    trayectos = trayectos.order_by('-fecha_creacion')
    return render(
        request,
        'rutas/horarios.html',
        {'trayectos': trayectos, 'busqueda': busqueda},
    )

def detalle_ruta(request, pk):
    ruta = get_object_or_404(Ruta, pk=pk)
    punto_origen = buscar_punto_mapa(ruta.origen)
    punto_destino = buscar_punto_mapa(ruta.destino)

    puntos_mapa = []
    hornopiren_es_referencial = False

    if punto_origen and punto_destino:
        puntos_mapa = [punto_origen, punto_destino]
        hornopiren_es_referencial = bool(
            'hornopiren' in punto_origen['name'].lower().replace('é', 'e')
            or 'hornopiren' in punto_destino['name'].lower().replace('é', 'e')
        )

    proximas_salidas = ruta.horarios.filter(
        activo=True,
        salida__gte=timezone.now(),
    ).order_by('salida')

    return render(
        request,
        'rutas/detalle_ruta.html',
        {
            'ruta': ruta,
            'puntos_mapa': puntos_mapa,
            'hornopiren_es_referencial': hornopiren_es_referencial,
            'proximas_salidas': proximas_salidas,
        },
    )


# ==========================================
# 2. VISTA API REST (JSON / DRF)
# ==========================================

class RutaViewSet(viewsets.ModelViewSet):
    queryset = Ruta.objects.all().order_by('-id')
    serializer_class = RutaSerializer
    permission_classes = [IsAuthenticatedOrReadOnly]