from django import forms
from .models import Todo

class TodoForm(forms.ModelForm):
    # 設定情報を定義するための内部クラス
    class Meta:
        # 使用するモデルをTodoに設定
        model = Todo
        # 表示するフィールドを指定
        fields = ['title', 'memo', 'completed']
        # フィールドのラベルをカスタマイズ
        labels = {
            'title': 'タスク名',
            'memo': '詳細メモ',
            'completed': '完了済み',
        }
        