from django.contrib import admin
from .models import Category, Post


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("category_name", "created_at")
    search_fields = ("category_name",)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "category", "is_featured", "status", "created_at")
    list_filter = ("status", "category", "is_featured", "created_at")
    search_fields = ("title", "description", "content")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("-created_at",)