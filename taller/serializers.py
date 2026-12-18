import re

from rest_framework import serializers
from taller.models import Cliente, CategoriaServicio, Vehiculo, OrdenTrabajo

class ClienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cliente
        fields = '__all__'

    # Formato: números, guion y dígito verificador. Se guarda sin puntos y con K mayúscula
    def validate_rut(self, value):
        if ' ' in value:
            raise serializers.ValidationError('El RUT no debe contener espacios.')

        rut = value.replace('.', '').upper()
        if not re.fullmatch(r'[0-9]{7,8}-[0-9K]', rut):
            raise serializers.ValidationError('El RUT debe tener guion y dígito verificador. Ejemplo: 12345678-5.')

        # Se revisa de nuevo el único, porque el RUT pudo cambiar al normalizarse
        repetidos = Cliente.objects.filter(rut=rut)
        if self.instance:
            repetidos = repetidos.exclude(pk=self.instance.pk)
        if repetidos.exists():
            raise serializers.ValidationError('Ya existe un cliente con este RUT.')
        return rut


class CategoriaServicioSerializer(serializers.ModelSerializer):
    class Meta:
        model = CategoriaServicio
        fields = '__all__'


class VehiculoSerializer(serializers.ModelSerializer):
    # Dato de solo lectura para mostrar el dueño junto a su ID
    propietario_nombre = serializers.CharField(source='propietario.nombre', read_only=True)

    class Meta:
        model = Vehiculo
        fields = '__all__'

    def validate_anio(self, value):
        if value < 1960 or value > 2027:
            raise serializers.ValidationError('El año debe estar entre 1960 y 2027.')
        return value

    # Se guarda en mayúsculas, sin guiones, puntos ni espacios
    def validate_patente(self, value):
        patente = re.sub(r'[-. ]', '', value).upper()
        if not re.fullmatch(r'[A-Z0-9]{6,}', patente):
            raise serializers.ValidationError('La patente debe tener al menos 6 caracteres alfanuméricos.')

        repetidos = Vehiculo.objects.filter(patente=patente)
        if self.instance:
            repetidos = repetidos.exclude(pk=self.instance.pk)
        if repetidos.exists():
            raise serializers.ValidationError('Ya existe un vehículo con esta patente.')
        return patente


class OrdenTrabajoSerializer(serializers.ModelSerializer):
    vehiculo_patente = serializers.CharField(source='vehiculo.patente', read_only=True)
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)

    class Meta:
        model = OrdenTrabajo
        fields = '__all__'

    def validate_costo_total(self, value):
        if value <= 0:
            raise serializers.ValidationError('El costo total debe ser mayor a 0.')
        return value

    # Reglas que usan más de un campo
    def validate(self, data):
        # En un PATCH llegan solo algunos campos: los que faltan se toman de la orden guardada
        categoria = data.get('categoria', getattr(self.instance, 'categoria', None))
        estado = data.get('estado', getattr(self.instance, 'estado', 'INGRESADA'))
        diagnostico = data.get('diagnostico', getattr(self.instance, 'diagnostico', ''))

        if not categoria.activa:
            raise serializers.ValidationError({
                'categoria': f'La categoría "{categoria.nombre}" está inactiva y no admite órdenes.'
            })

        if estado == 'FINALIZADA' and len(diagnostico.strip()) < 15:
            raise serializers.ValidationError({
                'diagnostico': 'Para finalizar la orden, el diagnóstico debe tener al menos 15 caracteres.'
            })
        return data
