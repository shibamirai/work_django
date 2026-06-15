from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.utils.timezone import localtime
from django.urls import reverse_lazy
from django.contrib.messages.views import SuccessMessageMixin
from . import models
from .forms import TodoForm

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
class TodoCreateView(SuccessMessageMixin, CreateView):
    model = models.Todo
    template_name = 'todoapp/todo_create.html'
    form_class = TodoForm
    success_url = reverse_lazy('todo_list')
    success_message = 'ToDoが「登録」されました。'

# ============================================================
# ToDo更新用のビュー：継承元はUpdateView
# ============================================================
class TodoUpdateView(SuccessMessageMixin, UpdateView):
    # 使用するモデルを指定（Todoモデル）
    model = models.Todo
    # 使用するテンプレートファイルを指定
    template_name = 'todoapp/todo_update.html'
    # TodoFormを使用するように変更
    form_class = TodoForm
    # 更新成功時のリダイレクト先を指定
    success_url = reverse_lazy('todo_list')
    success_message = 'ToDoが「更新」されました。'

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
class TodoDeleteView(SuccessMessageMixin, DeleteView):
    # 使用するモデルを指定（Todoモデル）
    model = models.Todo
    # 使用するテンプレートファイルを指定
    template_name = 'todoapp/todo_confirm_delete.html'
    # 削除成功時のリダイレクト先を指定
    success_url = reverse_lazy('todo_list')
    success_message = 'ToDoが「削除」されました。'
