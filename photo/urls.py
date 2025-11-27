from django.urls import path
from . import views

# URLの逆引きに使うアプリ名
app_name = 'photo'

# 各view（ピコ太郎）へ向かうためのpath（経路）を作る
urlpatterns = [
    path('',
         views.IndexView.as_view(),
         name='index'
         ),
    path('post/',
         views.CreatePhotoView.as_view(),
         name='post'),
    path('post_done/',
         views.PostSuccessView.as_view(),
         name='post_done'),
    
    # 修正: `category_id` としてURLパラメータを指定
    path('category/<int:pk>/', views.CategoryView.as_view(), name='photos_cat'),

    # 修正: URLの閉じ括弧を追加
    path('user_list/<int:user>/',
         views.UserView.as_view(),
         name='user_list'),
    
    # 修正: URLに末尾のスラッシュ `/` を追加
    path('photo-detail/<int:pk>/',
         views.DetailView.as_view(),
         name='photo_detail'),
    path('mypage/',
         views.MypageView.as_view(),
         name = 'mypage'),
    path('photo/<int:pk>/delete/',
         views.PhotoDeleteView.as_view(),
         name = 'photo_delete'
         ),
]