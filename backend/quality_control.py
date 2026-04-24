"""
Quality Control System - система оценки качества и контроля итераций
"""

import logging
from typing import Dict, List

logger = logging.getLogger(__name__)


class QualityControl:
    """Система контроля качества продукта"""

    def __init__(self, min_iterations=10, max_iterations=50, quality_threshold=0.85):
        self.min_iterations = min_iterations
        self.max_iterations = max_iterations
        self.quality_threshold = quality_threshold
        self.iteration_history = []

    def evaluate_quality(self, review_result: Dict) -> Dict:
        """
        Оценивает качество на основе review

        Args:
            review_result: результат от reviewer

        Returns:
            dict: оценка качества
        """
        review_text = review_result.get("review", "")

        # Извлекаем оценки из review
        scores = self._extract_scores(review_text)

        # Вычисляем общую оценку
        overall_score = sum(scores.values()) / len(scores) if scores else 0

        # Проверяем критические проблемы
        has_critical = "MAJOR_ISSUES" in review_result.get("status", "")
        has_blockers = "Критические проблемы" in review_text or "блокер" in review_text.lower()

        return {
            "overall_score": overall_score,
            "scores": scores,
            "has_critical": has_critical,
            "has_blockers": has_blockers,
            "status": review_result.get("status", "UNKNOWN")
        }

    def _extract_scores(self, review_text: str) -> Dict[str, float]:
        """Извлекает оценки из текста review"""
        scores = {}
        categories = [
            "Security",
            "Performance",
            "Code Quality",
            "Testing",
            "Documentation",
            "Production Ready"
        ]

        for category in categories:
            # Ищем паттерн "Category: X/10"
            import re
            pattern = f"{category}:\\s*(\\d+)"
            match = re.search(pattern, review_text)
            if match:
                scores[category] = float(match.group(1)) / 10.0
            else:
                scores[category] = 0.5  # default

        return scores

    def should_continue(self, iteration: int, quality: Dict) -> tuple[bool, str]:
        """
        Определяет, нужно ли продолжать итерации

        Args:
            iteration: текущая итерация
            quality: оценка качества

        Returns:
            tuple: (продолжать?, причина)
        """
        # Сохраняем историю
        self.iteration_history.append({
            "iteration": iteration,
            "quality": quality
        })

        # Проверка 1: Не достигли минимума итераций
        if iteration < self.min_iterations:
            return True, f"Минимум {self.min_iterations} итераций (текущая: {iteration + 1})"

        # Проверка 2: Есть критические проблемы
        if quality.get("has_critical") or quality.get("has_blockers"):
            if iteration >= self.max_iterations:
                return False, f"Достигнут лимит итераций ({self.max_iterations}), но есть критические проблемы"
            return True, "Есть критические проблемы, требуется доработка"

        # Проверка 3: Качество ниже порога
        if quality.get("overall_score", 0) < self.quality_threshold:
            if iteration >= self.max_iterations:
                return False, f"Достигнут лимит итераций ({self.max_iterations})"
            return True, f"Качество {quality.get('overall_score', 0):.2f} < {self.quality_threshold}"

        # Проверка 4: Статус не APPROVED
        if quality.get("status") != "APPROVED":
            if iteration >= self.max_iterations:
                return False, f"Достигнут лимит итераций ({self.max_iterations})"
            return True, f"Статус: {quality.get('status')}, требуется доработка"

        # Всё отлично!
        return False, f"Качество достигнуто: {quality.get('overall_score', 0):.2f} >= {self.quality_threshold}"

    def get_improvement_areas(self, quality: Dict) -> List[str]:
        """
        Определяет области для улучшения

        Args:
            quality: оценка качества

        Returns:
            list: список областей для улучшения
        """
        areas = []
        scores = quality.get("scores", {})

        for category, score in scores.items():
            if score < 0.7:
                areas.append(f"{category} (оценка: {score:.1f}/1.0)")

        return areas

    def generate_feedback(self, quality: Dict, iteration: int) -> str:
        """
        Генерирует feedback для следующей итерации

        Args:
            quality: оценка качества
            iteration: номер итерации

        Returns:
            str: feedback для developer
        """
        feedback = f"## Итерация {iteration + 1}\n\n"

        # Общая оценка
        feedback += f"**Общая оценка:** {quality.get('overall_score', 0):.2f}/1.0\n\n"

        # Статус
        feedback += f"**Статус:** {quality.get('status', 'UNKNOWN')}\n\n"

        # Критические проблемы
        if quality.get("has_critical") or quality.get("has_blockers"):
            feedback += "⚠️ **КРИТИЧЕСКИЕ ПРОБЛЕМЫ ОБНАРУЖЕНЫ**\n\n"

        # Области для улучшения
        areas = self.get_improvement_areas(quality)
        if areas:
            feedback += "### Требуется улучшить:\n"
            for area in areas:
                feedback += f"- {area}\n"
            feedback += "\n"

        # Прогресс
        if len(self.iteration_history) > 1:
            prev_score = self.iteration_history[-2]["quality"].get("overall_score", 0)
            curr_score = quality.get("overall_score", 0)
            delta = curr_score - prev_score

            if delta > 0:
                feedback += f"📈 Прогресс: +{delta:.2f} (улучшение)\n"
            elif delta < 0:
                feedback += f"📉 Прогресс: {delta:.2f} (ухудшение)\n"
            else:
                feedback += "➡️ Прогресс: без изменений\n"

        return feedback

    def get_summary(self) -> Dict:
        """Возвращает итоговую статистику"""
        if not self.iteration_history:
            return {}

        scores = [h["quality"].get("overall_score", 0) for h in self.iteration_history]

        return {
            "total_iterations": len(self.iteration_history),
            "initial_score": scores[0] if scores else 0,
            "final_score": scores[-1] if scores else 0,
            "improvement": scores[-1] - scores[0] if len(scores) > 1 else 0,
            "max_score": max(scores) if scores else 0,
            "min_score": min(scores) if scores else 0
        }
