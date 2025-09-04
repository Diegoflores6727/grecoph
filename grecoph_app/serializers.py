from rest_framework import serializers
from .models import Project, Vote, Parqueadero, Residente  # Agrega los modelos faltantes

class ProjectSerializer(serializers.ModelSerializer):
    class Meta:
        model = Project
        fields = '__all__'

class VoteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Vote
        fields = '__all__'

class ParqueaderoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Parqueadero
        fields = ['id', 'nombre', 'ubicacion']  # Campos que queremos exponer del modelo Parqueadero

class ResidenteSerializer(serializers.ModelSerializer):  # Corrige 'ass' por 'class'
    parqueadero_asignado = ParqueaderoSerializer(read_only=True)  # Relacionamos el parqueadero asignado como un objeto anidado

    class Meta:
        model = Residente
        fields = ['id', 'nombre', 'email', 'parqueadero_asignado']  # Campos a exponer del modelo Residente 