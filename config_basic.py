# Конфигурация AI Team Pro

# API настройки
MODEL = "kr/claude-sonnet-4.5"
MAX_TOKENS = 8000

# Режимы работы
PRODUCTION_MODE = True  # Продакшен-уровень качества
CONTINUOUS_WORK = True  # Не останавливаться пока не готово

# Критерии качества
MIN_ITERATIONS = 10  # Минимум итераций перед завершением
MAX_ITERATIONS = 50  # Максимум итераций (защита от бесконечности)
QUALITY_THRESHOLD = 0.9  # Минимальный порог качества (0-1)

# Проверки качества
REQUIRED_CHECKS = [
    "code_works",           # Код запускается без ошибок
    "tests_pass",           # Все тесты проходят
    "security_check",       # Нет критических уязвимостей
    "performance_ok",       # Производительность приемлема
    "documentation_exists", # Есть документация
    "production_ready"      # Готово к продакшену
]

# Пути
PROJECTS_PATH = "projects"
STATIC_PATH = "static"
TEMPLATES_PATH = "templates"

# WebSocket
WS_HOST = "localhost"
WS_PORT = 8765

# Web Server
WEB_HOST = "0.0.0.0"
WEB_PORT = 5000

# Агенты
AGENTS = {
    "planner": {
        "name": "Planner",
        "role": "Senior Product Manager",
        "sprite": "planner.png",
        "color": "#4A90E2"
    },
    "architect": {
        "name": "Architect",
        "role": "Lead System Architect",
        "sprite": "architect.png",
        "color": "#E24A4A"
    },
    "developer": {
        "name": "Developer",
        "role": "Senior Full-Stack Developer",
        "sprite": "developer.png",
        "color": "#4AE290"
    },
    "reviewer": {
        "name": "Reviewer",
        "role": "Tech Lead / Code Reviewer",
        "sprite": "reviewer.png",
        "color": "#E2C44A"
    },
    "tester": {
        "name": "Tester",
        "role": "QA Engineer / Test Architect",
        "sprite": "tester.png",
        "color": "#C44AE2"
    }
}

# Логирование
LOG_LEVEL = "INFO"
LOG_FILE = "ai_team.log"
