'''from .views import *
from rest_framework import routers
from django.urls import path, include

router = routers.SimpleRouter()
router.register(r'?', ?ViewSet, basename='?')

urlpatterns = [
    path('', include(router.urls)),
    path('', ?ListAPIView.as_view(), name='?_list'),
    path('<int:pk>/', ?DetailAPIView.as_view(), name='?_detail'),
    path('?/create/', ?CreateAPIView.as_view(), name='?_create'),
    path('?/create/<int:pk>', ?EditAPIView.as_view(), name='?_edit'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', CustomLoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
]'''
'''2.Terminal
djangorestframework-simplejwt==5.3.1'''