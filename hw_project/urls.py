from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    # Виправлено: urls замість status
    path('admin/', admin.site.urls), 
    
    # Підключення твоїх додатків
    path('', include('quotes.urls')),
    path('users/', include('users.urls')),
]