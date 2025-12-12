from django.urls import path
from recipes import views

urlpatterns = [
    path('', views.my_view),
    path('home/', views.home)
]
