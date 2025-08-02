from django.shortcuts import render
from .models import BlogPost


# Create your views here.
def blog_list(request):
    posts = BlogPost. objects. all(). order_by('created_at')
    return  render(request, 'blogs/blog_list.html', {'posts': posts})
