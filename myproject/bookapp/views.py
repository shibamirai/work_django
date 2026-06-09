from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm


# =============================================================================
# 書籍の一覧表示
# =============================================================================
def book_list(request):
    books = Book.objects.all()
    return render(request, 'bookapp/book_list.html', {'book_list': books})

# =============================================================================
# 書籍の詳細表示
# =============================================================================
def book_detail(request, pk):
    target = get_object_or_404(Book, pk=pk)
    return render(request, 'bookapp/book_detail.html', {'book': target})

# =============================================================================
# 書籍の新規作成
# =============================================================================
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'bookapp/book_form.html', {'form': form, 'title': '書籍登録'})

# =============================================================================
# 書籍の更新
# =============================================================================
def book_update(request, pk):
    target = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, instance=target)
        if form.is_valid():
            form.save()
            return redirect('book_list')
    else:
        form = BookForm(instance=target)
    return render(request, 'bookapp/book_form.html', {'form': form, 'title': '書籍編集'})

# =============================================================================
# 書籍の削除
# =============================================================================
def book_delete(request, pk):
    target = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        target.delete()
        return redirect('book_list')
    return render(request, 'bookapp/book_confirm_delete.html', {'book': target})
