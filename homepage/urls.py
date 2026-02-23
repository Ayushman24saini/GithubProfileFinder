from django.urls import path
from . import views

urlpatterns = [
    path('',views.homeView,name='home'),
    path('result/',views.resultView,name='result')
]