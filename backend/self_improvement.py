"""
Self-Improvement System - система обучения на ошибках
"""

import os
import json
import logging
from datetime import datetime
from typing import Dict, List, Optional
from collections import defaultdict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SelfImprovement:
    """Система анализа и улучшения на основе прошлых проектов"""

    def __init__(self, memory_path="memory"):
        self.memory_path = memory_path
        self.analysis_file = os.path.join(memory_path, "self_analysis.json")
        self.improvements_file = os.path.join(memory_path, "improvements.json")

        os.makedirs(memory_path, exist_ok=True)
        self._init_files()

    def _init_files(self):
        """Инициализирует файлы"""
        if not os.path.exists(self.analysis_file):
            self._save_json(self.analysis_file, {
                "total_projects": 0,
                "patterns": {},
                "agent_performance": {},
                "common_issues": []
            })

        if not os.path.exists(self.improvements_file):
            self._save_json(self.improvements_file, {
                "prompt_adjustments": {},
                "workflow_changes": [],
                "success_factors": []
            })

    def _load_json(self, filepath: str) -> Dict:
        """Загружает JSON"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        except:
            return {}

    def _save_json(self, filepath: str, data: Dict):
        """Сохраняет JSON"""
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            logger.error(f"Error saving {filepath}: {e}")

    def analyze_project(self, project_id: str, metadata: Dict, artifacts: Dict) -> Dict:
        """
        Анализирует завершённый проект

        Args:
            project_id: ID проекта
            metadata: метаданные
            artifacts: артефакты (план, код, review и т.д.)

        Returns:
            dict: результаты анализа
        """
        analysis = {
            "project_id": project_id,
            "timestamp": datetime.now().isoformat(),
            "metrics": {},
            "issues_found": [],
            "success_factors": [],
            "improvement_suggestions": []
        }

        # Метрики
        quality = metadata.get("final_quality", 0)
        iterations = metadata.get("total_iterations", 0)

        analysis["metrics"] = {
            "quality": quality,
            "iterations": iterations,
            "efficiency": quality / max(iterations, 1)
        }

        # Анализ итераций
        if iterations > 30:
            analysis["issues_found"].append({
                "type": "high_iterations",
                "description": f"Потребовалось {iterations} итераций",
                "possible_cause": "Недостаточно детальное планирование или частые ошибки"
            })

        if iterations < 10:
            analysis["issues_found"].append({
                "type": "low_iterations",
                "description": f"Только {iterations} итераций",
                "possible_cause": "Возможно недостаточная проверка качества"
            })

        # Анализ качества
        if quality >= 0.9:
            analysis["success_factors"].append("Высокое качество достигнуто")
        elif quality < 0.7:
            analysis["issues_found"].append({
                "type": "low_quality",
                "description": f"Качество {quality:.2f} ниже целевого",
                "possible_cause": "Проблемы в review или недостаточное тестирование"
            })

        # Анализ review паттернов
        review_issues = self._analyze_reviews(artifacts)
        if review_issues:
            analysis["issues_found"].extend(review_issues)

        # Предложения по улучшению
        analysis["improvement_suggestions"] = self._generate_improvements(analysis)

        # Сохраняем анализ
        self._save_analysis(analysis)

        return analysis

    def _analyze_reviews(self, artifacts: Dict) -> List[Dict]:
        """Анализирует review артефакты"""
        issues = []

        # Ищем повторяющиеся проблемы в review
        review_texts = [v for k, v in artifacts.items() if "review" in k]

        common_problems = defaultdict(int)

        for review in review_texts:
            if isinstance(review, str):
                if "security" in review.lower():
                    common_problems["security"] += 1
                if "error handling" in review.lower():
                    common_problems["error_handling"] += 1
                if "test" in review.lower():
                    common_problems["testing"] += 1
                if "performance" in review.lower():
                    common_problems["performance"] += 1

        for problem, count in common_problems.items():
            if count > 2:
                issues.append({
                    "type": f"recurring_{problem}",
                    "description": f"Проблемы с {problem} повторялись {count} раз",
                    "possible_cause": f"Агенты недостаточно фокусируются на {problem}"
                })

        return issues

    def _generate_improvements(self, analysis: Dict) -> List[str]:
        """Генерирует предложения по улучшению"""
        suggestions = []

        # На основе найденных проблем
        for issue in analysis["issues_found"]:
            issue_type = issue["type"]

            if issue_type == "high_iterations":
                suggestions.append("Улучшить начальное планирование - добавить больше деталей в план")
                suggestions.append("Усилить архитектурную фазу - больше времени на проектирование")

            elif issue_type == "low_quality":
                suggestions.append("Ужесточить критерии review - повысить порог качества")
                suggestions.append("Добавить дополнительные проверки безопасности")

            elif "recurring_security" in issue_type:
                suggestions.append("Добавить security checklist в промпт Developer")
                suggestions.append("Усилить security проверки в Reviewer")

            elif "recurring_testing" in issue_type:
                suggestions.append("Требовать минимум 80% coverage с самого начала")
                suggestions.append("Добавить автоматическую проверку тестов")

        return list(set(suggestions))  # Убираем дубликаты

    def _save_analysis(self, analysis: Dict):
        """Сохраняет анализ"""
        data = self._load_json(self.analysis_file)

        data["total_projects"] += 1

        # Обновляем паттерны
        for issue in analysis["issues_found"]:
            issue_type = issue["type"]
            if issue_type not in data["patterns"]:
                data["patterns"][issue_type] = 0
            data["patterns"][issue_type] += 1

        # Добавляем в список проблем
        data["common_issues"].append({
            "project_id": analysis["project_id"],
            "issues": analysis["issues_found"],
            "timestamp": analysis["timestamp"]
        })

        # Ограничиваем размер истории
        if len(data["common_issues"]) > 50:
            data["common_issues"] = data["common_issues"][-50:]

        self._save_json(self.analysis_file, data)

    def apply_improvements(self) -> Dict:
        """
        Применяет накопленные улучшения

        Returns:
            dict: изменения для применения
        """
        analysis = self._load_json(self.analysis_file)
        improvements = self._load_json(self.improvements_file)

        changes = {
            "prompt_adjustments": {},
            "config_changes": {},
            "workflow_changes": []
        }

        # Анализируем паттерны
        patterns = analysis.get("patterns", {})

        # Если часто проблемы с security
        if patterns.get("recurring_security", 0) > 3:
            changes["prompt_adjustments"]["developer"] = {
                "add": "КРИТИЧНО: Всегда проверяй безопасность (SQL injection, XSS, CSRF)"
            }
            changes["prompt_adjustments"]["reviewer"] = {
                "add": "Усиленная проверка безопасности - OWASP Top 10"
            }

        # Если часто много итераций
        if patterns.get("high_iterations", 0) > 3:
            changes["config_changes"]["MIN_ITERATIONS"] = 15  # Увеличиваем минимум
            changes["workflow_changes"].append("Добавить фазу детального планирования")

        # Если часто низкое качество
        if patterns.get("low_quality", 0) > 3:
            changes["config_changes"]["QUALITY_THRESHOLD"] = 0.90  # Повышаем порог

        # Сохраняем изменения
        improvements["last_applied"] = datetime.now().isoformat()
        improvements["applied_changes"] = changes
        self._save_json(self.improvements_file, improvements)

        logger.info(f"Applied improvements: {len(changes['prompt_adjustments'])} prompt changes")

        return changes

    def get_learning_summary(self) -> Dict:
        """Возвращает сводку обучения"""
        analysis = self._load_json(self.analysis_file)
        improvements = self._load_json(self.improvements_file)

        return {
            "total_projects_analyzed": analysis.get("total_projects", 0),
            "common_patterns": analysis.get("patterns", {}),
            "improvements_applied": len(improvements.get("applied_changes", {})),
            "last_improvement": improvements.get("last_applied", "Never")
        }

    def generate_improvement_context(self) -> str:
        """
        Генерирует контекст улучшений для агентов

        Returns:
            str: контекст для промптов
        """
        analysis = self._load_json(self.analysis_file)
        patterns = analysis.get("patterns", {})

        if not patterns:
            return ""

        context = "## Система обучения (избегай этих ошибок):\n\n"

        # Топ-3 проблемы
        sorted_patterns = sorted(patterns.items(), key=lambda x: x[1], reverse=True)[:3]

        for pattern, count in sorted_patterns:
            if pattern == "recurring_security":
                context += f"⚠️ **Security проблемы** (встречались {count} раз)\n"
                context += "- Всегда проверяй SQL injection, XSS, CSRF\n"
                context += "- Валидируй все входные данные\n\n"

            elif pattern == "recurring_testing":
                context += f"⚠️ **Testing проблемы** (встречались {count} раз)\n"
                context += "- Требуй минимум 80% coverage\n"
                context += "- Покрывай edge cases\n\n"

            elif pattern == "high_iterations":
                context += f"⚠️ **Много итераций** (встречалось {count} раз)\n"
                context += "- Делай более детальное планирование\n"
                context += "- Продумывай архитектуру тщательнее\n\n"

        return context
