from django.contrib import admin
from django.urls import path
from game import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.index, name='index'),
    path('lanjut/', views.lanjut, name='lanjut'),
    path('reset/', views.reset_skor, name='reset_skor'),
]
