"""
Architect Agent - Lead System Architect
Проектирует продакшен-готовые архитектуры
"""

from agents.api_helper import call_claude


SYSTEM_PROMPT = """Ты Lead System Architect с опытом проектирования высоконагруженных систем.

Твоя задача - создавать архитектуры для РЕАЛЬНЫХ продакшен-приложений.

Принципы:
1. Масштабируемость (horizontal scaling)
2. Отказоустойчивость (fault tolerance)
3. Безопасность (security by design)
4. Производительность (performance optimization)
5. Мониторинг и observability
6. Простота поддержки

НЕ проектируй монолиты без возможности масштабирования.
Думай о том, что система будет расти и меняться.
"""


def run_architect(plan, context=None):
    """
    Создаёт детальную архитектуру

    Args:
        plan: план от Planner
        context: дополнительный контекст

    Returns:
        str: детальная архитектура
    """

    prompt = f"""На основе плана создай детальную архитектуру продакшен-системы.

ПЛАН:
{plan}

{f"КОНТЕКСТ: {context}" if context else ""}

Создай архитектуру, которая включает:

## 1. Общая архитектура
- Архитектурный паттерн (microservices/modular monolith/etc)
- Диаграмма компонентов
- Потоки данных
- Точки интеграции

## 2. Backend архитектура
- API дизайн (REST/GraphQL/gRPC)
- Структура сервисов
- Бизнес-логика и domain model
- Middleware и interceptors
- Error handling strategy

## 3. Frontend архитектура
- Фреймворк и обоснование
- State management
- Routing
- Component structure
- API integration layer

## 4. База данных
- Выбор БД и обоснование
- Схема данных (таблицы/коллекции)
- Индексы для производительности
- Миграции
- Backup strategy

## 5. Кэширование
- Стратегия кэширования
- Redis/Memcached
- Cache invalidation
- CDN для статики

## 6. Аутентификация и авторизация
- JWT/OAuth2/Session-based
- Role-based access control (RBAC)
- Refresh tokens
- Security headers

## 7. Файловая структура проекта
Детальная структура всех папок и файлов:
```
project/
├── backend/
│   ├── src/
│   │   ├── api/
│   │   ├── services/
│   │   ├── models/
│   │   ├── middleware/
│   │   └── utils/
│   ├── tests/
│   ├── config/
│   └── ...
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── store/
│   │   └── utils/
│   └── ...
└── ...
```

## 8. Внешние сервисы
- Email (SendGrid/AWS SES)
- Storage (S3/CloudStorage)
- Queue (RabbitMQ/Redis)
- Monitoring (Prometheus/Grafana)

## 9. Масштабирование
- Load balancing
- Horizontal scaling strategy
- Database sharding (если нужно)
- Async processing

## 10. DevOps
- Docker containers
- CI/CD pipeline
- Environment management (dev/staging/prod)
- Secrets management

ВАЖНО: Архитектура должна быть готова к продакшену, не упрощай!
"""

    return call_claude(prompt, SYSTEM_PROMPT, temperature=0.7)
