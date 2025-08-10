from django.urls import path, include
from .import views
from .views import *
from rest_framework.routers import DefaultRouter

# Create a router and register our viewset with it.
router = DefaultRouter()
router.register(r'articles', ArticleViewSet, basename='article')
router.register(r'category', categoryViewSet, basename='category')

urlpatterns = [
    path('', include(router.urls)),  # Include the router's URLs
]
