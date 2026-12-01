from django.shortcuts import render
from django.db.models import Prefetch
from articles.models import Article, Scope

def articles_list(request):
    template = 'articles/news.html'

    object_list = Article.objects.order_by('-published_at').prefetch_related(Prefetch('scopes', queryset=Scope.objects.select_related('tag')))

    context = {
        'object_list': object_list
    }

    return render(request, template, context)