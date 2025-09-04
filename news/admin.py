from django.contrib import admin
from .models import Post, Article

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "is_featured", "views", "created_at")
    list_filter = ("category", "is_featured", "created_at")
    search_fields = ("title", "body")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("-created_at",)




@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ("title",  "created_at")
    list_filter = ("author", "created_at")
    search_fields = ("title", "summary", "body")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("-created_at",)