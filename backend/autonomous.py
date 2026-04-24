"""
Autonomous Mode - полностью автономная работа системы
"""

import os
import json
import logging
import random
from datetime import datetime
from typing import Dict, List, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AutonomousMode:
    """Система автономной генерации и выполнения задач"""

    def __init__(self, memory, external_env, self_improvement):
        self.memory = memory
        self.external_env = external_env
        self.self_improvement = self_improvement
        self.autonomous_state_file = "memory/autonomous_state.json"

        self._init_state()

    def _init_state(self):
        """Инициализирует состояние автономного режима"""
        if not os.path.exists(self.autonomous_state_file):
            state = {
                "enabled": False,
                "projects_completed": 0,
                "current_focus": "learning",
                "skill_levels": {
                    "web_apps": 0.5,
                    "apis": 0.5,
                    "databases": 0.5,
                    "security": 0.5,
                    "testing": 0.5
                },
                "interests": [
                    "web development",
                    "api design",
                    "database optimization",
                    "security",
                    "testing strategies"
                ],
                "last_task_generated": None
            }
            self._save_state(state)

    def _load_state(self) -> Dict:
        """Загружает состояние"""
        try:
            with open(self.autonomous_state_file, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}

    def _save_state(self, state: Dict):
        """Сохраняет состояние"""
        os.makedirs(os.path.dirname(self.autonomous_state_file), exist_ok=True)
        with open(self.autonomous_state_file, 'w', encoding='utf-8') as f:
            json.dump(state, f, indent=2, ensure_ascii=False)

    def generate_task(self) -> str:
        """
        Генерирует новую задачу на основе:
        - Текущих навыков
        - Интересов
        - Трендов
        - Прошлого опыта

        Returns:
            str: сгенерированная задача
        """
        state = self._load_state()

        # Определяем фокус
        focus = self._determine_focus(state)

        # Генерируем задачу на основе фокуса
        if focus == "learning":
            task = self._generate_learning_task(state)
        elif focus == "improvement":
            task = self._generate_improvement_task(state)
        elif focus == "exploration":
            task = self._generate_exploration_task(state)
        else:
            task = self._generate_random_task(state)

        # Обновляем состояние
        state["last_task_generated"] = {
            "task": task,
            "timestamp": datetime.now().isoformat(),
            "focus": focus
        }
        self._save_state(state)

        logger.info(f"Generated task (focus: {focus}): {task[:100]}...")

        return task

    def _determine_focus(self, state: Dict) -> str:
        """
        Определяет текущий фокус системы

        Args:
            state: текущее состояние

        Returns:
            str: фокус (learning/improvement/exploration)
        """
        projects_completed = state.get("projects_completed", 0)

        # Первые 5 проектов - обучение
        if projects_completed < 5:
            return "learning"

        # Каждый 10-й проект - улучшение
        if projects_completed % 10 == 0:
            return "improvement"

        # Каждый 5-й проект - исследование
        if projects_completed % 5 == 0:
            return "exploration"

        # Остальное - случайно
        return random.choice(["learning", "exploration"])

    def _generate_learning_task(self, state: Dict) -> str:
        """Генерирует задачу для обучения"""
        # Находим навык с наименьшим уровнем
        skills = state.get("skill_levels", {})
        weakest_skill = min(skills.items(), key=lambda x: x[1])[0]

        # Ищем информацию о трендах
        trends = self.external_env.get_current_trends(weakest_skill)

        templates = [
            f"Создай современное приложение для изучения {weakest_skill} с использованием последних best practices 2026",
            f"Разработай систему, демонстрирующую продвинутые техники {weakest_skill}",
            f"Построй production-ready сервис с фокусом на {weakest_skill}"
        ]

        task = random.choice(templates)

        # Добавляем детали из трендов
        task += f"\n\nТребования:\n- Используй современные подходы 2026\n- Полное тестирование\n- Production-ready качество"

        return task

    def _generate_improvement_task(self, state: Dict) -> str:
        """Генерирует задачу для улучшения слабых мест"""
        # Анализируем прошлые ошибки
        analysis = self.self_improvement._load_json(self.self_improvement.analysis_file)
        patterns = analysis.get("patterns", {})

        if not patterns:
            return self._generate_learning_task(state)

        # Находим самую частую проблему
        most_common = max(patterns.items(), key=lambda x: x[1])[0]

        if "security" in most_common:
            task = "Создай высокозащищённое приложение с фокусом на безопасность:\n"
            task += "- Защита от OWASP Top 10\n"
            task += "- Аутентификация и авторизация\n"
            task += "- Шифрование данных\n"
            task += "- Security тесты"

        elif "testing" in most_common:
            task = "Создай приложение с максимальным test coverage:\n"
            task += "- Unit тесты (90%+ coverage)\n"
            task += "- Integration тесты\n"
            task += "- E2E тесты\n"
            task += "- Performance тесты"

        else:
            task = "Создай приложение, исправляющее прошлые ошибки:\n"
            task += "- Учти все lessons learned\n"
            task += "- Избегай типичных ошибок\n"
            task += "- Максимальное качество"

        return task

    def _generate_exploration_task(self, state: Dict) -> str:
        """Генерирует задачу для исследования новых технологий"""
        interests = state.get("interests", [])
        interest = random.choice(interests)

        # Ищем новые технологии
        trends = self.external_env.get_current_trends(interest)

        task = f"Исследуй и реализуй проект с использованием новых технологий в области {interest}:\n"
        task += "- Используй cutting-edge технологии 2026\n"
        task += "- Экспериментируй с новыми подходами\n"
        task += "- Документируй находки и выводы"

        return task

    def _generate_random_task(self, state: Dict) -> str:
        """Генерирует случайную задачу"""
        categories = [
            "web application",
            "REST API",
            "real-time system",
            "data processing",
            "automation tool",
            "dashboard",
            "microservice"
        ]

        category = random.choice(categories)

        features = [
            "authentication",
            "real-time updates",
            "data visualization",
            "file processing",
            "notifications",
            "search functionality",
            "admin panel"
        ]

        selected_features = random.sample(features, k=3)

        task = f"Создай production-ready {category} с:\n"
        for feature in selected_features:
            task += f"- {feature}\n"
        task += "- Полное тестирование\n"
        task += "- Документация\n"
        task += "- Docker deployment"

        return task

    def update_after_project(self, project_id: str, metadata: Dict, analysis: Dict):
        """
        Обновляет состояние после завершения проекта

        Args:
            project_id: ID проекта
            metadata: метаданные проекта
            analysis: анализ проекта
        """
        state = self._load_state()

        # Увеличиваем счётчик
        state["projects_completed"] += 1

        # Обновляем навыки на основе качества
        quality = metadata.get("final_quality", 0)

        # Определяем какой навык улучшился
        task = state.get("last_task_generated", {}).get("task", "")

        for skill in state["skill_levels"].keys():
            if skill.replace("_", " ") in task.lower():
                # Улучшаем навык на основе качества
                improvement = (quality - 0.5) * 0.1  # От -0.05 до +0.05
                state["skill_levels"][skill] = min(1.0, max(0.0,
                    state["skill_levels"][skill] + improvement
                ))

        # Обновляем интересы на основе успеха
        if quality >= 0.9:
            focus = state.get("last_task_generated", {}).get("focus", "")
            if focus not in state["interests"]:
                state["interests"].append(focus)

        self._save_state(state)

        logger.info(f"Updated autonomous state after project {project_id}")

    def should_continue(self) -> bool:
        """
        Определяет, должна ли система продолжать работу

        Returns:
            bool: продолжать или нет
        """
        state = self._load_state()

        # Проверяем лимиты
        projects_completed = state.get("projects_completed", 0)

        # Можно добавить условия остановки
        # Например, после 100 проектов
        if projects_completed >= 100:
            logger.info("Reached project limit (100)")
            return False

        return state.get("enabled", False)

    def get_autonomous_summary(self) -> Dict:
        """Возвращает сводку автономной работы"""
        state = self._load_state()

        return {
            "enabled": state.get("enabled", False),
            "projects_completed": state.get("projects_completed", 0),
            "current_focus": state.get("current_focus", "unknown"),
            "skill_levels": state.get("skill_levels", {}),
            "interests": state.get("interests", []),
            "last_task": state.get("last_task_generated", {})
        }

    def enable_autonomous_mode(self):
        """Включает автономный режим"""
        state = self._load_state()
        state["enabled"] = True
        self._save_state(state)
        logger.info("Autonomous mode ENABLED")

    def disable_autonomous_mode(self):
        """Выключает автономный режим"""
        state = self._load_state()
        state["enabled"] = False
        self._save_state(state)
        logger.info("Autonomous mode DISABLED")
