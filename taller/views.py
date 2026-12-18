from django.db.models import ProtectedError

from taller.models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo
from taller.serializers import ClienteSerializer, CategoriaServicioSerializer, VehiculoSerializer, OrdenTrabajoSerializer
from rest_framework import generics, mixins
from rest_framework.response import Response
from rest_framework import status

# Clases Mix    -> /api/recurso/        GET lista todos, POST inserta uno nuevo
# Clases DetMix -> /api/recurso/<id>/   GET, PUT, PATCH y DELETE según el id


# CLIENTES

class ClienteMix(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)

class ClienteDetMix(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = Cliente.objects.all()
    serializer_class = ClienteSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk)

    def delete(self, request, pk):
        # PROTECT impide borrar registros que están en uso
        try:
            return self.destroy(request, pk)
        except ProtectedError:
            return Response({'detail': 'No se puede eliminar: el cliente tiene vehículos con órdenes de trabajo.'}, status=status.HTTP_400_BAD_REQUEST)


# CATEGORIAS DE SERVICIO

class CategoriaMix(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = CategoriaServicio.objects.all()
    serializer_class = CategoriaServicioSerializer

    # Filtro opcional: /api/categorias/?activa=true  o  ?activa=false
    def get_queryset(self):
        categorias = CategoriaServicio.objects.all()
        activa = self.request.query_params.get('activa')
        if activa in ('true', 'false'):
            categorias = categorias.filter(activa=(activa == 'true'))
        return categorias

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)

class CategoriaDetMix(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = CategoriaServicio.objects.all()
    serializer_class = CategoriaServicioSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk)

    def delete(self, request, pk):
        # PROTECT impide borrar registros que están en uso
        try:
            return self.destroy(request, pk)
        except ProtectedError:
            return Response({'detail': 'No se puede eliminar: la categoría tiene órdenes de trabajo.'}, status=status.HTTP_400_BAD_REQUEST)


# VEHICULOS

class VehiculoMix(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Vehiculo.objects.select_related('propietario')
    serializer_class = VehiculoSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)

class VehiculoDetMix(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = Vehiculo.objects.select_related('propietario')
    serializer_class = VehiculoSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk)

    def delete(self, request, pk):
        # PROTECT impide borrar registros que están en uso
        try:
            return self.destroy(request, pk)
        except ProtectedError:
            return Response({'detail': 'No se puede eliminar: el vehículo tiene órdenes de trabajo.'}, status=status.HTTP_400_BAD_REQUEST)


# ORDENES DE TRABAJO

class OrdenMix(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = OrdenTrabajo.objects.select_related('vehiculo', 'categoria')
    serializer_class = OrdenTrabajoSerializer

    def get(self, request):
        return self.list(request)

    def post(self, request):
        return self.create(request)

class OrdenDetMix(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = OrdenTrabajo.objects.select_related('vehiculo', 'categoria')
    serializer_class = OrdenTrabajoSerializer

    def get(self, request, pk):
        return self.retrieve(request, pk)

    def put(self, request, pk):
        return self.update(request, pk)

    def patch(self, request, pk):
        return self.partial_update(request, pk)

    def delete(self, request, pk):
        return self.destroy(request, pk)
