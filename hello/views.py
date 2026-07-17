from django.shortcuts import render
from django.http import HttpResponse
from .models import Article
from django.views import generic

# def index(request):
#     articles = Article.objects.all()
#     # article = Article.objects.get(content='Java')
#     context = {
#         'articles': articles,
#     }
#     return render(request,'hello/index.html',context)

class IndexView(generic.ListView):
    model = Article
    template_name = "hello/index.html"