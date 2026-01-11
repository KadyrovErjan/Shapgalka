'''1.Terminal
pip install django-filter

2.installed apps
'django_filters'

3.Settings
REST_FRAMEWORK = {
    'DEFAULT_FILTER_BACKENDS': ['django_filters.rest_framework.DjangoFilterBackend']
}

4.filters.py

from django_filters import FilterSet
from .models import  Property


class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'region': ['exact'],
            'city': ['exact'],
            'district': ['exact'],
            'area': ['gt', 'lt'],
            'price': ['gt', 'lt'],
            'condition': ['exact'],
            'document': ['exact']
        }
'''
'''5.import views
from .filters import PropertyFilter
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter


6.class 
filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_class = PropertyFilter
    search_fields = ['title']
    ordering_fields = ['area', 'price']
'''

