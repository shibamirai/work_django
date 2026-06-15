from django.views.generic import ListView, DetailView, CreateView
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
