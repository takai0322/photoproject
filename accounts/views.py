from django.shortcuts import render
from django.views.generic import CreateView, TemplateView
from .forms import CustomUserCreationForm
from django.urls import reverse_lazy

# サインアップページのビュー
class SignUpView(CreateView):
    # 使うフォーム定義
    form_class = CustomUserCreationForm
    # 使うテンプレートHTML
    template_name = 'signup.html'
    # 登録完了後に飛ばすページ
    success_url = reverse_lazy('accounts:signup_success')

    def form_valid(self, form):
        # フォームから取得したデータを
        user = form.save()
        # 各インスタンスの持ち物にする
        self.object = user
        # おまじない（本来のform_validの動きを完了させないとエラーになる）
        return super().form_valid(form)


# サインアップ完了ページのビュー
class SignUpSuccessView(TemplateView):
    # 完了ページにはお礼の一言だけあれば十分なので
    # TemplateViewでHTML1枚表示するだけで完成
    template_name = 'signup_success.html'