# Импорт админки
from django.contrib import admin
# Импорт функций для создания маршрутов и подключения других urls
from django.urls import path, include
# Импорт встроенных views для входа и выхода
from django.contrib.auth import views as auth_views

# Список маршрутов
urlpatterns = [
    # Админка
    path('admin/', admin.site.urls),
    # Подключение маршрутов из tracker
    path('', include('tracker.urls')),
    # Страница входа
    path('login/', auth_views.LoginView.as_view(template_name='tracker/login.html'), name='login'),
    # Страница выхода
    path('logout/', auth_views.LogoutView.as_view(next_page='login'), name='logout'),
]