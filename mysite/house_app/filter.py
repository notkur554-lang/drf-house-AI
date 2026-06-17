from django_filters.rest_framework import FilterSet
from .models import Property


class PropertyFilter(FilterSet):
    class Meta:
        model = Property
        fields = {
            'region': ['exact'],
            'property_type': ['exact'],
            'price': ['gt', 'lt'],
            'address': ['exact'],
        }



