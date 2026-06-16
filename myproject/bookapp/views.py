import os
from django.conf import settings
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, permission_required
from .models import Book
from .forms import BookForm


# =============================================================================
# 書籍の一覧表示
# =============================================================================
@login_required
def book_list(request):
    books = Book.objects.all()
    return render(request, 'bookapp/book_list.html', {'book_list': books})

# =============================================================================
# 書籍の詳細表示
# =============================================================================
@login_required
def book_detail(request, pk):
    target = get_object_or_404(Book, pk=pk)
    return render(request, 'bookapp/book_detail.html', {'book': target})

# =============================================================================
# 書籍の新規作成
# =============================================================================
@login_required
@permission_required('bookapp.add_book', raise_exception=True)
def book_create(request):
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, '書籍が正常に登録されました。')
            return redirect('book_list')
    else:
        form = BookForm()
    return render(request, 'bookapp/book_form.html', {'form': form, 'title': '書籍登録'})

# =============================================================================
# 書籍の更新
# =============================================================================
@login_required
@permission_required('bookapp.change_book', raise_exception=True)
def book_update(request, pk):
    target = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        form = BookForm(request.POST, request.FILES, instance=target)
        if 'cover_image-clear' in request.POST:
            # クリアがチェックされている時だけ画像を削除
            cover_image_delete(target)
        if form.is_valid():
            form.save()
            messages.success(request, '書籍が正常に更新されました。')
            return redirect('book_list')
    else:
        form = BookForm(instance=target)
    return render(request, 'bookapp/book_form.html', {'form': form, 'title': '書籍編集'})

# =============================================================================
# 書籍の削除
# =============================================================================
@login_required
@permission_required('bookapp.delete_book', raise_exception=True)
def book_delete(request, pk):
    target = get_object_or_404(Book, pk=pk)
    if request.method == 'POST':
        cover_image_delete(target)
        target.delete()
        messages.success(request, '書籍が正常に削除されました。')
        return redirect('book_list')
    return render(request, 'bookapp/book_confirm_delete.html', {'book': target})

# =============================================================================
# 画像ファイルの削除
# =============================================================================
def cover_image_delete(target):
    if target.cover_image:
        image_path = os.path.join(settings.MEDIA_ROOT, target.cover_image.path)

        if os.path.exists(image_path):
            os.remove(image_path)

# =============================================================================
# Messagesフレームワークのサンプル
# =============================================================================
# メッセージの追加
def add_messages(request):
    messages.success(request, 'これは成功メッセージです。')
    messages.error(request, 'これはエラーメッセージです。')
    messages.info(request, 'これは情報メッセージです。')
    messages.warning(request, 'これは警告メッセージです。')
    messages.debug(request, 'これはデバッグメッセージです。')
    return redirect('display_messages')

# メッセージの表示
def show_display_messages(request):
    return render(request, 'bookapp/show_all_messages.html')
