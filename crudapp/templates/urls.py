from django.contrib import admin
from . import views
urlpatterns = [
    path('', views.item_list,'item_list'),
    path('create/', views.item_create, 'item_create'),
    path('update/<int:item_id>/',views.item_update, 'item_update'),
    path('delete/<int:item_id>/',views.item_delete, 'item_delete'),
]