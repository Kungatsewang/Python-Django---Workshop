from django.urls import path
from .import views
from .views import*
from django.contrib.auth.views import LoginView, LogoutView
urlpatterns = [
    path('', views.home, name = 'home'),
    path('base/', views.base, name='base'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('articles/', views.ArticleListView.as_view(), name='article_list'),
    path('articles-ajax/', views.ArticleAJAXView.as_view(), name='articleajax'),
    
    path('login/', LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', LogoutView.as_view(template_name='login.html'), name='logout'),
    
    path('dashboard/category/', views.CategoryViewDashboard.as_view(), name='dashboard-category'),
]
