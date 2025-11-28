from django.contrib import admin
# さっき作ったEventモデルを読み込む
from .models import Event

# 管理画面に登録する
admin.site.register(Event)