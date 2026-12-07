# Импорт инструментов для работы с базой данных
from django.db import models
# Импорт встроенной модели пользователя
from django.contrib.auth.models import User

# Модель книги
class Book(models.Model):
    # Список возможных статусов
    STATUS_CHOICES = [
        ('want_to_read', 'Хочу прочитать'),
        ('reading', 'Читаю'),
        ('finished', 'Прочитано'),
    ]

    # Внешний ключ, привязка книги к пользователю
    owner = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Владелец")
    # Поля таблицы
    title = models.CharField(max_length=200, verbose_name="Название книги")
    author = models.CharField(max_length=100, verbose_name="Автор")
    total_pages = models.IntegerField(verbose_name="Всего страниц")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='want_to_read',
        verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    # Строковое представление объектов в админке
    def __str__(self):
        return self.title

    # Вычисление процента прочитанного
    def get_progress_percent(self):
        read_pages = sum(log.pages_read for log in self.readinglog_set.all())
        if self.total_pages > 0:
            percent = (read_pages / self.total_pages) * 100
            return min(round(percent), 100)
        return 0

    # Настройки отображения модели в админке
    class Meta:
        verbose_name = "Книга"
        verbose_name_plural = "Книги"

# Модель записи о чтении
class ReadingLog(models.Model):
    # Внешний ключ, связь с книгой
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книга")
    # Поля таблицы
    pages_read = models.IntegerField(verbose_name="Прочитано страниц")
    date = models.DateTimeField(auto_now_add=True, verbose_name="Дата записи")

    # Строковое представление объектов в админке
    def __str__(self):
        return f"{self.book.title} - {self.pages_read} стр."
    # Настройки отображения модели в админке
    class Meta:
        verbose_name = "Запись о чтении"
        verbose_name_plural = "Записи о чтении"

# Модель цитаты
class Quote(models.Model):
    # Внешний ключ, связь с книгой
    book = models.ForeignKey(Book, on_delete=models.CASCADE, verbose_name="Книга")
    # Поля таблицы
    text = models.TextField(verbose_name="Текст цитаты")
    page_number = models.IntegerField(verbose_name="Номер страницы")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата добавления")

    # Строковое представление объектов в админке
    def __str__(self):
        return f"Цитата из {self.book.title}"
    # Настройки отображения модели в админке
    class Meta:
        verbose_name = "Цитата"
        verbose_name_plural = "Цитаты"