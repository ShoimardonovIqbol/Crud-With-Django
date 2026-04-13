from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    
    # Category
    path('category/', views.category_list, name='category_list'),
    path('category/<int:pk>/', views.category_detail, name='category_detail'),
    path('category/create/', views.category_create, name='category_create'),
    path('category/<int:pk>/update/', views.category_update, name='category_update'),
    path('category/<int:pk>/delete/', views.category_delete, name='category_delete'),

    # Author
    path('author/', views.author_list, name='author_list'),
    path('author/<int:pk>/', views.author_detail, name='author_detail'),
    path('author/create/', views.author_create, name='author_create'),
    path('author/<int:pk>/update/', views.author_update, name='author_update'),
    path('author/<int:pk>/delete/', views.author_delete, name='author_delete'),

    # Publisher
    path('publisher/', views.publisher_list, name='publisher_list'),
    path('publisher/<int:pk>/', views.publisher_detail, name='publisher_detail'),
    path('publisher/create/', views.publisher_create, name='publisher_create'),
    path('publisher/<int:pk>/update/', views.publisher_update, name='publisher_update'),
    path('publisher/<int:pk>/delete/', views.publisher_delete, name='publisher_delete'),

    # Book
    path('book/', views.book_list, name='book_list'),
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    path('book/create/', views.book_create, name='book_create'),
    path('book/<int:pk>/update/', views.book_update, name='book_update'),
    path('book/<int:pk>/delete/', views.book_delete, name='book_delete'),
]
