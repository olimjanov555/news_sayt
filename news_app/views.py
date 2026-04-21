from django.shortcuts import render
from django.template.base import TextNode

from news_app.models import News, Category


def news_list_view(request):
    news_list = News.published.all()
    texno_news_list = News.published.filter(category__name='Texnalogiya')[:5]


    context = {
        'news_list': news_list,
        'texno_news_list': texno_news_list,
    }


    return render(request, 'index.html', context)

def news_detail_view(request, news_id):
    news= News.published.get(id=news_id)

    context = {
        'news': news
    }
    return render(request, 'single_page.html', context)

# def news_detail():
#     return None
def texno_news_view(request, category_name):
    category = Category.objects.get(name=category_name)
    news_list = News.published.filter(category__name=category__name'Texnalogiya')

    context = {
        'news_list': news_list,
        # 'category': category,
    }

    return render(request, 'texno_news.html', context)