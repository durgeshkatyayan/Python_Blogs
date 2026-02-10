from django.http import HttpResponse
from django.shortcuts import render
from blogs.models import Category, Blog


def home(request):
    # return HttpResponse("<h2>Hello World</h2>")
    # categories = Category.objects.all()
    feature = Blog.objects.filter(is_featured=True).order_by("updated_at")
    posts = Blog.objects.filter(is_featured=False, status="1")
    # print(posts)

    context = {
        # "categories": categories, 
               "feature": feature, "posts": posts}
    # print(categories)
    return render(request, "./home.html", context)
