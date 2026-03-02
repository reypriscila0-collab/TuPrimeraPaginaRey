# mi_blog/urls.py
from django.contrib import admin
from django.urls import path, include  # include es clave para apps

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),  
]
