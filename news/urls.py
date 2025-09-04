from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("post/<slug:slug>/", views.post_detail, name="post_detail"),
    path("category/<str:category>/", views.category_view, name="category"),
    path("increment-view/<str:model_name>/<int:pk>/", views.increment_view, name="increment_view"),
    path("article/", views.article_list, name="article_list"),
    path("article/<slug:slug>/", views.article_detail, name="article_detail"),
    path('ajax/search-posts/', views.ajax_search_posts, name='ajax_search_posts'),

    path('qidiruv/', views.search_page, name='search_page'),


]
