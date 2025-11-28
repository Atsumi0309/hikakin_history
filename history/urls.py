from django.urls import path
from . import views

urlpatterns = [
    # トップページ（年表）
    path('', views.index, name='index'),
    # お問い合わせ
    path('contact/', views.contact, name='contact'),
    # プロフィール
    path('profile/', views.profile, name='profile'),
    # 【追加】チャンネル一覧（リンク集）
    path('links/', views.links, name='links'),
]