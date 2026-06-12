from django.contrib import admin
from .models import Book


# Bookモデルの管理画面をカスタマイズするクラス
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'publication_date')

admin.site.register(Book, BookAdmin)
