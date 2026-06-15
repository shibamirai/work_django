from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.utils.timezone import localtime
from django.urls import reverse_lazy
from . import models

# =============================================================================
# ToDo一覧表示用のビュー：継承元はListView
# =============================================================================
class TodoListView(ListView):
    model = models.Todo
    template_name = 'todoapp/todo_list.html'
    context_object_name = 'todos'

# =============================================================================
# ToDo詳細表示用のビュー：継承元はDetailView
# =============================================================================
class TodoDetailView(DetailView):
    model = models.Todo
    template_name = 'todoapp/todo_detail.html'
    context_object_name = 'todo'

# =============================================================================
# ToDo作成用のビュー：継承元はCreateView
# =============================================================================
class TodoCreateView(CreateView):
    model = models.Todo
    template_name = 'todoapp/todo_create.html'
    fields = ['title', 'memo', 'completed']
    success_url = reverse_lazy('todo_list')

# ============================================================
# ToDo更新用のビュー：継承元はUpdateView
# ============================================================
class TodoUpdateView(UpdateView):
    # 使用するモデルを指定（Todoモデル）
    model = models.Todo
    # 使用するテンプレートファイルを指定
    template_name = 'todoapp/todo_update.html'
    # フォームで使用するフィールドを指定
    fields = ['title', 'memo', 'completed']
    # 更新成功時のリダイレクト先を指定
    success_url = reverse_lazy('todo_list')

    # フォームのバリデーション（入力チェック）が成功した後に呼ばれるメソッド
    def form_valid(self, form):
        # フォームのデータを保存し、Todoインスタンスを取得
        todo = form.save()
        # ターミナルに更新情報を記録（タイトルと更新時刻）
        print(f"タイトル：'{todo.title}' 更新時間：{localtime(todo.updated)}")
        # 親クラスのform_validを実行し、処理を続行
        return super().form_valid(form)

# ============================================================
# ToDo削除用のビュー：継承元はDeleteView
# ============================================================
class TodoDeleteView(DeleteView):
    # 使用するモデルを指定（Todoモデル）
    model = models.Todo
    # 使用するテンプレートファイルを指定
    template_name = 'todoapp/todo_confirm_delete.html'
    # 削除成功時のリダイレクト先を指定
    success_url = reverse_lazy('todo_list')
