# Настройка OmniRoute для AI Team Pro

## Что такое OmniRoute?

**OmniRoute** - это локальный прокси-сервер, который перенаправляет запросы к Anthropic API. Он работает на вашем компьютере (localhost:20128) и обеспечивает совместимость с различными AI моделями.

## Преимущества OmniRoute

- ✅ Локальный прокси без дополнительных комиссий
- ✅ Прямое подключение к Anthropic API
- ✅ Поддержка всех моделей Claude
- ✅ Автоматическое управление запросами

## Текущая настройка

Ваша система уже настроена и готова к работе:

```
API ключ: sk-23168a82085d432c-660cb7-756504eb
Endpoint: http://localhost:20128/v1
Модель: kr/claude-sonnet-4.5
```

## Доступные модели через OmniRoute

- `kr/claude-sonnet-4.5` - Claude Sonnet 4.5 (используется по умолчанию)
- `kr/claude-haiku-4.5` - Claude Haiku 4.5 (быстрая и экономичная)
- `kiro/claude-sonnet-4.5` - Альтернативный endpoint Sonnet
- `kiro/claude-haiku-4.5` - Альтернативный endpoint Haiku

## Как это работает

1. **AI Team Pro** отправляет запрос → `http://localhost:20128/v1`
2. **OmniRoute** перенаправляет запрос → Anthropic API
3. **Anthropic API** обрабатывает запрос → возвращает ответ
4. **OmniRoute** передает ответ → AI Team Pro

## Запуск OmniRoute

### Автоматический запуск (рекомендуется)

Bat-файлы `start_server.bat` и `start_cli.bat` автоматически запускают OmniRoute:

```batch
start "OmniRoute" cmd /k omniroute
```

### Ручной запуск

Откройте терминал и выполните:
```bash
omniroute
```

OmniRoute запустится на порту 20128.

## Проверка работы

### 1. Проверка доступности OmniRoute
```bash
curl http://localhost:20128/v1
```

Должен вернуть список доступных моделей.

### 2. Проверка AI Team Pro
```bash
curl http://127.0.0.1:5000/api/status
```

Должен вернуть:
```json
{
  "status": "running",
  "current_project": null,
  "config": {...}
}
```

## Изменение модели

Чтобы использовать другую модель, отредактируйте `start_server.bat`:

```batch
REM Для более быстрой и дешевой модели:
set "ANTHROPIC_MODEL=kr/claude-haiku-4.5"

REM Или для Sonnet (по умолчанию):
set "ANTHROPIC_MODEL=kr/claude-sonnet-4.5"
```

## Troubleshooting

### OmniRoute не запускается
```bash
# Проверьте, установлен ли OmniRoute
omniroute --version

# Проверьте, не занят ли порт 20128
netstat -an | findstr :20128
```

### Ошибка подключения
```bash
# Убедитесь, что OmniRoute запущен
curl http://localhost:20128/v1

# Проверьте переменные окружения
echo %ANTHROPIC_BASE_URL%
echo %ANTHROPIC_AUTH_TOKEN%
```

### API ошибки
- Проверьте, что API ключ правильный
- Убедитесь, что у вас есть доступ к Anthropic API
- Проверьте лимиты использования

## Стоимость

OmniRoute сам по себе бесплатен. Вы платите только за использование Anthropic API:

- **Claude Sonnet 4.5**: ~$3 за 1M входных токенов, ~$15 за 1M выходных
- **Claude Haiku 4.5**: ~$0.25 за 1M входных токенов, ~$1.25 за 1M выходных

Один проект AI Team Pro обычно использует 50-200K токенов (~$0.15-1.00 на Sonnet).

## Полезные команды

```bash
# Запустить OmniRoute
omniroute

# Проверить доступные модели
curl http://localhost:20128/v1

# Проверить статус AI Team Pro
curl http://127.0.0.1:5000/api/status

# Остановить OmniRoute (Ctrl+C в окне OmniRoute)
```

## Готово!

Ваша система уже настроена и готова к работе. Просто запустите `start_server.bat` и откройте http://127.0.0.1:5000
