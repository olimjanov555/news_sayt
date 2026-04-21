from django.urls import path
from .views import news_list_view, news_detail_view, texno_news_view

urlpatterns = [
    path('', news_list_view, name='news_list'),
    path('news/<int:news_id>/', news_detail_view, name='news_detail'),
    path('news/texno/',texno_news_view, name='texno_news'),
]