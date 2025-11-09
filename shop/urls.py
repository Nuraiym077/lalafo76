from .views import CategoryViewSet, ProductViewSet
from rest_framework import routers
from django.urls import path, include

router = routers.DefaultRouter()
router.register('category', CategoryViewSet)
router.register('product', ProductViewSet)

urlpatterns= [
    path('', include(router.urls)),
]