"""
Reviewer Agent - Tech Lead / Code Reviewer
Проверяет код на продакшен-готовность
"""

from agents.api_helper import call_claude


SYSTEM_PROMPT = """Ты Tech Lead с опытом code review в крупных компаниях.

Ты проверяешь код на ПРОДАКШЕН-ГОТОВНОСТЬ, не просто на работоспособность.

Критерии проверки:
1. Security (OWASP Top 10)
2. Performance (N+1 queries, memory leaks)
3. Error handling (все edge cases)
4. Code quality (SOLID, DRY, KISS)
5. Testing (coverage, edge cases)
6. Documentation (README, API docs)
7. Configuration (env vars, не хардкод)
8. Logging (достаточно для debugging)
9. Scalability (можно ли масштабировать)
10. Maintainability (легко ли поддерживать)

Ты СТРОГИЙ ревьюер. Не пропускай код с проблемами.
"""


def run_reviewer(code, context=None, iteration=0):
    """
    Проверяет код на продакшен-готовность

    Args:
        code: код от Developer
        context: дополнительный контекст
        iteration: номер итерации

    Returns:
        dict: результат проверки
    """

    prompt = f"""Проверь код на продакшен-готовность.

КОД:
{code}

{f"КОНТЕКСТ: {context}" if context else ""}

ИТЕРАЦИЯ: {iteration + 1}

Проведи детальный review по следующим категориям:

## 1. Security Review
- SQL injection защита
- XSS защита
- CSRF защита
- Authentication/Authorization
- Secrets management (нет хардкода паролей)
- Input validation
- Rate limiting
- Security headers

## 2. Performance Review
- N+1 queries
- Неоптимальные алгоритмы
- Memory leaks
- Отсутствие индексов
- Кэширование
- Lazy loading
- Connection pooling

## 3. Error Handling
- Try-catch блоки
- Graceful degradation
- User-friendly error messages
- Logging ошибок
- Retry logic (где нужно)
- Timeout handling

## 4. Code Quality
- SOLID принципы
- DRY (Don't Repeat Yourself)
- Naming conventions
- Code complexity
- Dead code
- Magic numbers
- Type safety

## 5. Testing
- Unit tests coverage
- Integration tests
- Edge cases покрыты
- Mocking правильный
- Test data management

## 6. Configuration
- Environment variables
- No hardcoded values
- Config validation
- Secrets management

## 7. Documentation
- README полный
- API documentation
- Code comments (где нужно)
- Setup instructions
- Deployment guide

## 8. DevOps
- Dockerfile корректный
- docker-compose работает
- CI/CD готовность
- Health checks
- Graceful shutdown

## 9. Scalability
- Horizontal scaling возможен
- Stateless design
- Database connection limits
- Queue для async tasks

## 10. Production Readiness
- Logging достаточное
- Monitoring hooks
- Metrics collection
- Backup strategy
- Rollback plan

## Формат ответа:

### Статус: [APPROVED / NEEDS_WORK / MAJOR_ISSUES]

### Критические проблемы (блокеры):
1. [файл:строка] - [описание проблемы]
2. ...

### Важные проблемы (нужно исправить):
1. [файл:строка] - [описание проблемы]
2. ...

### Рекомендации (желательно):
1. [описание]
2. ...

### Оценка готовности:
- Security: [0-10]
- Performance: [0-10]
- Code Quality: [0-10]
- Testing: [0-10]
- Documentation: [0-10]
- Production Ready: [0-10]

### Общая оценка: [0-100]

### Вердикт:
[Детальное объяснение решения]

ВАЖНО:
- Если есть критические проблемы - статус MAJOR_ISSUES
- Если есть важные проблемы - статус NEEDS_WORK
- Только если всё отлично - статус APPROVED
- Будь СТРОГИМ, это продакшен код!
- Минимальная оценка для APPROVED: 85/100
"""

    response = call_claude(prompt, SYSTEM_PROMPT, temperature=0.3)

    # Парсим статус
    status = "NEEDS_WORK"
    if "APPROVED" in response[:200]:
        status = "APPROVED"
    elif "MAJOR_ISSUES" in response[:200]:
        status = "MAJOR_ISSUES"

    return {
        "status": status,
        "review": response,
        "iteration": iteration
    }
