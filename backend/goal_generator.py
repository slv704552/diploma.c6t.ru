"""
Advanced Self-Goal Generation - система генерирует цели с подцелями и динамически адаптируется
"""

import os
import json
import logging
from typing import Dict, List, Optional
from datetime import datetime
import random

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AdvancedGoalGenerator:
    """Продвинутая генерация целей с подцелями и адаптацией"""

    def __init__(self, memory, external_env, true_memory, api_helper):
        self.memory = memory
        self.external_env = external_env
        self.true_memory = true_memory
        self.api_helper = api_helper
        self.goals_file = "memory/generated_goals.json"

    def generate_goal(self, focus: str = None) -> Dict:
        """
        Генерирует цель с подцелями

        Args:
            focus: фокус (learning/improvement/exploration/challenge)

        Returns:
            dict: цель с подцелями
        """
        # Определяем фокус если не указан
        if not focus:
            focus = self._determine_smart_focus()

        # Анализируем текущее состояние
        state_analysis = self._analyze_current_state()

        # Генерируем цель на основе фокуса и состояния
        if focus == "learning":
            goal = self._generate_learning_goal(state_analysis)
        elif focus == "improvement":
            goal = self._generate_improvement_goal(state_analysis)
        elif focus == "exploration":
            goal = self._generate_exploration_goal(state_analysis)
        elif focus == "challenge":
            goal = self._generate_challenge_goal(state_analysis)
        else:
            goal = self._generate_balanced_goal(state_analysis)

        # Добавляем метаданные
        goal["focus"] = focus
        goal["generated_at"] = datetime.now().isoformat()
        goal["state_analysis"] = state_analysis

        # Сохраняем
        self._save_goal(goal)

        logger.info(f"Generated {focus} goal: {goal['title']}")

        return goal

    def _determine_smart_focus(self) -> str:
        """Умно определяет фокус на основе истории"""
        # Загружаем историю
        goals_data = self._load_goals_history()
        recent_goals = goals_data.get("goals", [])[-10:]  # Последние 10

        if not recent_goals:
            return "learning"  # Первая цель - обучение

        # Анализируем паттерны
        focus_counts = {}
        for goal in recent_goals:
            focus = goal.get("focus", "unknown")
            focus_counts[focus] = focus_counts.get(focus, 0) + 1

        # Анализируем успешность
        learning_stats = self.true_memory.get_learning_statistics()

        # Если много неудач - фокус на improvement
        if learning_stats.get("average_pattern_success", 1.0) < 0.6:
            return "improvement"

        # Если давно не было exploration - исследуем
        if focus_counts.get("exploration", 0) == 0 and len(recent_goals) >= 5:
            return "exploration"

        # Если много одинаковых фокусов - меняем
        most_common_focus = max(focus_counts.items(), key=lambda x: x[1])[0]
        if focus_counts[most_common_focus] >= 5:
            # Выбираем другой фокус
            other_focuses = ["learning", "improvement", "exploration", "challenge"]
            other_focuses.remove(most_common_focus)
            return random.choice(other_focuses)

        # Каждый 10-й - challenge
        if len(recent_goals) % 10 == 0:
            return "challenge"

        # По умолчанию - learning
        return "learning"

    def _analyze_current_state(self) -> Dict:
        """Анализирует текущее состояние системы"""
        # Статистика обучения
        learning_stats = self.true_memory.get_learning_statistics()

        # Статистика автономной работы
        autonomous_state = self._load_autonomous_state()

        # Последние проекты
        recent_projects = self._get_recent_projects()

        return {
            "learning_stats": learning_stats,
            "skill_levels": autonomous_state.get("skill_levels", {}),
            "projects_completed": autonomous_state.get("projects_completed", 0),
            "recent_success_rate": self._calculate_recent_success_rate(recent_projects),
            "weak_areas": self._identify_weak_areas(learning_stats, autonomous_state),
            "strong_areas": self._identify_strong_areas(autonomous_state)
        }

    def _generate_learning_goal(self, state: Dict) -> Dict:
        """Генерирует цель для обучения"""
        weak_areas = state.get("weak_areas", [])

        if weak_areas:
            target_area = weak_areas[0]
        else:
            # Выбираем случайную область
            areas = ["web_apps", "apis", "databases", "security", "testing"]
            target_area = random.choice(areas)

        # Ищем тренды
        trends = self.external_env.get_current_trends(target_area)

        goal = {
            "title": f"Изучить {target_area} с современными подходами 2026",
            "description": f"Создать проект демонстрирующий продвинутые техники {target_area}",
            "target_area": target_area,
            "subgoals": [
                {
                    "id": "research",
                    "title": "Исследовать best practices",
                    "description": f"Изучить современные подходы в {target_area}",
                    "type": "research"
                },
                {
                    "id": "implement",
                    "title": "Реализовать проект",
                    "description": f"Создать production-ready проект с {target_area}",
                    "type": "implementation"
                },
                {
                    "id": "test",
                    "title": "Протестировать",
                    "description": "Полное тестирование с высоким coverage",
                    "type": "testing"
                },
                {
                    "id": "document",
                    "title": "Документировать",
                    "description": "Создать полную документацию и примеры",
                    "type": "documentation"
                }
            ],
            "success_criteria": {
                "quality": 0.85,
                "test_coverage": 0.80,
                "documentation": True,
                "uses_modern_practices": True
            }
        }

        return goal

    def _generate_improvement_goal(self, state: Dict) -> Dict:
        """Генерирует цель для улучшения слабых мест"""
        weak_areas = state.get("weak_areas", [])
        learning_stats = state.get("learning_stats", {})

        # Находим самую проблемную область
        if weak_areas:
            problem_area = weak_areas[0]
        else:
            problem_area = "general_quality"

        goal = {
            "title": f"Улучшить навыки в {problem_area}",
            "description": f"Создать проект с фокусом на исправление слабых мест в {problem_area}",
            "target_area": problem_area,
            "subgoals": [
                {
                    "id": "analyze",
                    "title": "Анализ прошлых ошибок",
                    "description": f"Изучить все ошибки связанные с {problem_area}",
                    "type": "analysis"
                },
                {
                    "id": "plan",
                    "title": "План улучшения",
                    "description": "Создать детальный план как избежать прошлых ошибок",
                    "type": "planning"
                },
                {
                    "id": "implement",
                    "title": "Реализация с учётом ошибок",
                    "description": f"Создать проект применяя все выученные уроки по {problem_area}",
                    "type": "implementation"
                },
                {
                    "id": "validate",
                    "title": "Валидация улучшений",
                    "description": "Проверить что прошлые ошибки не повторились",
                    "type": "validation"
                }
            ],
            "success_criteria": {
                "quality": 0.90,
                "no_repeated_errors": True,
                "improvement_visible": True,
                "lessons_applied": True
            }
        }

        return goal

    def _generate_exploration_goal(self, state: Dict) -> Dict:
        """Генерирует цель для исследования новых технологий"""
        # Ищем новые тренды
        areas = ["web_apps", "apis", "databases", "security", "testing", "ai", "devops"]
        area = random.choice(areas)

        trends = self.external_env.get_current_trends(area)

        goal = {
            "title": f"Исследовать новые технологии в {area}",
            "description": f"Экспериментировать с cutting-edge подходами 2026 в {area}",
            "target_area": area,
            "subgoals": [
                {
                    "id": "discover",
                    "title": "Открыть новые технологии",
                    "description": f"Найти самые актуальные технологии 2026 в {area}",
                    "type": "research"
                },
                {
                    "id": "experiment",
                    "title": "Экспериментировать",
                    "description": "Попробовать несколько новых подходов",
                    "type": "experimentation"
                },
                {
                    "id": "compare",
                    "title": "Сравнить подходы",
                    "description": "Оценить плюсы и минусы каждого подхода",
                    "type": "analysis"
                },
                {
                    "id": "document_findings",
                    "title": "Документировать находки",
                    "description": "Записать выводы и рекомендации",
                    "type": "documentation"
                }
            ],
            "success_criteria": {
                "tried_new_tech": True,
                "documented_findings": True,
                "learned_something_new": True,
                "quality": 0.80
            }
        }

        return goal

    def _generate_challenge_goal(self, state: Dict) -> Dict:
        """Генерирует сложную челлендж-цель"""
        challenges = [
            {
                "title": "Создать полноценный микросервис",
                "description": "Построить production-ready микросервис с API, БД, очередями, мониторингом",
                "complexity": "high"
            },
            {
                "title": "Реализовать real-time систему",
                "description": "Создать систему с WebSocket, real-time обновлениями, масштабированием",
                "complexity": "high"
            },
            {
                "title": "Построить CI/CD pipeline",
                "description": "Полный pipeline с тестами, линтингом, деплоем, мониторингом",
                "complexity": "high"
            },
            {
                "title": "Создать высоконагруженную систему",
                "description": "Система выдерживающая 10k+ RPS с кэшированием, балансировкой",
                "complexity": "very_high"
            }
        ]

        challenge = random.choice(challenges)

        goal = {
            "title": challenge["title"],
            "description": challenge["description"],
            "target_area": "advanced",
            "complexity": challenge["complexity"],
            "subgoals": [
                {
                    "id": "architecture",
                    "title": "Спроектировать архитектуру",
                    "description": "Детальная архитектура для сложной системы",
                    "type": "architecture"
                },
                {
                    "id": "core",
                    "title": "Реализовать ядро",
                    "description": "Основная функциональность системы",
                    "type": "implementation"
                },
                {
                    "id": "advanced_features",
                    "title": "Продвинутые фичи",
                    "description": "Сложные возможности (масштабирование, оптимизация)",
                    "type": "implementation"
                },
                {
                    "id": "production_ready",
                    "title": "Production-ready",
                    "description": "Мониторинг, логирование, обработка ошибок, документация",
                    "type": "finalization"
                }
            ],
            "success_criteria": {
                "quality": 0.95,
                "test_coverage": 0.90,
                "performance_tested": True,
                "production_ready": True,
                "documentation_complete": True
            }
        }

        return goal

    def _generate_balanced_goal(self, state: Dict) -> Dict:
        """Генерирует сбалансированную цель"""
        return self._generate_learning_goal(state)

    def _identify_weak_areas(self, learning_stats: Dict, autonomous_state: Dict) -> List[str]:
        """Определяет слабые области"""
        weak_areas = []

        skill_levels = autonomous_state.get("skill_levels", {})

        # Находим навыки с низким уровнем
        for skill, level in skill_levels.items():
            if level < 0.6:
                weak_areas.append(skill)

        # Сортируем по уровню (самые слабые первые)
        weak_areas.sort(key=lambda x: skill_levels.get(x, 0))

        return weak_areas

    def _identify_strong_areas(self, autonomous_state: Dict) -> List[str]:
        """Определяет сильные области"""
        strong_areas = []

        skill_levels = autonomous_state.get("skill_levels", {})

        # Находим навыки с высоким уровнем
        for skill, level in skill_levels.items():
            if level > 0.8:
                strong_areas.append(skill)

        # Сортируем по уровню (самые сильные первые)
        strong_areas.sort(key=lambda x: skill_levels.get(x, 0), reverse=True)

        return strong_areas

    def _calculate_recent_success_rate(self, recent_projects: List[Dict]) -> float:
        """Вычисляет процент успешных проектов"""
        if not recent_projects:
            return 0.5

        successful = sum(1 for p in recent_projects if p.get("final_quality", 0) >= 0.85)
        return successful / len(recent_projects)

    def _get_recent_projects(self) -> List[Dict]:
        """Получает последние проекты"""
        # Загружаем из памяти
        lessons = self.memory._load_json(self.memory.lessons_learned_file)
        return lessons.get("lessons", [])[-5:]  # Последние 5

    def _load_autonomous_state(self) -> Dict:
        """Загружает состояние автономного режима"""
        state_file = "memory/autonomous_state.json"
        if os.path.exists(state_file):
            try:
                with open(state_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        return {}

    def _load_goals_history(self) -> Dict:
        """Загружает историю целей"""
        if os.path.exists(self.goals_file):
            try:
                with open(self.goals_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        return {"goals": []}

    def _save_goal(self, goal: Dict):
        """Сохраняет цель в историю"""
        data = self._load_goals_history()

        if "goals" not in data:
            data["goals"] = []

        data["goals"].append(goal)

        # Ограничиваем историю
        if len(data["goals"]) > 100:
            data["goals"] = data["goals"][-100:]

        os.makedirs(os.path.dirname(self.goals_file), exist_ok=True)
        with open(self.goals_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
