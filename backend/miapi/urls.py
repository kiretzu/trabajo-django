from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'especializaciones', EspecializacionViewSet)
router.register(r'medicos', MedicoViewSet)
router.register(r'especializaciones_medicos', EspecializacionMedicoViewSet)
router.register(r'pacientes', PacienteViewSet)
router.register(r'citas', CitaViewSet)
router.register(r'pacientes_citas', PacienteCitaViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
