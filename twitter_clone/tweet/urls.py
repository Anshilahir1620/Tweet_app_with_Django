from django.urls import path

from . import views
urlpatterns = [
    path('', views.Tweet_list , name ='Tweet_list'),
    path('create/', views.tweet_create , name ='tweet_create'),
    path('<int:tweet_id>/edit/', views.tweet_edit , name ='tweet_edit'),
    path('<int:tweet_id>/delete/', views.tweet_deleted , name ='tweet_deleted'),
    path('register/', views.registration , name ='register'),
] 