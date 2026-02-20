from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='admin-panel'),
    path('add/', views.add_user, name='add_user'),
    path('edit/<int:user_id>/', views.edit_user, name='edit_user'),
    path('delete/<int:user_id>/', views.delete_user, name='delete_user'),
    path('categories/', views.category_list, name='category_list'),
    path('categories/add/', views.add_category, name='add_category'),
    path('categories/edit/<int:category_id>/', views.edit_category, name='edit_category'),
    path('categories/delete/<int:category_id>/', views.delete_category, name='delete_category'),
    path('all-weets/', views.all_weets, name='all_weets'),
    path('all-weet/<int:tweet_id>/important/', views.toggle_important, name='toggle_important'),
    path('edit_weet/<int:tweet_id>/', views.edit_weet, name='edit_weet'),
    path('delete_weet/<int:tweet_id>/', views.delete_weet, name='delete_weet'),
    path('all_users_list/', views.all_users_list, name='all_users_list'),
    path('weet_read_admin/<int:tweet_id>/', views.weet_read_admin, name='weet_read_admin'),
]
