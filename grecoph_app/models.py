from django.db import models

# Create your models here.
from django.db import models

class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    priority = models.IntegerField()
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, default="Pending")
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.title

class Vote(models.Model):
    project = models.ForeignKey(Project, on_delete=models.CASCADE)
    user = models.CharField(max_length=100)  # Puede ser un ForeignKey a User si hay autenticación
    vote = models.BooleanField(default=False)
    
    def __str__(self):
        return f"Vote for {self.project.title} by {self.user}"

# models.py
from django.db import models

class Parqueadero(models.Model):
    nombre = models.CharField(max_length=50)
    ubicacion = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.nombre} - {self.ubicacion}"

class Residente(models.Model):
    nombre = models.CharField(max_length=100)
    email = models.EmailField()
    parqueadero_asignado = models.ForeignKey(Parqueadero, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.nombre} - {self.email}"