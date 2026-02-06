from django.urls import path

from . import views

# ОБОВ'ЯЗКОВО додайте цей рядок, щоб Django знав, як звертатися до цього додатка
app_name = 'quotes' 

urlpatterns = [
    path('', views.main, name='root'),
    path('author/<int:author_id>/', views.author_about, name='author_about'),
]