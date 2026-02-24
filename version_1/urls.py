"""
URL configuration for version_1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from django.urls import path
from books import views as books_views
from cart import views as cart_views
from accounts import views as accounts_views

urlpatterns = [
    # Admin 
    path('admin/', admin.site.urls),

    # Accounts
    path('accounts/register/', accounts_views.register, name='register'),
    path('accounts/login/', accounts_views.user_login, name='login'),
    path('accounts/logout/', accounts_views.user_logout, name='logout'),
    
    # Books
    path('', books_views.book_list, name='home'),
    path('books/', books_views.book_list, name='book_list'),
    path('books/<int:pk>/', books_views.book_detail, name='book_detail'),
    path('books/<int:book_id>/add-to-cart/', books_views.add_to_cart, name='add_to_cart'),
    path('books/add/', books_views.add_book, name='add_book'),
    
    # Cart
    path('cart/', cart_views.cart_detail, name='cart_detail'),
    path('cart/update/<int:item_id>/', cart_views.update_cart_item, name='update_cart_item'),
    path('cart/remove/<int:item_id>/', cart_views.remove_from_cart, name='remove_from_cart'),
]