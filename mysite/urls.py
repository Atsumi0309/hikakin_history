from django.contrib import admin
from django.urls import path, include  #追加

urlpatterns = [
    path('admin/', admin.site.urls),
    # トップページ('')にアクセスが来たら、history.urls を見に行く
    path('', include('history.urls')),
]