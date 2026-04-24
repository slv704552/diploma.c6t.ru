# Конфигурация AI Team Pro - Autonomous Edition

# Модель для использования через OmniRoute
MODEL = "kr/claude-sonnet-4.5"
MAX_TOKENS = 8000

# Режимы работы
PRODUCTION_MODE = True  # Продакшен-уровень качества
CONTINUOUS_WORK = True  # Не останавливаться пока не готово
AUTONOMOUS_MODE = False  # Автономная генерация задач (включается через UI)

# Критерии качества
MIN_ITERATIONS = 10  # Минимум итераций перед завершением
MAX_ITERATIONS = 50  # Максимум итераций (защита от бесконечности)
QUALITY_THRESHOLD = 0.85  # Минимальный порог качества (0-1)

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
MEMORY_PATH = "memory"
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
        "name": "Alex Chen",
        "role": "Senior Product Manager",
        "sprite": "planner.png",
        "color": "#4A90E2"
    },
    "architect": {
        "name": "Sarah Martinez",
        "role": "Lead System Architect",
        "sprite": "architect.png",
        "color": "#E24A4A"
    },
    "developer": {
        "name": "Mike Johnson",
        "role": "Senior Full-Stack Developer",
        "sprite": "developer.png",
        "color": "#4AE290"
    },
    "reviewer": {
        "name": "Emma Wilson",
        "role": "Tech Lead / Code Reviewer",
        "sprite": "reviewer.png",
        "color": "#E2C44A"
    },
    "tester": {
        "name": "David Kim",
        "role": "QA Engineer / Test Architect",
        "sprite": "tester.png",
        "color": "#C44AE2"
    }
}

# External Environment
ENABLE_WEB_SEARCH = True  # Включить поиск в интернете
ENABLE_GITHUB_SEARCH = True  # Включить поиск на GitHub
ENABLE_STACKOVERFLOW = True  # Включить поиск на Stack Overflow

# Self-Improvement
ENABLE_LEARNING = True  # Включить обучение на ошибках
AUTO_APPLY_IMPROVEMENTS = True  # Автоматически применять улучшения
ANALYSIS_FREQUENCY = 5  # Анализировать каждые N проектов

# Autonomous Mode Settings
AUTONOMOUS_PROJECT_LIMIT = 100  # Максимум проектов в автономном режиме
AUTONOMOUS_PAUSE_BETWEEN = 60  # Пауза между проектами (секунды)
AUTONOMOUS_FOCUS_ROTATION = True  # Менять фокус (learning/improvement/exploration)

# Логирование
LOG_LEVEL = "INFO"
LOG_FILE = "ai_team.log"

# API Keys (из переменных окружения)
# TAVILY_API_KEY - для web search
# GITHUB_TOKEN - для GitHub API
# ANTHROPIC_AUTH_TOKEN - для Claude API
# ANTHROPIC_BASE_URL - endpoint OmniRoute
