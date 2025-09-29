import main.views as views

from django.urls import path

urlpatterns = [
    path('', views.HomeView.as_view(), name='home_page'),
    path('about/', views.AboutView.as_view(), name='about_page'),
    
    path('users/<int:user_id>', views.DetailUser.as_view(), name='user_page'),
    
    path('posts/', views.ListPosts.as_view(), name='posts_page'),
    path('posts/<int:post_id>', views.DetailPost.as_view(), name='details_page'),
    path('posts/<int:post_id>/delete', views.DeletePost.as_view(), name='delete_page'),
    path('posts/<int:post_id>/update', views.UpdatePost.as_view(), name='update_page'),
    path('posts/create', views.CreatePost.as_view(), name='create_page')
]
