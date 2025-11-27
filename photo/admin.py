from django.contrib import admin
from .models import Category, PhotoPost

# 今回使用するモデルが持つ情報の中で、
# 管理サイト上で表示するのは「ID」と「名前」のみとする

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    list_display_links = ('id', 'title')

class PhotoPostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    list_display_links = ('id', 'title')

# ここで今回の2つのモデルを管理サイトに登録する
admin.site.register(Category, CategoryAdmin)
admin.site.register(PhotoPost, PhotoPostAdmin)
