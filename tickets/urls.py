from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import TrainViewSet, TicketViewSet

router = DefaultRouter()
router.register(r'trains', TrainViewSet)
router.register(r'tickets', TicketViewSet)

urlpatterns = [
    path('', include(router.urls)),
]
