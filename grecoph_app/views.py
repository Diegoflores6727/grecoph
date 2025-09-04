from django.shortcuts import render, get_object_or_404, redirect
from rest_framework import viewsets, generics
from .models import Project, Vote, Residente
from .serializers import ProjectSerializer, VoteSerializer, ResidenteSerializer

class ProjectViewSet(viewsets.ModelViewSet):
    queryset = Project.objects.all()
    serializer_class = ProjectSerializer

class VoteViewSet(viewsets.ModelViewSet):
    queryset = Vote.objects.all()
    serializer_class = VoteSerializer

class ResidenteListCreate(generics.ListCreateAPIView):
    queryset = Residente.objects.all()
    serializer_class = ResidenteSerializer

class ResidenteRetrieveUpdateDestroy(generics.RetrieveUpdateDestroyAPIView):
    queryset = Residente.objects.all()
    serializer_class = ResidenteSerializer

def residentes_view(request):
    residentes = Residente.objects.all()
    return render(request, 'grecoph_app/residentes.html', {'residentes': residentes})

def editar_residente(request, residente_id):
    residente = get_object_or_404(Residente, id=residente_id)
    if request.method == 'POST':
        residente.nombre = request.POST.get('nombre')
        residente.email = request.POST.get('email')
        residente.parqueadero_asignado = request.POST.get('parqueadero_asignado')
        residente.save()
        return redirect('residentes')
    return render(request, 'grecoph_app/editar_residente.html', {'residente': residente})
