from django.contrib import admin
from .models import Book, ReadingLog, Quote

# Вид книг в списке
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'status', 'total_pages')
    list_filter = ('status',)
    search_fields = ('title', 'author')

# Вид записей о чтении
@admin.register(ReadingLog)
class ReadingLogAdmin(admin.ModelAdmin):
    list_display = ('book', 'pages_read', 'date')

# Вид цитат
@admin.register(Quote)
class QuoteAdmin(admin.ModelAdmin):
    list_display = ('book', 'page_number', 'text')

# Заголовки для админки
admin.site.site_header = "Мой трекер чтения"
admin.site.site_title = "Трекер чтения"
admin.site.index_title = "Панель управления"