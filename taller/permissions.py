from rest_framework.permissions import BasePermission, SAFE_METHODS

# Permisos según el rol del usuario que viene en el token JWT:
#   Administrador (is_staff)  -> todo
#   Tecnico (grupo)           -> consulta todo, crea y actualiza órdenes de trabajo
#   Cliente (grupo)           -> solo consulta el catálogo de categorías
class PermisoPorRol(BasePermission):
    message = 'Tu rol no tiene permiso para realizar esta acción.'

    def has_permission(self, request, view):
        usuario = request.user
        if not usuario.is_authenticated:
            return False
        if usuario.is_staff:
            return True

        recurso = view.queryset.model.__name__
        if usuario.groups.filter(name='Tecnico').exists():
            if request.method in SAFE_METHODS:
                return True
            return recurso == 'OrdenTrabajo' and request.method in ('POST', 'PUT', 'PATCH')

        if usuario.groups.filter(name='Cliente').exists():
            return recurso == 'CategoriaServicio' and request.method in SAFE_METHODS
        return False
