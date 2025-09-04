from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Post, Article, Category
from django.http import JsonResponse
from django.db.models import Q


# ----------------- Bosh sahifa (faqat yangiliklar) -----------------
def home(request, category=None):
    posts = Post.objects.all()
    featured = Post.objects.filter(is_featured=True).first()

    if category:  # agar kategoriya tanlansa
        filtered = posts.filter(category=category)
        context = {
            "featured": featured,
            "latest": filtered[:12],
            "sections": None,
            "current_category": category,
        }
    else:  # umumiy bosh sahifa
        sections = {
            "O‘zbekiston": posts.filter(category=Category.UZB)[:6],
            "Jahon": posts.filter(category=Category.WORLD)[:6],
            "Iqtisodiyot": posts.filter(category=Category.ECON)[:6],
            "Sport": posts.filter(category=Category.SPORT)[:6],
            "Fan-texnika": posts.filter(category=Category.TECH)[:6],
        }
        context = {
            "featured": featured,
            "latest": posts[:12],
            "sections": sections,
            "current_category": None,
        }

    return render(request, "home.html", context)


# ----------------- Yangilik detail -----------------
def post_detail(request, slug):
    post = get_object_or_404(Post, slug=slug)
    related = Post.objects.filter(category=post.category).exclude(pk=post.pk)[:6]
    return render(request, "detail.html", {"post": post, "related": related})


# ----------------- Maqolalar list sahifa -----------------
def article_list(request):
    articles = Article.objects.all()
    return render(request, "article_list.html", {"articles": articles})


# ----------------- Maqola detail sahifa -----------------
def article_detail(request, slug):
    article = get_object_or_404(Article, slug=slug)
    related = Article.objects.exclude(pk=article.pk)[:6]  # maqolalarda category doim "maqola"
    return render(request, "article_detail.html", {"article": article, "related": related})


# ----------------- AJAX orqali ko‘rishlar sonini oshirish -----------------
@require_POST
def increment_view(request, model_name, pk):
    if model_name == "post":
        obj = get_object_or_404(Post, pk=pk)
    elif model_name == "article":
        obj = get_object_or_404(Article, pk=pk)
    else:
        return JsonResponse({"error": "Invalid model"}, status=400)

    obj.views = obj.views + 1
    obj.save(update_fields=["views"])
    return JsonResponse({"views": obj.views})


# ----------------- Faqat yangiliklar uchun kategoriya sahifa -----------------
def category_view(request, category):
    posts = Post.objects.filter(category=category)
    return render(request, "home.html", {
        "featured": posts.first() if posts else None,
        "latest": posts[:12],
        "sections": {category: posts},
        "current_category": category,
    })


def ajax_search_posts(request):
    query = request.GET.get('q', '')
    if query:
        results = Post.objects.filter(title__icontains=query)[:10]
        data = [{"title": post.title, "url": post.get_absolute_url()} for post in results]
    else:
        data = []
    return JsonResponse({"results": data})
def search_page(request):
    query = request.GET.get('q', '')
    results = []
    if query:
        results = Post.objects.filter(title__icontains=query)[:20]  # yoki Article, sizga qarab
    return render(request, 'search_results.html', {'results': results, 'query': query})
