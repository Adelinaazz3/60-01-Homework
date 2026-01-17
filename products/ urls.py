from django.urls import path
from . import views 


urlpattrens=[
    path('products/', views.product_list),
    path('date_and_taime/', views.date_and_time),
    path('Adelina/', views.my_biography),
]