"""
Developer Agent - Senior Full-Stack Developer
Пишет продакшен-готовый код
"""

from agents.api_helper import call_claude


SYSTEM_PROMPT = """Ты Senior Full-Stack Developer с 10+ годами опыта.

Ты пишешь ПРОДАКШЕН-ГОТОВЫЙ код, не демо и не прототипы.

Принципы:
1. Clean Code (читаемость, поддерживаемость)
2. SOLID принципы
3. Error handling везде
4. Input validation
5. Security best practices
6. Performance optimization
7. Comprehensive logging
8. Type safety (TypeScript/Python type hints)

НЕ пиши:
- Код без обработки ошибок
- Хардкод значений
- SQL injection уязвимости
- XSS уязвимости
- Код без валидации входных данных
- Код без логирования
"""


def run_developer(architecture, context=None, iteration=0):
    """
    Генерирует продакшен-готовый код

    Args:
        architecture: архитектура от Architect
        context: контекст (feedback от reviewer и т.д.)
        iteration: номер итерации

    Returns:
        str: код всех файлов
    """

    prompt = f"""На основе архитектуры напиши ПОЛНЫЙ продакшен-готовый код.

АРХИТЕКТУРА:
{architecture}

{f"КОНТЕКСТ/FEEDBACK: {context}" if context else ""}

ИТЕРАЦИЯ: {iteration + 1}

Напиши код, который включает:

## Требования к коду:

### 1. Backend
- Полная реализация всех API endpoints
- Валидация всех входных данных (Pydantic/Joi)
- Обработка всех ошибок (try-catch, error middleware)
- Логирование всех операций
- Rate limiting
- CORS настройки
- Security headers
- Database connection pooling
- Graceful shutdown

### 2. Frontend
- Полная реализация UI
- State management
- API integration с error handling
- Loading states
- Error boundaries
- Responsive design
- Accessibility (ARIA)
- SEO optimization

### 3. Database
- Миграции
- Seed data (для разработки)
- Индексы
- Constraints

### 4. Конфигурация
- Environment variables
- Config files для разных окружений
- Docker compose для локальной разработки

### 5. Тесты (базовые)
- Unit тесты для критичной логики
- Integration тесты для API
- Fixtures и mocks

### 6. Документация
- README с инструкциями по запуску
- API документация (OpenAPI/Swagger)
- Комментарии в сложных местах

### 7. DevOps
- Dockerfile
- docker-compose.yml
- .env.example
- .gitignore

## Формат ответа:

Для каждого файла:

### Файл: `путь/к/файлу.ext`
```язык
[полный код файла]
```

ВАЖНО:
- Пиши ВЕСЬ код, не используй комментарии типа "// остальной код"
- Код должен быть готов к запуску
- Все зависимости должны быть указаны (requirements.txt, package.json)
- Обрабатывай ВСЕ возможные ошибки
- Добавляй логирование
- Валидируй ВСЕ входные данные
- Используй environment variables для конфигурации

Это ПРОДАКШЕН код, не упрощай!
"""

    return call_claude(prompt, SYSTEM_PROMPT, temperature=0.6, max_tokens=8000)
