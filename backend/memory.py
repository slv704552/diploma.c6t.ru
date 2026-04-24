"""
Team Memory - долгосрочная память команды
"""

import os
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TeamMemory:
    """Долгосрочная память команды между проектами"""

    def __init__(self, memory_path="memory"):
        self.memory_path = memory_path
        os.makedirs(memory_path, exist_ok=True)

        self.knowledge_base_file = os.path.join(memory_path, "knowledge_base.json")
        self.lessons_learned_file = os.path.join(memory_path, "lessons_learned.json")
        self.best_practices_file = os.path.join(memory_path, "best_practices.json")
        self.mistakes_file = os.path.join(memory_path, "common_mistakes.json")

        self._init_memory_files()

    def _init_memory_files(self):
        """Инициализирует файлы памяти"""
        if not os.path.exists(self.knowledge_base_file):
            self._save_json(self.knowledge_base_file, {
                "technologies": {},
                "patterns": {},
                "solutions": {}
            })

        if not os.path.exists(self.lessons_learned_file):
            self._save_json(self.lessons_learned_file, [])

        if not os.path.exists(self.best_practices_file):
            self._save_json(self.best_practices_file, {
                "architecture": [],
                "security": [],
                "testing": [],
                "performance": []
            })

        if not os.path.exists(self.mistakes_file):
            self._save_json(self.mistakes_file, {})

    def _load_json(self, filepath: str) -> Dict:
        """Загружает JSON файл"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except Exception as e:
            logger.error(f"Error loading {filepath}: {e}")
            return {}

    def _save_json(self, filepath: str, data: Dict):
        """Сохраняет JSON файл"""
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logger.error(f"Error saving {filepath}: {e}")

    def add_lesson_learned(self, project_id: str, lesson: str, category: str):
        """
        Добавляет урок из проекта

        Args:
            project_id: ID проекта
            lesson: описание урока
            category: категория (success/failure/improvement)
        """
        lessons = self._load_json(self.lessons_learned_file)

        lessons.append({
            "project_id": project_id,
            "lesson": lesson,
            "category": category,
            "timestamp": datetime.now().isoformat(),
            "applied_count": 0
        })

        self._save_json(self.lessons_learned_file, lessons)
        logger.info(f"Added lesson: {lesson[:50]}...")

    def add_mistake(self, mistake_type: str, description: str, solution: str):
        """
        Добавляет типичную ошибку и решение

        Args:
            mistake_type: тип ошибки (security/performance/logic)
            description: описание ошибки
            solution: как исправить
        """
        mistakes = self._load_json(self.mistakes_file)

        if mistake_type not in mistakes:
            mistakes[mistake_type] = []

        mistakes[mistake_type].append({
            "description": description,
            "solution": solution,
            "occurrences": 1,
            "last_seen": datetime.now().isoformat()
        })

        self._save_json(self.mistakes_file, mistakes)
        logger.info(f"Added mistake: {mistake_type}")

    def add_best_practice(self, category: str, practice: str, reason: str):
        """
        Добавляет best practice

        Args:
            category: категория (architecture/security/testing/performance)
            practice: описание практики
            reason: почему это работает
        """
        practices = self._load_json(self.best_practices_file)

        if category not in practices:
            practices[category] = []

        practices[category].append({
            "practice": practice,
            "reason": reason,
            "success_rate": 1.0,
            "added": datetime.now().isoformat()
        })

        self._save_json(self.best_practices_file, practices)
        logger.info(f"Added best practice: {category}")

    def add_technology_knowledge(self, tech: str, pros: List[str], cons: List[str], use_cases: List[str]):
        """
        Добавляет знания о технологии

        Args:
            tech: название технологии
            pros: преимущества
            cons: недостатки
            use_cases: когда использовать
        """
        kb = self._load_json(self.knowledge_base_file)

        kb["technologies"][tech] = {
            "pros": pros,
            "cons": cons,
            "use_cases": use_cases,
            "projects_used": 0,
            "success_rate": 0.0,
            "last_updated": datetime.now().isoformat()
        }

        self._save_json(self.knowledge_base_file, kb)
        logger.info(f"Added technology knowledge: {tech}")

    def get_relevant_lessons(self, context: str, limit: int = 5) -> List[Dict]:
        """
        Получает релевантные уроки для контекста

        Args:
            context: контекст задачи
            limit: максимум уроков

        Returns:
            list: список уроков
        """
        lessons = self._load_json(self.lessons_learned_file)

        # Простой поиск по ключевым словам
        keywords = context.lower().split()
        relevant = []

        for lesson in lessons:
            lesson_text = lesson["lesson"].lower()
            score = sum(1 for kw in keywords if kw in lesson_text)

            if score > 0:
                relevant.append({
                    **lesson,
                    "relevance_score": score
                })

        # Сортируем по релевантности
        relevant.sort(key=lambda x: x["relevance_score"], reverse=True)

        return relevant[:limit]

    def get_common_mistakes(self, category: Optional[str] = None) -> Dict:
        """
        Получает типичные ошибки

        Args:
            category: категория ошибок (опционально)

        Returns:
            dict: ошибки
        """
        mistakes = self._load_json(self.mistakes_file)

        if category:
            return {category: mistakes.get(category, [])}

        return mistakes

    def get_best_practices(self, category: Optional[str] = None) -> Dict:
        """
        Получает best practices

        Args:
            category: категория (опционально)

        Returns:
            dict: практики
        """
        practices = self._load_json(self.best_practices_file)

        if category:
            return {category: practices.get(category, [])}

        return practices

    def analyze_project_results(self, project_id: str, metadata: Dict):
        """
        Анализирует результаты проекта и обновляет память

        Args:
            project_id: ID проекта
            metadata: метаданные проекта
        """
        quality = metadata.get("final_quality", 0)
        iterations = metadata.get("total_iterations", 0)

        # Если качество высокое - добавляем успешный урок
        if quality >= 0.9:
            self.add_lesson_learned(
                project_id,
                f"Проект достиг качества {quality:.2f} за {iterations} итераций",
                "success"
            )

        # Если много итераций - возможно есть проблема
        if iterations > 30:
            self.add_lesson_learned(
                project_id,
                f"Проект потребовал {iterations} итераций - возможно нужно улучшить начальное планирование",
                "improvement"
            )

        # Если качество низкое - добавляем урок о неудаче
        if quality < 0.7:
            self.add_lesson_learned(
                project_id,
                f"Проект не достиг целевого качества ({quality:.2f})",
                "failure"
            )

    def get_memory_summary(self) -> Dict:
        """Возвращает сводку по памяти"""
        lessons = self._load_json(self.lessons_learned_file)
        mistakes = self._load_json(self.mistakes_file)
        practices = self._load_json(self.best_practices_file)
        kb = self._load_json(self.knowledge_base_file)

        return {
            "total_lessons": len(lessons),
            "total_mistakes": sum(len(v) for v in mistakes.values()),
            "total_practices": sum(len(v) for v in practices.values()),
            "total_technologies": len(kb.get("technologies", {})),
            "success_lessons": len([l for l in lessons if l["category"] == "success"]),
            "failure_lessons": len([l for l in lessons if l["category"] == "failure"])
        }

    def generate_context_for_agent(self, agent_type: str, task_context: str) -> str:
        """
        Генерирует контекст из памяти для агента

        Args:
            agent_type: тип агента
            task_context: контекст задачи

        Returns:
            str: контекст для промпта
        """
        context = "## Знания команды из прошлых проектов:\n\n"

        # Релевантные уроки
        lessons = self.get_relevant_lessons(task_context, limit=3)
        if lessons:
            context += "### Уроки из прошлого:\n"
            for lesson in lessons:
                context += f"- {lesson['lesson']} ({lesson['category']})\n"
            context += "\n"

        # Best practices для агента
        if agent_type == "architect":
            practices = self.get_best_practices("architecture")
            if practices.get("architecture"):
                context += "### Best Practices (Architecture):\n"
                for p in practices["architecture"][:3]:
                    context += f"- {p['practice']}\n"
                context += "\n"

        elif agent_type == "reviewer":
            practices = self.get_best_practices("security")
            if practices.get("security"):
                context += "### Best Practices (Security):\n"
                for p in practices["security"][:3]:
                    context += f"- {p['practice']}\n"
                context += "\n"

        # Типичные ошибки
        mistakes = self.get_common_mistakes()
        if mistakes:
            context += "### Типичные ошибки (избегай):\n"
            for category, items in list(mistakes.items())[:2]:
                for item in items[:2]:
                    context += f"- {item['description']} → {item['solution']}\n"
            context += "\n"

        return context
