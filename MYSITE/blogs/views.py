from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
posts = [
    {
        "author": "John Doe",
        "title": "First Post",
        "content": "This is the content of the first post."
    },
    {
        "author": "William Smith",
        "title": "Second Post",
        "content": "This is the content of the second post."
    },
    {
        "author": "Emily Davis",
        "title": "Third Post",
        "content": "This is the content of the third post."
    }
]

def home(request):
    content= {
        "posts": posts
    }
    return render(request, "blogs/home.html", content)

def about(request):
    return render(request, "blogs/about.html")  