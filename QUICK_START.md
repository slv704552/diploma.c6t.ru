# 🚀 Быстрый старт AI Team Pro

## Проблема решена!

Были исправлены следующие ошибки:
1. ✅ Неправильные импорты в `backend/engine_final.py` и `backend/server.py`
2. ✅ Неправильные пути к статическим файлам и шаблонам
3. ✅ Отсутствующий CSS файл в `templates/index.html`

## Запуск

### Вариант 1: Новый улучшенный скрипт (рекомендуется)
```bash
start.bat
```

### Вариант 2: Оригинальный скрипт
```bash
run.bat
```

## Что должно произойти

1. **OmniRoute** запустится автоматически (если еще не запущен)
2. **Виртуальное окружение** активируется
3. **Веб-сервер** запустится на http://localhost:5000
4. **Браузер** откроется автоматически

## Проверка работы

После запуска проверьте:
- 🌐 Главная страница: http://localhost:5000
- 📊 API статус: http://localhost:5000/api/status
- 📁 Проекты: http://localhost:5000/api/projects

## Если что-то не работает

### OmniRoute не запускается
```bash
omniroute
```
Должен быть доступен на http://localhost:20128/v1

### Сервер выдает ошибку
Проверьте логи в окне "AI Team Pro Server"

### Порт 5000 занят
Измените `WEB_PORT` в `config.py`

## Остановка

Закройте окна:
- "AI Team Pro Server"
- "OmniRoute" (если хотите остановить OmniRoute)

## Технические детали

- **Python**: 3.13.0
- **Flask**: 3.0.0+
- **WebSocket**: Socket.IO 5.3.0+
- **API**: Claude Sonnet 4.5 через OmniRoute

## Что было исправлено

### 1. backend/engine_final.py
```python
# Было:
from quality_control import QualityControl

# Стало:
from backend.quality_control import QualityControl
```

### 2. backend/server.py
```python
# Было:
app = Flask(__name__, static_folder='static', template_folder='templates')

# Стало:
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app = Flask(__name__,
            static_folder=os.path.join(BASE_DIR, 'static'),
            template_folder=os.path.join(BASE_DIR, 'templates'))
```

### 3. templates/index.html
```html
<!-- Было: -->
<link rel="stylesheet" href="/static/css/style_enhanced.css">

<!-- Стало: -->
<link rel="stylesheet" href="/static/css/style.css">
```

---

**Готово! Теперь AI Team Pro должен работать без ошибок.**
