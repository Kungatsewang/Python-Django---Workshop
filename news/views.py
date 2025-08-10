from django.shortcuts import render, redirect
from .models import Article
from django.views.generic import ListView, TemplateView
from rest_framework import serializers
from rest_framework import viewsets
from .models import Category
from django.utils.decorators import method_decorator
from django.contrib.auth.decorators import login_required
from .forms import *
from django.utils.text import slugify
import datetime
from .filters import *
from django.core.paginator import Paginator
from .task import send_article_mail
from django.contrib import messages

def home(request):
    articles = Article.objects.filter(status='published').order_by('-published_at')
    return render(request, 'home.html', {'articles':articles})

from django.contrib.auth.models import User

def dashboard(request):
    total_articles = Article.objects.count()
    total_categories = Category.objects.count()
    total_users = User.objects.count()
    latest_articles = Article.objects.order_by('-published_at')[:5]
    return render(request, 'dashboard.html', {
        'total_articles': total_articles,
        'total_categories': total_categories,
        'total_users': total_users,
        'latest_articles': latest_articles,
    })

@login_required
def base(request):
    return render(request, 'base.html')

class ArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = Article
        fields = '__all__'
        
class ArticleViewSet(viewsets.ModelViewSet):
    queryset = Article.objects.all()
    serializer_class = ArticleSerializer

class ArticleListView(ListView):
    model = Article
    template_name = 'article_list.html'
    context_object_name = 'articles'
    paginate_by = 5  # Number of articles per page


def get_queryset(self):
     queryset = Article.objects.filter(status='published').order_by('-published_at')
     
     #filter
     self.filterset = ArticleFilter(self.request.GET, queryset=queryset)
     return self.filterset.qs
    
def get_context_data(self, **kwargs):
    context = super().get_context_data(**kwargs)
    
    context['filterset'] = self.filterset
    return context
    
class CategoryViewDashboard(ListView):
    model = Category
    template_name = 'category_list.html'
    context_object_name = 'category'
    paginate_by = 5  # Number of categories per page
    
    def get_queryset(self):
        return Category.objects.all().order_by('name')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['article_filter'] = ArticleFilter(self.request.GET, queryset=self.get_queryset())
        return context


# create a api for category articles
    # filter articles by category
    
    
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        
class categoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer
    

    
    def get_queryset(self):
        return Article.objects.filter(status='published').order_by('-published_at')
    
    # serialize the articles for API response --> django objects (model) convert into JSON format
# Create your views here.
class ArticleAJAXView(TemplateView):
    template_name = 'article_AJAX.html'
@login_required
def create_article(request):
    if request.method == 'POST':
        form = ArticleForm(request.POST, request.FILES)
        if form.is_valid():
            article=form.save(commit=False)
            article.author = request.user
            if not article.slug:
                article.slug = slugify(article.title)
            if article.status == 'published'and not article.published_at:
                article.published_at = datetime.datetime.now()
            article.save()
            form.save_m2m()  # Save many-to-many relationships (like tags)
            send_article_mail.delay(article.title, article.slug)  # Call the Celery task
            
            messages.success(request, 'Article created successfully!')
            # Redirect to the dashboard or article list after successful creation
            return redirect('dashboard')
    else:
        form = ArticleForm()
    return render(request, 'create_article.html', {'form': form})

@login_required
def create_category(request):
    if request.method == 'POST':
        form = CategoryForm(request.POST)
        if form.is_valid():
            category = form.save(commit=False)
            if not category.slug:
                category.slug = slugify(category.name)
            category.save()
            form.save_m2m()
            return redirect('dashboard')
        else:
            form = CategoryForm()
    return render(request, 'create_category.html', {'form': form})


#article detail view
# def article_detail(request, slug):
#     try:
#         article = Article.objects.get(slug=slug, status='published')
#     except Article.DoesNotExist:
#         return render(request, '404.html', status=404)
    
#     return render(request, 'article_detail.html', {'article': article})