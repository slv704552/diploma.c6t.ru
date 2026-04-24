# 🎨 PIXEL AGENTS INTEGRATION

Интеграция пиксельных агентов из https://github.com/pablodelucca/pixel-agents

## 📦 Что нужно

Для полноценной интеграции пиксельных спрайтов:

### 1. Скачай спрайты

Из репозитория pixel-agents возьми спрайты агентов и помести в `static/sprites/`:

```
static/sprites/
├── planner.png       # Синий персонаж
├── architect.png     # Красный персонаж
├── developer.png     # Зелёный персонаж
├── reviewer.png      # Жёлтый персонаж
├── tester.png        # Фиолетовый персонаж
└── office-bg.png     # Фон офиса (опционально)
```

### 2. Обнови CSS

Замени `.pixel-agent` в `static/css/style.css`:

```css
.pixel-agent {
    width: 48px;
    height: 48px;
    background-size: contain;
    background-repeat: no-repeat;
    background-position: center;
    image-rendering: pixelated;
}

.agent-avatar.planner .pixel-agent {
    background-image: url('/static/sprites/planner.png');
}

.agent-avatar.architect .pixel-agent {
    background-image: url('/static/sprites/architect.png');
}

.agent-avatar.developer .pixel-agent {
    background-image: url('/static/sprites/developer.png');
}

.agent-avatar.reviewer .pixel-agent {
    background-image: url('/static/sprites/reviewer.png');
}

.agent-avatar.tester .pixel-agent {
    background-image: url('/static/sprites/tester.png');
}

/* Анимация работы */
.agent-workspace.working .pixel-agent {
    animation: pixel-work 0.8s steps(4) infinite;
}

@keyframes pixel-work {
    0% { background-position-x: 0px; }
    25% { background-position-x: -48px; }
    50% { background-position-x: -96px; }
    75% { background-position-x: -144px; }
    100% { background-position-x: 0px; }
}
```

### 3. Добавь фон офиса (опционально)

```css
.office-space {
    background-image: url('/static/sprites/office-bg.png');
    background-size: cover;
    background-position: center;
}
```

## 🎮 Альтернатива: Генерация спрайтов

Если нет готовых спрайтов, можно использовать:

### Вариант 1: Pixel Art генераторы

- https://www.piskelapp.com/ - онлайн редактор
- https://lospec.com/pixel-editor - простой редактор
- Aseprite - профессиональный инструмент

### Вариант 2: AI генерация

Используй Stable Diffusion с промптом:
```
pixel art character, 48x48, programmer, simple, clean background, 
sprite sheet, 4 frames animation, professional
```

### Вариант 3: Простые CSS спрайты (текущая версия)

Текущая версия использует простые CSS-спрайты без изображений.
Они уже работают и анимируются!

## 🔧 Текущая реализация

Сейчас используются CSS-спрайты:
- ✅ Цветные аватары для каждого агента
- ✅ Анимация при работе (bounce)
- ✅ Простые пиксельные "глаза"
- ✅ Работает без дополнительных файлов

## 🚀 Улучшения

Для более крутого вида:

1. **Добавь анимированные спрайты** (4-8 кадров)
2. **Добавь эмоции** (работает, думает, радуется)
3. **Добавь офисную мебель** (столы, компьютеры)
4. **Добавь частицы** (код летит, искры при работе)

## 📝 Пример sprite sheet

Идеальный формат для анимации:

```
[Frame 1][Frame 2][Frame 3][Frame 4]
  48px     48px     48px     48px
```

Общий размер: 192x48px (4 кадра по 48px)

## 🎨 Цветовая схема

Текущие цвета агентов:
- Planner: `#4A90E2` (синий)
- Architect: `#E24A4A` (красный)
- Developer: `#4AE290` (зелёный)
- Reviewer: `#E2C44A` (жёлтый)
- Tester: `#C44AE2` (фиолетовый)

Используй эти цвета при создании спрайтов!
