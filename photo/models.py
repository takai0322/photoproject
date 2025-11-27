from django.db import models
from accounts.models import CustomUser

# 今回はphotoアプリが使用するデータベースとして
# 「カテゴリ用」「投稿データ用」の2つのテーブルを用意する

class Category(models.Model):
    title = models.CharField(
        verbose_name='カテゴリ', # 管理サイト上で表示する日本語名
        max_length=20 # 最大文字数は20文字
        )
    
    def __str__(self):
        return self.title # 管理サイト上での、このテーブル名の表示用

class PhotoPost(models.Model):
    user = models.ForeignKey(
        CustomUser,
        verbose_name='ユーザー',
        # CASCADEとは「連鎖的」ということ
        # 投稿を削除した際に、関連する情報（タイトルとかコメントとか）も一緒に消す
        on_delete = models.CASCADE
    )

    category = models.ForeignKey(
        Category,
        verbose_name = 'カテゴリ',
        # PROTECTとは「保護」のこと
        # カテゴリは削除してはいけないので保護する
        on_delete = models.PROTECT
    )

    # 件名のフィールド
    title = models.CharField(
        verbose_name='タイトル',
        max_length=200
    )

    # コメントのフィールド
    comment = models.TextField(
        verbose_name='コメント'
    )

    # 画像1のフィールド（アップロード必須）
    image1 = models.ImageField(
        verbose_name='イメージ1',
        upload_to='photos'
    )

    # 画像2のフィールド(こちらは空欄でもよい)
    image2 = models.ImageField(
        verbose_name='イメージ2',
        upload_to='photos',
        blank=True,
        null=True
    )

    # 投稿日時のフィールド
    posted_at = models.DateTimeField(
        verbose_name='投稿日時',
        auto_now_add=True # 投稿日時は自動追加する設定
    )

    # 管理サイト上でのテーブル名表示用関数
    def __str__(self):
        return self.title