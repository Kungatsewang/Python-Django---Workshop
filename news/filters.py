#news/filter.py

import django_filters
from .models import *


class ArticleFilter(django_filters.FilterSet):
    title= django_filters.CharFilter(lookup_expr='icontains', label='Search by Title')
    category = django_filters.ModelChoiceFilter(queryset=Category.objects.all(), label='Filter by Category')
    
    class Meta:
        model = Article
        fields = ['title', 'category']
    
    
     
    
