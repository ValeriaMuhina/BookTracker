# Импорт инструментов для работы с формами
from django import forms
# Импорт формы для регистрации пользователей
from django.contrib.auth.forms import UserCreationForm
# # Импорт встроенной модели пользователя
from django.contrib.auth.models import User
# Импорт моделей для создания форм
from .models import Book, ReadingLog, Quote

# Форма для регистрации нового пользователя
class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email')
    class Meta:
        model = User
        fields = ['username', 'email']

# Форма для добавления и редактирования книги
class BookForm(forms.ModelForm):
    class Meta:
        model = Book
        fields = ['title', 'author', 'total_pages', 'status']

# Форма для добавления записи о чтении
class ReadingLogForm(forms.ModelForm):
    class Meta:
        model = ReadingLog
        fields = ['pages_read']

# Форма для добавления цитаты
class QuoteForm(forms.ModelForm):
    class Meta:
        model = Quote
        fields = ['text', 'page_number']