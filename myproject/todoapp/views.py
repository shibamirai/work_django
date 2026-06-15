from django.views.generic import ListView, DetailView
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
