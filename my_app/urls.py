from django.urls import path
from  .views import home
from .views import category_list

urlpatterns = [
    path('',home,name='home' ),
    path('category_list/', category_list, name='category_list'),
    # path('new/', category_create, name='category_create'),
    # path('edit/<int:pk>/', category_update, name='category_update'),
    # path('delete/<int:pk>/', category_delete, name='category_delete'),
]