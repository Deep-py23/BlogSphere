from django.shortcuts import render, get_object_or_404
from . models import Category, Post


def home(request):
    posts = Post.objects.all()
    categories = Category.objects.all()
    featured_posts = Post.objects.filter(is_featured=True)
    context = {
        'posts':posts,
        'categories': categories,
        'featured_posts': featured_posts
    }
    return render(request, 'blog/home.html', context)


def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    return render(request, 'blog/detail.html', {'post':post})
