"""
Tester Agent - QA Engineer / Test Architect
Создаёт comprehensive тесты для продакшена
"""

from agents.api_helper import call_claude


SYSTEM_PROMPT = """Ты QA Engineer / Test Architect с опытом тестирования продакшен-систем.

Ты создаёшь ПОЛНОЦЕННЫЕ тесты, не просто smoke tests.

Типы тестов:
1. Unit tests (изолированные тесты функций)
2. Integration tests (тесты взаимодействия компонентов)
3. E2E tests (тесты пользовательских сценариев)
4. Performance tests (load testing)
5. Security tests (penetration testing basics)

Принципы:
- Покрытие edge cases
- Negative testing (что происходит при ошибках)
- Boundary testing (граничные значения)
- Test data management
- Fixtures и mocks
- Понятные assertion messages
"""


def run_tester(code, architecture, context=None):
    """
    Создаёт comprehensive тесты

    Args:
        code: код от Developer
        architecture: архитектура
        context: дополнительный контекст

    Returns:
        str: тесты
    """

    prompt = f"""Создай comprehensive тесты для продакшен-кода.

КОД:
{code}

АРХИТЕКТУРА:
{architecture}

{f"КОНТЕКСТ: {context}" if context else ""}

Создай тесты, которые включают:

## 1. Unit Tests
Для каждого модуля/функции:
- Happy path (нормальный сценарий)
- Edge cases (граничные случаи)
- Error cases (обработка ошибок)
- Mocking внешних зависимостей

## 2. Integration Tests
- API endpoints (все методы)
- Database operations
- External services integration
- Authentication/Authorization flows
- File uploads/downloads
- WebSocket connections (если есть)

## 3. E2E Tests
- Полные пользовательские сценарии
- Registration → Login → Use features → Logout
- Error scenarios
- Multi-user scenarios

## 4. Performance Tests
- Load testing (concurrent users)
- Stress testing (пиковые нагрузки)
- Response time benchmarks
- Memory usage
- Database query performance

## 5. Security Tests
- SQL injection attempts
- XSS attempts
- CSRF protection
- Authentication bypass attempts
- Authorization checks
- Rate limiting

## 6. Test Data
- Fixtures для разных сценариев
- Factory functions
- Seed data
- Cleanup после тестов

## 7. Test Configuration
- Test environment setup
- Mock servers
- Test database
- CI/CD integration

## Формат ответа:

Для каждого test файла:

### Файл: `tests/путь/к/test_файлу.ext`
```язык
[полный код тестов]
```

### Test Coverage Report
```
Module: [название]
Coverage: [процент]
Missing: [что не покрыто]
```

### Performance Benchmarks
```
Endpoint: [название]
Expected: [время]
Actual: [время]
Status: [PASS/FAIL]
```

### Security Test Results
```
Test: [название]
Status: [PASS/FAIL]
Details: [описание]
```

ВАЖНО:
- Тесты должны быть запускаемыми
- Покрытие минимум 80%
- Все edge cases покрыты
- Понятные assertion messages
- Тесты изолированы друг от друга
- Cleanup после каждого теста
"""

    return call_claude(prompt, SYSTEM_PROMPT, temperature=0.5, max_tokens=8000)
