from django.urls import path
from . import views

urlpatterns = [
    path('home/', views.home_view, name='home'),
    path('fav_book/',views.fav_book_view, name='fav_book')
]