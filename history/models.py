from django.db import models
from datetime import date

class Event(models.Model):
    title = models.CharField(max_length=200, verbose_name="出来事のタイトル")
    date = models.DateField(verbose_name="日付")
    description = models.TextField(verbose_name="詳細説明", blank=True)
    video_url = models.URLField(verbose_name="YouTube動画URL", blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.date} : {self.title}"

    # 当時の年齢を計算する関数
    def get_age(self):
        # ヒカキンの誕生日：1989年4月21日
        born = date(1989, 4, 21)
        # イベントの日付から誕生日を引いて年齢を出す計算式
        return self.date.year - born.year - ((self.date.month, self.date.day) < (born.month, born.day))