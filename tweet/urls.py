from. import views
from django.contrib.auth import views as auth_views
from django.urls import path, include
urlpatterns = [
    path('', views.tweet_list, name='tweet_list'),
    path('create/', views.tweet_create, name='tweet_create'),
    path('<int:tweet_id>/edit/', views.tweet_edit, name='tweet_edit'),
    path('<int:tweet_id>/delete/', views.tweet_delete, name='tweet_delete'),
    path('register/', views.register, name='register'),
    path('login/', views.user_login, name='login'),
    path(
        'logout/',
        auth_views.LogoutView.as_view(
            next_page='/tweet_list/'  # redirect after logout
        ),
        name='logout'
    ),
    path('categories/', views.categories, name='categories'),
    path('tweet/search/', views.search_weet, name='search_weet'),
    path('<int:tweet_id>/tweet_preview/', views.tweet_read, name='tweet_read'),
    path('tweet/category/<str:category_name>/', views.tweet_category_filter, name='tweet_category_filter'),
    path('user/<int:user_id>/', views.user_profile, name='user_profile'),
    path('update-profile/', views.update_profile, name='update_profile'),
    path('<int:tweet_id>/tweet_read/', views.tweet_detail, name='tweet_detail'),

]
