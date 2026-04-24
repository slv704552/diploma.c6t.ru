"""
Task Decomposition Engine - разбивает задачи на подзадачи для параллельной работы
"""

import os
import json
import logging
from typing import Dict, List, Optional
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TaskDecomposer:
    """Разбивает большие задачи на независимые подзадачи"""

    def __init__(self, api_helper):
        self.api_helper = api_helper

    def decompose_task(self, task: str, context: Dict = None) -> Dict:
        """
        Разбивает задачу на подзадачи

        Args:
            task: описание задачи
            context: дополнительный контекст

        Returns:
            dict: структура подзадач
        """
        prompt = self._build_decomposition_prompt(task, context)

        try:
            response = self.api_helper(prompt)

            # Парсим ответ
            decomposition = self._parse_decomposition(response)

            logger.info(f"Decomposed task into {len(decomposition.get('subtasks', []))} subtasks")

            return decomposition

        except Exception as e:
            logger.error(f"Error decomposing task: {e}")
            return {
                "can_decompose": False,
                "reason": str(e),
                "subtasks": []
            }

    def _build_decomposition_prompt(self, task: str, context: Dict = None) -> str:
        """Строит промпт для декомпозиции"""
        prompt = f"""Ты - эксперт по декомпозиции задач.

Задача:
{task}

Твоя цель: определить можно ли разбить эту задачу на независимые подзадачи, которые можно делать параллельно.

КРИТЕРИИ для разбиения:
1. Подзадачи должны быть НЕЗАВИСИМЫМИ (можно делать параллельно)
2. Каждая подзадача - это отдельный модуль/компонент/функция
3. Минимум 2, максимум 5 подзадач
4. Если задача слишком простая - НЕ разбивай

Ответь в формате JSON:

{{
  "can_decompose": true/false,
  "reason": "почему можно или нельзя разбить",
  "subtasks": [
    {{
      "id": "subtask_1",
      "title": "Краткое название",
      "description": "Что нужно сделать",
      "dependencies": [],
      "estimated_complexity": "low/medium/high",
      "agent": "developer/architect/tester"
    }}
  ],
  "execution_strategy": "parallel/sequential"
}}

ПРИМЕРЫ:

Задача: "Создай REST API с аутентификацией"
Можно разбить:
- subtask_1: Создать базовую структуру API (роуты, middleware)
- subtask_2: Реализовать систему аутентификации (JWT, sessions)
- subtask_3: Создать endpoints для пользователей
- subtask_4: Написать тесты

Задача: "Исправь баг в функции calculate()"
НЕ разбивать - слишком простая задача

Задача: "Создай dashboard с графиками"
Можно разбить:
- subtask_1: Создать layout и структуру страницы
- subtask_2: Реализовать компоненты графиков
- subtask_3: Подключить API для данных
- subtask_4: Добавить фильтры и настройки

Анализируй задачу и отвечай ТОЛЬКО JSON, без дополнительного текста."""

        if context:
            prompt += f"\n\nДополнительный контекст:\n{json.dumps(context, indent=2, ensure_ascii=False)}"

        return prompt

    def _parse_decomposition(self, response: str) -> Dict:
        """Парсит ответ с декомпозицией"""
        try:
            # Ищем JSON в ответе
            start = response.find('{')
            end = response.rfind('}') + 1

            if start == -1 or end == 0:
                return {
                    "can_decompose": False,
                    "reason": "Failed to parse response",
                    "subtasks": []
                }

            json_str = response[start:end]
            data = json.loads(json_str)

            # Валидация
            if not isinstance(data, dict):
                return {
                    "can_decompose": False,
                    "reason": "Invalid response format",
                    "subtasks": []
                }

            # Добавляем метаданные
            data["decomposed_at"] = datetime.now().isoformat()

            return data

        except json.JSONDecodeError as e:
            logger.error(f"JSON parse error: {e}")
            return {
                "can_decompose": False,
                "reason": f"JSON parse error: {e}",
                "subtasks": []
            }
        except Exception as e:
            logger.error(f"Parse error: {e}")
            return {
                "can_decompose": False,
                "reason": str(e),
                "subtasks": []
            }

    def create_execution_plan(self, decomposition: Dict) -> Dict:
        """
        Создаёт план выполнения подзадач

        Args:
            decomposition: результат декомпозиции

        Returns:
            dict: план выполнения
        """
        if not decomposition.get("can_decompose"):
            return {
                "strategy": "single",
                "phases": [{
                    "phase": 1,
                    "tasks": ["original_task"],
                    "parallel": False
                }]
            }

        subtasks = decomposition.get("subtasks", [])
        strategy = decomposition.get("execution_strategy", "parallel")

        if strategy == "parallel":
            # Все задачи без зависимостей - в одну фазу
            # Задачи с зависимостями - в следующие фазы
            phases = self._build_parallel_phases(subtasks)
        else:
            # Последовательное выполнение
            phases = [{
                "phase": i + 1,
                "tasks": [task["id"]],
                "parallel": False
            } for i, task in enumerate(subtasks)]

        return {
            "strategy": strategy,
            "phases": phases,
            "total_subtasks": len(subtasks),
            "estimated_time_saving": self._estimate_time_saving(phases)
        }

    def _build_parallel_phases(self, subtasks: List[Dict]) -> List[Dict]:
        """Строит фазы для параллельного выполнения"""
        phases = []
        completed = set()
        remaining = {task["id"]: task for task in subtasks}

        phase_num = 1

        while remaining:
            # Находим задачи без зависимостей или с выполненными зависимостями
            current_phase_tasks = []

            for task_id, task in list(remaining.items()):
                dependencies = task.get("dependencies", [])

                # Проверяем все ли зависимости выполнены
                if all(dep in completed for dep in dependencies):
                    current_phase_tasks.append(task_id)
                    completed.add(task_id)
                    del remaining[task_id]

            if not current_phase_tasks:
                # Циклическая зависимость или ошибка
                logger.warning("Circular dependency detected, adding remaining tasks sequentially")
                for task_id in remaining.keys():
                    current_phase_tasks.append(task_id)
                    completed.add(task_id)
                remaining.clear()

            phases.append({
                "phase": phase_num,
                "tasks": current_phase_tasks,
                "parallel": len(current_phase_tasks) > 1
            })

            phase_num += 1

        return phases

    def _estimate_time_saving(self, phases: List[Dict]) -> float:
        """Оценивает экономию времени от параллелизации"""
        total_tasks = sum(len(phase["tasks"]) for phase in phases)
        parallel_phases = sum(1 for phase in phases if phase["parallel"])

        if parallel_phases == 0:
            return 0.0

        # Примерная оценка: если N задач в параллельной фазе, экономим (N-1)/N времени
        time_saved = 0
        for phase in phases:
            if phase["parallel"]:
                n = len(phase["tasks"])
                time_saved += (n - 1) / n

        return time_saved / len(phases) if phases else 0.0

    def merge_results(self, subtask_results: Dict[str, Dict]) -> Dict:
        """
        Объединяет результаты подзадач

        Args:
            subtask_results: результаты выполнения подзадач

        Returns:
            dict: объединённый результат
        """
        merged = {
            "success": all(r.get("success", False) for r in subtask_results.values()),
            "subtasks": subtask_results,
            "total_subtasks": len(subtask_results),
            "successful_subtasks": sum(1 for r in subtask_results.values() if r.get("success")),
            "merged_at": datetime.now().isoformat()
        }

        # Объединяем артефакты
        all_artifacts = {}
        for subtask_id, result in subtask_results.items():
            artifacts = result.get("artifacts", {})
            for key, value in artifacts.items():
                all_artifacts[f"{subtask_id}_{key}"] = value

        merged["artifacts"] = all_artifacts

        # Объединяем ошибки
        all_errors = []
        for subtask_id, result in subtask_results.items():
            errors = result.get("errors", [])
            for error in errors:
                all_errors.append({
                    "subtask": subtask_id,
                    "error": error
                })

        merged["errors"] = all_errors

        return merged

    def should_decompose(self, task: str) -> bool:
        """
        Быстрая проверка - стоит ли разбивать задачу

        Args:
            task: описание задачи

        Returns:
            bool: стоит ли разбивать
        """
        # Эвристики
        task_lower = task.lower()

        # Слишком короткая задача
        if len(task) < 50:
            return False

        # Ключевые слова указывающие на сложность
        complex_keywords = [
            "система", "приложение", "платформа", "dashboard",
            "api", "frontend", "backend", "full-stack",
            "микросервис", "архитектура", "интеграция"
        ]

        # Если есть хотя бы 2 ключевых слова - стоит разбить
        keyword_count = sum(1 for keyword in complex_keywords if keyword in task_lower)

        if keyword_count >= 2:
            return True

        # Если задача содержит список требований
        if task.count('\n-') >= 3 or task.count('\n*') >= 3:
            return True

        # Если упоминается несколько компонентов
        component_keywords = ["и", "с", "плюс", "+", ","]
        component_count = sum(1 for keyword in component_keywords if keyword in task_lower)

        if component_count >= 3:
            return True

        return False
