from django.views.generic import ListView
from . import models

# =============================================================================
# ToDo一覧表示用のビュー：継承元はListView
# =============================================================================
class TodoListView(ListView):
    model = models.Todo
    template_name = 'todoapp/todo_list.html'
    context_object_name = 'todos'