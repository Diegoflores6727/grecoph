from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, VoteViewSet

router = DefaultRouter()
router.register(r'grecoph_app', ProjectViewSet)
router.register(r'votes', VoteViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
]
 
 # urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('residentes/', views.ResidenteListCreate.as_view(), name='residentes_list_create'),
    path('residentes/<int:pk>/', views.ResidenteRetrieveUpdateDestroy.as_view(), name='residentes_detail'),
]
