"""
True Learning Memory - система которая запоминает паттерны решений, а не просто логи
"""

import os
import json
import logging
from typing import Dict, List, Optional
from datetime import datetime
from collections import defaultdict

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TrueLearningMemory:
    """
    Настоящая обучающаяся память

    Не просто "мы сделали X", а "если проблема Y → делай Z"
    """

    def __init__(self, memory_path="memory"):
        self.memory_path = memory_path
        self.patterns_file = os.path.join(memory_path, "solution_patterns.json")
        self.rules_file = os.path.join(memory_path, "learned_rules.json")
        self.context_file = os.path.join(memory_path, "context_patterns.json")

        os.makedirs(memory_path, exist_ok=True)
        self._init_files()

    def _init_files(self):
        """Инициализирует файлы памяти"""
        if not os.path.exists(self.patterns_file):
            self._save_json(self.patterns_file, {
                "patterns": [],
                "total_patterns": 0
            })

        if not os.path.exists(self.rules_file):
            self._save_json(self.rules_file, {
                "rules": [],
                "total_rules": 0
            })

        if not os.path.exists(self.context_file):
            self._save_json(self.context_file, {
                "contexts": {},
                "total_contexts": 0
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

    def learn_pattern(self, problem: str, solution: str, context: Dict, success: bool):
        """
        Запоминает паттерн решения

        Args:
            problem: описание проблемы
            solution: как решили
            context: контекст (технологии, тип проекта и т.д.)
            success: сработало ли
        """
        data = self._load_json(self.patterns_file)

        # Ищем похожий паттерн
        pattern_found = False
        for pattern in data.get("patterns", []):
            if self._is_similar_problem(pattern["problem"], problem):
                # Обновляем существующий паттерн
                pattern["occurrences"] += 1
                pattern["successes"] += 1 if success else 0
                pattern["success_rate"] = pattern["successes"] / pattern["occurrences"]
                pattern["last_seen"] = datetime.now().isoformat()

                if success:
                    # Обновляем решение если оно сработало
                    pattern["solution"] = solution
                    pattern["context"] = context

                pattern_found = True
                logger.info(f"Updated pattern: {problem[:50]}... (success_rate: {pattern['success_rate']:.2f})")
                break

        # Добавляем новый паттерн
        if not pattern_found:
            new_pattern = {
                "problem": problem,
                "solution": solution,
                "context": context,
                "occurrences": 1,
                "successes": 1 if success else 0,
                "success_rate": 1.0 if success else 0.0,
                "first_seen": datetime.now().isoformat(),
                "last_seen": datetime.now().isoformat()
            }

            if "patterns" not in data:
                data["patterns"] = []

            data["patterns"].append(new_pattern)
            data["total_patterns"] = len(data["patterns"])

            logger.info(f"Learned new pattern: {problem[:50]}...")

        self._save_json(self.patterns_file, data)

    def learn_rule(self, condition: str, action: str, reason: str, success: bool):
        """
        Запоминает правило "если X → делай Y"

        Args:
            condition: условие (если...)
            action: действие (то делай...)
            reason: почему это работает
            success: сработало ли
        """
        data = self._load_json(self.rules_file)

        # Ищем похожее правило
        rule_found = False
        for rule in data.get("rules", []):
            if self._is_similar_condition(rule["condition"], condition):
                # Обновляем существующее правило
                rule["applications"] += 1
                rule["successes"] += 1 if success else 0
                rule["success_rate"] = rule["successes"] / rule["applications"]
                rule["last_applied"] = datetime.now().isoformat()

                if success:
                    rule["action"] = action
                    rule["reason"] = reason

                rule_found = True
                logger.info(f"Updated rule: {condition[:50]}... (success_rate: {rule['success_rate']:.2f})")
                break

        # Добавляем новое правило
        if not rule_found:
            new_rule = {
                "condition": condition,
                "action": action,
                "reason": reason,
                "applications": 1,
                "successes": 1 if success else 0,
                "success_rate": 1.0 if success else 0.0,
                "first_learned": datetime.now().isoformat(),
                "last_applied": datetime.now().isoformat()
            }

            if "rules" not in data:
                data["rules"] = []

            data["rules"].append(new_rule)
            data["total_rules"] = len(data["rules"])

            logger.info(f"Learned new rule: {condition[:50]}...")

        self._save_json(self.rules_file, data)

    def find_solution(self, problem: str, context: Dict) -> Optional[Dict]:
        """
        Ищет решение для проблемы в памяти

        Args:
            problem: описание проблемы
            context: текущий контекст

        Returns:
            dict: найденное решение или None
        """
        data = self._load_json(self.patterns_file)

        best_match = None
        best_score = 0

        for pattern in data.get("patterns", []):
            # Проверяем похожесть проблемы
            if self._is_similar_problem(pattern["problem"], problem):
                # Проверяем похожесть контекста
                context_score = self._calculate_context_similarity(
                    pattern["context"], context
                )

                # Общий score = success_rate * context_similarity
                score = pattern["success_rate"] * context_score

                if score > best_score and pattern["success_rate"] > 0.5:
                    best_score = score
                    best_match = pattern

        if best_match:
            logger.info(f"Found solution for: {problem[:50]}... (score: {best_score:.2f})")
            return {
                "solution": best_match["solution"],
                "success_rate": best_match["success_rate"],
                "occurrences": best_match["occurrences"],
                "confidence": best_score
            }

        return None

    def find_applicable_rules(self, current_situation: str) -> List[Dict]:
        """
        Находит применимые правила для текущей ситуации

        Args:
            current_situation: описание текущей ситуации

        Returns:
            list: список применимых правил
        """
        data = self._load_json(self.rules_file)
        applicable_rules = []

        for rule in data.get("rules", []):
            if self._is_condition_met(rule["condition"], current_situation):
                if rule["success_rate"] > 0.5:  # Только успешные правила
                    applicable_rules.append({
                        "condition": rule["condition"],
                        "action": rule["action"],
                        "reason": rule["reason"],
                        "success_rate": rule["success_rate"],
                        "applications": rule["applications"]
                    })

        # Сортируем по success_rate
        applicable_rules.sort(key=lambda x: x["success_rate"], reverse=True)

        if applicable_rules:
            logger.info(f"Found {len(applicable_rules)} applicable rules")

        return applicable_rules

    def _is_similar_problem(self, problem1: str, problem2: str) -> bool:
        """Проверяет похожесть проблем"""
        # Простая проверка по ключевым словам
        words1 = set(problem1.lower().split())
        words2 = set(problem2.lower().split())

        # Если есть общие ключевые слова
        common = words1.intersection(words2)

        # Минимум 30% общих слов
        if len(common) >= min(len(words1), len(words2)) * 0.3:
            return True

        return False

    def _is_similar_condition(self, condition1: str, condition2: str) -> bool:
        """Проверяет похожесть условий"""
        return self._is_similar_problem(condition1, condition2)

    def _is_condition_met(self, condition: str, situation: str) -> bool:
        """Проверяет выполняется ли условие в текущей ситуации"""
        # Простая проверка - есть ли ключевые слова из условия в ситуации
        condition_words = set(condition.lower().split())
        situation_words = set(situation.lower().split())

        common = condition_words.intersection(situation_words)

        # Если хотя бы 50% слов условия есть в ситуации
        if len(common) >= len(condition_words) * 0.5:
            return True

        return False

    def _calculate_context_similarity(self, context1: Dict, context2: Dict) -> float:
        """Вычисляет похожесть контекстов"""
        if not context1 or not context2:
            return 0.5  # Нейтральная оценка если нет контекста

        score = 0
        total = 0

        # Сравниваем общие ключи
        for key in set(context1.keys()).union(context2.keys()):
            total += 1
            if key in context1 and key in context2:
                if context1[key] == context2[key]:
                    score += 1
                elif str(context1[key]).lower() in str(context2[key]).lower() or \
                     str(context2[key]).lower() in str(context1[key]).lower():
                    score += 0.5

        return score / total if total > 0 else 0.5

    def generate_learning_context(self) -> str:
        """
        Генерирует контекст обучения для агентов

        Returns:
            str: контекст с выученными паттернами и правилами
        """
        context = "## 🧠 ВЫУЧЕННЫЕ ПАТТЕРНЫ И ПРАВИЛА\n\n"

        # Загружаем паттерны
        patterns_data = self._load_json(self.patterns_file)
        patterns = patterns_data.get("patterns", [])

        # Топ-5 паттернов по success_rate
        top_patterns = sorted(
            [p for p in patterns if p["success_rate"] > 0.7],
            key=lambda x: x["success_rate"],
            reverse=True
        )[:5]

        if top_patterns:
            context += "### Проверенные решения (success rate > 70%)\n\n"
            for i, pattern in enumerate(top_patterns, 1):
                context += f"{i}. **Проблема:** {pattern['problem']}\n"
                context += f"   **Решение:** {pattern['solution']}\n"
                context += f"   **Success rate:** {pattern['success_rate']:.0%} ({pattern['occurrences']} раз)\n\n"

        # Загружаем правила
        rules_data = self._load_json(self.rules_file)
        rules = rules_data.get("rules", [])

        # Топ-5 правил по success_rate
        top_rules = sorted(
            [r for r in rules if r["success_rate"] > 0.7],
            key=lambda x: x["success_rate"],
            reverse=True
        )[:5]

        if top_rules:
            context += "### Проверенные правила (success rate > 70%)\n\n"
            for i, rule in enumerate(top_rules, 1):
                context += f"{i}. **Если:** {rule['condition']}\n"
                context += f"   **То делай:** {rule['action']}\n"
                context += f"   **Почему:** {rule['reason']}\n"
                context += f"   **Success rate:** {rule['success_rate']:.0%} ({rule['applications']} раз)\n\n"

        if not top_patterns and not top_rules:
            context += "*Пока нет выученных паттернов. Система только начинает обучение.*\n\n"

        return context

    def get_learning_statistics(self) -> Dict:
        """Возвращает статистику обучения"""
        patterns_data = self._load_json(self.patterns_file)
        rules_data = self._load_json(self.rules_file)

        patterns = patterns_data.get("patterns", [])
        rules = rules_data.get("rules", [])

        return {
            "total_patterns": len(patterns),
            "successful_patterns": len([p for p in patterns if p["success_rate"] > 0.7]),
            "total_rules": len(rules),
            "successful_rules": len([r for r in rules if r["success_rate"] > 0.7]),
            "average_pattern_success": sum(p["success_rate"] for p in patterns) / len(patterns) if patterns else 0,
            "average_rule_success": sum(r["success_rate"] for r in rules) / len(rules) if rules else 0
        }
