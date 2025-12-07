from django.urls import path
from . import views

app_name = 'customadmin'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),

    # User Management
    path('users/', views.user_list, name='user_list'),
    path('users/<int:user_id>/edit/', views.user_edit, name='user_edit'),
    path('users/<int:user_id>/delete/', views.user_delete, name='user_delete'),
    path('users/<int:user_id>/toggle_block/', views.user_toggle_block, name='user_toggle_block'),

    # Post Management
    path('posts/', views.post_list, name='post_list'),
    path('posts/<int:post_id>/edit/', views.post_edit, name='post_edit'),
    path('posts/<int:post_id>/delete/', views.post_delete, name='post_delete'),
]
