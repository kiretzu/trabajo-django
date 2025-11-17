from rest_framework import viewsets
from .models import *
from .serializers import *

class EspecializacionViewSet(viewsets.ModelViewSet):
    queryset = Especializacion.objects.all()
    serializer_class = EspecializacionSerializer

class MedicoViewSet(viewsets.ModelViewSet):
    queryset = Medico.objects.all()
    serializer_class = MedicoSerializer

class EspecializacionMedicoViewSet(viewsets.ModelViewSet):
    queryset = EspecializacionMedico.objects.all()
    serializer_class = EspecializacionMedicoSerializer

class PacienteViewSet(viewsets.ModelViewSet):
    queryset = Paciente.objects.all()
    serializer_class = PacienteSerializer

class CitaViewSet(viewsets.ModelViewSet):
    queryset = Cita.objects.all()
    serializer_class = CitaSerializer

class PacienteCitaViewSet(viewsets.ModelViewSet):
    queryset = PacienteCita.objects.all()
    serializer_class = PacienteCitaSerializer
