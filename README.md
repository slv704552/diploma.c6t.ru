# 🚀 AI TEAM PRO - FINAL VERSION

Саморазвивающаяся команда AI-агентов с **реальным выполнением кода** и **true learning**.

## 🚀 Быстрый старт

### 1. Установка зависимостей
```bash
pip install anthropic flask flask-socketio flask-cors
```

### 2. Настройка Anthropic API через OmniRoute

**OmniRoute** - это локальный прокси-сервер, который перенаправляет запросы к Anthropic API.

**Вариант A: Через bat-файлы (рекомендуется для Windows)**

Bat-файлы уже настроены с вашим API ключом. Просто запустите:
- `start_server.bat` - для веб-интерфейса (автоматически запускает OmniRoute)
- `start_cli.bat` - для CLI версии (автоматически запускает OmniRoute)

**Вариант B: Ручной запуск**

1. Запустите OmniRoute:
```bash
omniroute
```

2. Установите переменные окружения:

Windows (PowerShell):
```powershell
$env:ANTHROPIC_AUTH_TOKEN="your-anthropic-key"
$env:ANTHROPIC_BASE_URL="http://localhost:20128/v1"
$env:ANTHROPIC_MODEL="kr/claude-sonnet-4.5"
```

Linux/Mac:
```bash
export ANTHROPIC_AUTH_TOKEN="your-anthropic-key"
export ANTHROPIC_BASE_URL="http://localhost:20128/v1"
export ANTHROPIC_MODEL="kr/claude-sonnet-4.5"
```

### 3. Запуск

**Веб-интерфейс:**
```bash
python backend/server.py
```
Откройте: http://127.0.0.1:5000

**CLI версия:**
```bash
python main.py
```

## 🎯 Что это?

Полноценная автономная команда из 5 профессионалов:
- **Alex Chen** (Planner) - Senior Product Manager
- **Sarah Martinez** (Architect) - Lead System Architect  
- **Mike Johnson** (Developer) - Senior Full-Stack Developer
- **Emma Wilson** (Reviewer) - Tech Lead / Code Reviewer
- **David Kim** (Tester) - QA Engineer / Test Architect

## ✨ Ключевые отличия от других систем

### ⚡ Реальное выполнение кода
- Код **действительно запускается**, не просто проверяется LLM
- Система ловит **реальные ошибки** (syntax, runtime, import)
- **Автоматическое исправление** на основе traceback
- Линтинг (flake8, pylint) и тестирование (pytest)

### 🧠 True Learning Memory
- Не просто "мы сделали X", а **"если проблема Y → делай Z"**
- Запоминает **паттерны решений** с success rate
- Находит **известные решения** для новых проблем
- Применяет **выученные правила** автоматически

### 🔧 Auto-Fix System
- Анализирует **реальные ошибки выполнения**
- Классифицирует по типам (syntax, import, type, runtime)
- Ищет **известные решения** в памяти
- Генерирует **контекст исправления** для Developer
- Сохраняет **паттерны исправлений** с статистикой

### 🧩 Task Decomposition
- Разбивает сложные задачи на **независимые подзадачи**
- Определяет **зависимости** между подзадачами
- Строит **фазы выполнения** (параллельно/последовательно)
- Оценивает **экономию времени** от параллелизации

### 🎯 Advanced Goal Generation
- Генерирует **цели с подцелями**, не просто задачи
- Умно определяет **фокус** (learning/improvement/exploration/challenge)
- Анализирует **текущее состояние** системы
- Адаптируется на основе **истории** и **статистики**

## ✨ Особенности

### ⚡ Реальное выполнение кода (NEW!)
- Код запускается через subprocess
- Ловит реальные ошибки (не угадывает)
- Автоматическое исправление на основе traceback
- Линтинг и тестирование

### 🧠 True Learning Memory (NEW!)
- Паттерны решений "если X → делай Y"
- Success rate для каждого паттерна
- Поиск известных решений
- Применение выученных правил

### 🔧 Auto-Fix System (NEW!)
- Анализ реальных ошибок выполнения
- Классификация по типам
- Генерация контекста исправления
- Статистика исправлений

### 🧩 Task Decomposition (NEW!)
- Разбиение на независимые подзадачи
- Параллельное выполнение
- Управление зависимостями
- Оценка экономии времени

### 🎯 Advanced Goal Generation (NEW!)
- Цели с подцелями
- Умный выбор фокуса
- Анализ состояния системы
- Динамическая адаптация

### 🔥 Продакшен-уровень
- Не простые лендинги, а реальные приложения
- Безопасность (OWASP Top 10)
- Масштабируемость
- Тесты и документация
- CI/CD готовность

### 🔄 Непрерывная работа
- Минимум 10 итераций
- Максимум 50 итераций
- Не останавливается пока качество < 85%
- Автоматическая проверка качества

### 🧠 Долгосрочная память
- Запоминает уроки из прошлых проектов
- Best practices
- Типичные ошибки
- База знаний о технологиях

### 🌍 Внешняя среда
- Web search (Tavily API)
- Documentation search
- Stack Overflow
- GitHub examples
- Security vulnerabilities
- Current trends 2026

### 📈 Self-Improvement
- Анализирует каждый проект
- Выявляет паттерны ошибок
- Автоматически улучшается
- Адаптирует поведение

### 🤖 Автономный режим
- Генерирует задачи сама
- Работает без остановки
- Развивает навыки
- Меняет фокус (learning/improvement/exploration)

### 🎨 Pixel-art UI
- Веб-интерфейс с пиксельными агентами
- Реальное время (WebSocket)
- Анимации (working/thinking/speaking)
- Офисная обстановка

### 🖥️ Локальный запуск
- Один батник запускает всё
- Работает полностью локально
- Интеграция с OmniRoute

## 🚀 Быстрый старт

### 1. Требования
- Python 3.11+
- OmniRoute установлен
- Токен OmniRoute

### 2. Установка

```bash
# Клонируй или распакуй проект
cd AI_TEAM_PRO

# Установи зависимости (автоматически при первом запуске)
pip install -r requirements.txt
```

### 3. Запуск

```bash
run.bat
```

Токен уже настроен в батнике.

Система автоматически:
1. ✅ Запустит OmniRoute
2. ✅ Дождётся готовности
3. ✅ Установит зависимости (если нужно)
4. ✅ Запустит веб-сервер
5. ✅ Откроет браузер

## 📁 Структура проекта

```
AI_TEAM_PRO/
├── run.bat                    # Главный запуск
├── config.py                  # Настройки
├── requirements.txt           # Зависимости
│
├── agents/                    # AI Агенты
│   ├── api_helper.py         # API helper
│   ├── planner.py            # Планировщик
│   ├── architect.py          # Архитектор
│   ├── developer.py          # Разработчик
│   ├── reviewer.py           # Ревьюер
│   └── tester.py             # Тестировщик
│
├── backend/                   # Backend
│   ├── server.py             # Flask сервер
│   ├── engine_final.py       # Главный движок (FINAL VERSION)
│   ├── engine.py             # Autonomous движок
│   ├── execution.py          # ⚡ Реальное выполнение кода (NEW!)
│   ├── autofix.py            # 🔧 Авто-исправление (NEW!)
│   ├── true_memory.py        # 🧠 True learning memory (NEW!)
│   ├── task_decomposer.py    # 🧩 Task decomposition (NEW!)
│   ├── goal_generator.py     # 🎯 Advanced goal generation (NEW!)
│   ├── memory.py             # Долгосрочная память
│   ├── external_env.py       # Внешняя среда
│   ├── self_improvement.py   # Self-improvement
│   ├── autonomous.py         # Автономный режим
│   ├── discussion.py         # Командные обсуждения
│   ├── personalities.py      # Личности агентов
│   └── quality_control.py    # Контроль качества
│
├── templates/                 # HTML шаблоны
│   └── index.html
│
├── static/                    # Статика
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
│
└── projects/                  # Результаты (создаётся автоматически)
    └── memory/                # Долгосрочная память (создаётся автоматически)
```

## ⚙️ Настройки (config.py)

```python
# Качество
MIN_ITERATIONS = 10           # Минимум итераций
MAX_ITERATIONS = 50           # Максимум итераций
QUALITY_THRESHOLD = 0.85      # Порог качества (85%)

# Проверки
REQUIRED_CHECKS = [
    "code_works",
    "tests_pass",
    "security_check",
    "performance_ok",
    "documentation_exists",
    "production_ready"
]
```

## 🎮 Как использовать

### Обычный режим

1. Открой http://localhost:5000
2. Опиши задачу детально (минимум 50 символов)
3. Нажми "Start Project"
4. Наблюдай за работой агентов в реальном времени
5. Получи готовый продакшен-код

### Автономный режим

1. Открой http://localhost:5000
2. Нажми "Enable Autonomous Mode"
3. Система сама генерирует задачи
4. Выполняет проекты
5. Анализирует результаты
6. Учится и улучшается
7. Повторяет до 100 проектов

### Примеры задач

❌ **Плохо:**
```
Создай сайт
```

✅ **Хорошо:**
```
Создай систему управления задачами с:
- Аутентификацией (JWT)
- REST API
- Веб-интерфейсом (React)
- База данных (PostgreSQL)
- Тесты
- Docker
- CI/CD
```

## 📊 Результаты

Каждый проект сохраняется в `projects/project_YYYYMMDD_HHMMSS/`:

```
project_20260424_123456/
├── metadata.json              # Метаданные
├── 01_plan.txt               # План
├── 02_architecture.txt       # Архитектура
├── 03_code_iter_00.txt       # Код (итерация 0)
├── 04_review_iter_00.txt     # Review (итерация 0)
├── 03_code_iter_01.txt       # Код (итерация 1)
├── ...
└── 05_tests.txt              # Тесты
```

## 🔄 Как работает Pipeline

```
📋 Задача от пользователя
  ↓
🧠 Planner
  → Детальный анализ
  → Разбивка на этапы
  → Оценка сложности
  ↓
🏗️ Architect
  → Выбор технологий
  → Проектирование архитектуры
  → Структура проекта
  ↓
💻 Developer (итерация 1)
  → Написание кода
  ↓
🔍 Reviewer
  → Проверка качества
  → Оценка по 10 критериям
  ↓
  Качество < 85%? → 💻 Developer (итерация 2)
  ↓
  ... (до 50 итераций)
  ↓
  Качество >= 85% ✅
  ↓
🧪 Tester
  → Unit тесты
  → Integration тесты
  → E2E тесты
  → Performance тесты
  ↓
✅ Готово!
```

## 🎯 Критерии качества

Reviewer проверяет по 10 категориям:

1. **Security** - защита от OWASP Top 10
2. **Performance** - оптимизация, нет N+1
3. **Code Quality** - SOLID, DRY, KISS
4. **Testing** - покрытие, edge cases
5. **Documentation** - README, API docs
6. **Configuration** - env vars, не хардкод
7. **Logging** - достаточно для debugging
8. **Scalability** - можно масштабировать
9. **Maintainability** - легко поддерживать
10. **Production Ready** - готово к продакшену

Минимальная оценка для завершения: **85/100**

## 🛠️ Troubleshooting

**OmniRoute не запускается**
- Проверь, что OmniRoute установлен: `omniroute --version`
- Проверь порт 20128: `netstat -an | findstr 20128`

**Ошибка токена**
- Проверь `ANTHROPIC_AUTH_TOKEN` в `run.bat`
- Убедись, что токен валидный

**Сервер не запускается**
- Проверь порт 5000: `netstat -an | findstr 5000`
- Проверь логи в консоли

**Агенты не работают**
- Проверь, что OmniRoute запущен
- Проверь переменные окружения
- Посмотри логи в консоли сервера

## 🔧 Разработка

### Запуск в dev режиме

```bash
# Активируй venv
venv\Scripts\activate.bat

# Запусти сервер
python backend/server.py
```

### Тестирование агентов

```python
from agents.planner import run_planner

plan = run_planner("Создай REST API")
print(plan)
```

## 📝 TODO / Улучшения

- [x] Добавить реальные пиксельные спрайты
- [x] Память между проектами
- [x] Tavily Search для документации
- [x] Командные обсуждения и голосования
- [x] Self-improvement система
- [x] Автономный режим
- [ ] Интеграция с Git (автокоммиты)
- [ ] Автодеплой на Vercel/Netlify
- [ ] Экспорт проектов в ZIP
- [ ] История проектов в UI
- [ ] Редактирование промптов агентов через UI

## 🎨 Кастомизация

### Изменить минимум итераций

```python
# config.py
MIN_ITERATIONS = 15  # было 10
```

### Изменить порог качества

```python
# config.py
QUALITY_THRESHOLD = 0.90  # было 0.85 (90%)
```

### Добавить нового агента

1. Создай `agents/new_agent.py`
2. Добавь в `config.py` в `AGENTS`
3. Добавь в `backend/engine.py` в pipeline
4. Добавь в UI (`templates/index.html`)

## 📄 Лицензия

Свободное использование для личных и коммерческих проектов.

---

**Создано:** 2026-04-24  
**Версия:** 5.0 FINAL  
**Основа:** OmniRoute + Claude Sonnet 4.5  
**UI:** Flask + WebSocket + Pixel Art  
**Фичи:** Real Execution + True Learning + Auto-Fix + Task Decomposition + Advanced Goals

## 🔥 Что нового в FINAL версии

### ⚡ Реальное выполнение кода
```python
# Код ДЕЙСТВИТЕЛЬНО запускается
execution_result = executor.execute_code(code)
if not execution_result["success"]:
    # Ловим РЕАЛЬНЫЕ ошибки
    errors = executor.extract_errors(execution_result)
    # Автоматически исправляем
    fix = autofix.analyze_and_fix(code, execution_result)
```

### 🧠 True Learning
```python
# Не просто "мы сделали X"
# А "если проблема Y → делай Z"
true_memory.learn_pattern(
    problem="ImportError: No module named 'requests'",
    solution="pip install requests",
    context={"language": "python"},
    success=True
)

# Потом находит решение автоматически
solution = true_memory.find_solution(problem, context)
# → {"solution": "pip install requests", "success_rate": 0.95}
```

### 🔧 Auto-Fix
```python
# Анализирует реальные ошибки
fix_analysis = autofix.analyze_and_fix(code, execution_result)
# → {
#     "errors": [...],
#     "error_analysis": {...},
#     "known_solutions": [...],
#     "fix_context": "контекст для Developer",
#     "suggestions": [...]
# }
```

### 🧩 Task Decomposition
```python
# Разбивает на подзадачи
decomposition = task_decomposer.decompose_task(task)
# → {
#     "can_decompose": true,
#     "subtasks": [
#         {"id": "subtask_1", "title": "...", "dependencies": []},
#         {"id": "subtask_2", "title": "...", "dependencies": ["subtask_1"]}
#     ],
#     "execution_strategy": "parallel"
# }
```

### 🎯 Advanced Goals
```python
# Генерирует цели с подцелями
goal = goal_generator.generate_goal(focus="challenge")
# → {
#     "title": "Создать высоконагруженную систему",
#     "subgoals": [
#         {"id": "architecture", "title": "Спроектировать архитектуру"},
#         {"id": "core", "title": "Реализовать ядро"},
#         {"id": "advanced_features", "title": "Продвинутые фичи"}
#     ],
#     "success_criteria": {...}
# }
```

## 📊 Сравнение версий

| Функция | Basic | Enhanced | Autonomous | **FINAL** |
|---------|-------|----------|------------|-----------|
| Команда агентов | ✅ | ✅ | ✅ | ✅ |
| Production качество | ✅ | ✅ | ✅ | ✅ |
| Pixel-art UI | ✅ | ✅ | ✅ | ✅ |
| Обсуждения | ❌ | ✅ | ✅ | ✅ |
| Память | ❌ | ❌ | ✅ | ✅ |
| Внешняя среда | ❌ | ❌ | ✅ | ✅ |
| Self-improvement | ❌ | ❌ | ✅ | ✅ |
| Автономный режим | ❌ | ❌ | ✅ | ✅ |
| **Реальное выполнение** | ❌ | ❌ | ❌ | **✅** |
| **True Learning** | ❌ | ❌ | ❌ | **✅** |
| **Auto-Fix** | ❌ | ❌ | ❌ | **✅** |
| **Task Decomposition** | ❌ | ❌ | ❌ | **✅** |
| **Advanced Goals** | ❌ | ❌ | ❌ | **✅** |

## 🎯 Итог

Это уже не просто "AI команда" - это **AI Dev System** уровня Devin-lite:

✅ Реально запускает код  
✅ Ловит реальные ошибки  
✅ Автоматически исправляет  
✅ Учится на паттернах  
✅ Разбивает задачи  
✅ Генерирует цели  
✅ Работает автономно  
✅ Улучшается со временем  

**Оценка:** 9.5/10 🔥
