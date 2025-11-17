from django.db import models

class Especializacion(models.Model):
    esp_id = models.AutoField(primary_key=True)
    esp_nombre_especializacion = models.CharField(max_length=100)

class Medico(models.Model):
    med_id = models.AutoField(primary_key=True)
    med_nombres = models.CharField(max_length=100)
    med_apellidos = models.CharField(max_length=100)
    med_licencia = models.CharField(max_length=50)
    especializaciones = models.ManyToManyField(Especializacion, through='EspecializacionMedico')

class EspecializacionMedico(models.Model):
    esp_med_id = models.AutoField(primary_key=True)
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE)
    especializacion = models.ForeignKey(Especializacion, on_delete=models.CASCADE)

class Paciente(models.Model):
    pac_id = models.AutoField(primary_key=True)
    pac_tipo_documento = models.CharField(max_length=20)
    pac_nombres = models.CharField(max_length=100)
    pac_apellidos = models.CharField(max_length=100)

class Cita(models.Model):
    cit_id = models.AutoField(primary_key=True)
    cit_especialidad = models.ForeignKey(Especializacion, on_delete=models.CASCADE)
    medico = models.ForeignKey(Medico, on_delete=models.CASCADE)

class PacienteCita(models.Model):
    pac_cit_id = models.AutoField(primary_key=True)
    pac_cit_fecha = models.DateField()
    pac_cit_hora = models.TimeField()
    paciente = models.ForeignKey(Paciente, on_delete=models.CASCADE)
    cita = models.ForeignKey(Cita, on_delete=models.CASCADE)
