# Импорт функций для рендеринга, перенаправления и поиска объектов
from django.shortcuts import render, redirect, get_object_or_404
# Импорт декоратора для проверки авторизации
from django.contrib.auth.decorators import login_required
# Импорт функции для автоматического входа после регистрации
from django.contrib.auth import login
# Импорт моделей
from .models import Book, ReadingLog, Quote
# Импорт форм
from .forms import BookForm, ReadingLogForm, QuoteForm, UserRegisterForm

# Регистрация
def register(request):
    if request.method == 'POST':
        # Создание формы с данными
        form = UserRegisterForm(request.POST)
        # Проверка корректности данных
        if form.is_valid():
            # Сохранение нового пользователя
            user = form.save()
            # Вход после регистрации
            login(request, user)
            # Перенаправление на главную страницу
            return redirect('book_list')
    # Если пользователь не заполнил форму, то создаётся пустая форма
    else:
        form = UserRegisterForm()
    # Возвращается шаблон с формой регистрации
    return render(request, 'tracker/registration.html', {'form': form})

# Главная страница (список книг)
@login_required
def book_list(request):
    # Фильтрация по текущему пользователю
    books = Book.objects.filter(owner=request.user)
    # Передача списка книг в шаблон
    return render(request, 'tracker/book_list.html', {'books': books})

# Добавление новой книги
@login_required
def add_book(request):
    # Если пользователь отправил форму
    if request.method == 'POST':
        # Создаётся форма с данными из запроса
        form = BookForm(request.POST)
        # Проверка корректности данных
        if form.is_valid():
            # Создаётся объект книги
            book = form.save(commit=False)
            # Текущий пользователь назначается владельцем
            book.owner = request.user
            # Книги сохраняется в БД
            book.save()
            # Перенаправление на главную страницу
            return redirect('book_list')
    # Если пользователь не отправил форму
    else:
        form = BookForm()
    # Возвращается шаблон с формой
    return render(request, 'tracker/add_book.html', {'form': form})

# Страница книги
@login_required
def book_detail(request, pk):
    # Проверка, что книга принадлежит текущему пользователю
    book = get_object_or_404(Book, pk=pk, owner=request.user)

    # Пустые формы
    reading_form = ReadingLogForm() # Запись о чтении
    quote_form = QuoteForm()        # Цитата

    # Если пользователь отправил форму
    if request.method == 'POST':
        # Если форма для записи о чтении
        if 'add_reading' in request.POST:
            # Создание формы с данными пользователя
            reading_form = ReadingLogForm(request.POST)
            # Проверка корректности данных и сохранение
            if reading_form.is_valid():
                log = reading_form.save(commit=False)
                log.book = book
                log.save()
                # Смена статуса
                if book.status == 'want_to_read':
                    book.status = 'reading'
                    book.save()
                # Перенаправление на страницу книги
                return redirect('book_detail', pk=book.pk)
        # Если форма для цитаты
        elif 'add_quote' in request.POST:
            # Создание формы с данными пользователя
            quote_form = QuoteForm(request.POST)
            # Проверка корректности данных и сохранение
            if quote_form.is_valid():
                quote = quote_form.save(commit=False)
                quote.book = book
                quote.save()
                # Перенаправление на страницу книги
                return redirect('book_detail', pk=book.pk)

    # Получение истории чтения и списка цитат
    reading_logs = book.readinglog_set.all().order_by('-date')
    quotes = book.quote_set.all()

    # Передача данных в шаблон
    context = {
        'book': book,
        'reading_form': reading_form,
        'quote_form': quote_form,
        'reading_logs': reading_logs,
        'quotes': quotes
    }
    return render(request, 'tracker/book_detail.html', context)

# Редактирование книги
@login_required
def edit_book(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)

    if request.method == 'POST':
        # Обновление существующей книги
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect('book_detail', pk=book.pk)
    else:
        # Заполняем форму текущими данными книги
        form = BookForm(instance=book)

    return render(request, 'tracker/add_book.html', {'form': form})

# Удаление книги
@login_required
def delete_book(request, pk):
    book = get_object_or_404(Book, pk=pk, owner=request.user)

    # Если пользователь подтвердил удаление, то книга удаляется
    if request.method == 'POST':
        book.delete()
        return redirect('book_list')
    # Если это GET-запрос, показываем страницу подтверждения
    return render(request, 'tracker/delete_book.html', {'book': book})

# Редактирование записи о чтении
@login_required
def edit_reading_log(request, pk):
    # Поиск записи с проверкой, что она принадлежит книге текущего пользователя
    log = get_object_or_404(ReadingLog, pk=pk, book__owner=request.user)

    if request.method == 'POST':
        # Обновление существующей записи
        form = ReadingLogForm(request.POST, instance=log)
        if form.is_valid():
            form.save()
            return redirect('book_detail', pk=log.book.pk)
    else:
        # Заполняем форму текущими данными
        form = ReadingLogForm(instance=log)
    return render(request, 'tracker/edit_reading_log.html', {'form': form, 'log': log})

# Удаление записи о чтении
@login_required
def delete_reading_log(request, pk):
    # Поиск записи с проверкой, что она принадлежит книге текущего пользователя
    log = get_object_or_404(ReadingLog, pk=pk, book__owner=request.user)
    # Сохранение ID книги
    book_pk = log.book.pk
    # Удаление
    if request.method == 'POST':
        log.delete()
    # Возвращение на страницу книги
    return redirect('book_detail', pk=book_pk)

# Редактирование цитаты
@login_required
def edit_quote(request, pk):
    quote = get_object_or_404(Quote, pk=pk, book__owner=request.user)
    if request.method == 'POST':
        form = QuoteForm(request.POST, instance=quote)
        if form.is_valid():
            form.save()
            return redirect('book_detail', pk=quote.book.pk)
    else:
        form = QuoteForm(instance=quote)
    return render(request, 'tracker/edit_quote.html', {'form': form, 'quote': quote})

# Удаление цитаты
@login_required
def delete_quote(request, pk):
    quote = get_object_or_404(Quote, pk=pk, book__owner=request.user)
    book_pk = quote.book.pk
    if request.method == 'POST':
        quote.delete()
    return redirect('book_detail', pk=book_pk)