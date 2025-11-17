from rest_framework import serializers
from .models import *

class EspecializacionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Especializacion
        fields = '__all__'

class MedicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Medico
        fields = '__all__'

class EspecializacionMedicoSerializer(serializers.ModelSerializer):
    class Meta:
        model = EspecializacionMedico
        fields = '__all__'

class PacienteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Paciente
        fields = '__all__'

class CitaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cita
        fields = '__all__'

class PacienteCitaSerializer(serializers.ModelSerializer):
    class Meta:
        model = PacienteCita
        fields = '__all__'
