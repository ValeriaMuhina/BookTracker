# Импорт функции path для создания маршрутов
from django.urls import path
# Импорт функций из views
from . import views

# Список маршрутов
urlpatterns = [
    # Регистрация
    path('register/', views.register, name='register'),
    # Главная страница
    path('', views.book_list, name='book_list'),
    # Добавление новой книги
    path('add/', views.add_book, name='add_book'),
    # Страница книги
    path('book/<int:pk>/', views.book_detail, name='book_detail'),
    # Редактирование книги
    path('book/<int:pk>/edit/', views.edit_book, name='edit_book'),
    # Удаление книги
    path('book/<int:pk>/delete/', views.delete_book, name='delete_book'),
    # Редактирование записи о чтении
    path('log/<int:pk>/edit/', views.edit_reading_log, name='edit_reading_log'),
    # Удаление записи о чтении
    path('log/<int:pk>/delete/', views.delete_reading_log, name='delete_reading_log'),
    # Редактирование цитаты
    path('quote/<int:pk>/edit/', views.edit_quote, name='edit_quote'),
    # Удаление цитаты
    path('quote/<int:pk>/delete/', views.delete_quote, name='delete_quote'),
]