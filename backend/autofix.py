"""
Auto-Fix System - автоматическое исправление на основе runtime ошибок
"""

import os
import json
import logging
from typing import Dict, List, Optional
from datetime import datetime

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AutoFixer:
    """Автоматически исправляет код на основе реальных ошибок"""

    def __init__(self, executor, memory):
        self.executor = executor
        self.memory = memory
        self.fix_history = []

    def analyze_and_fix(self, code: str, execution_result: Dict, language: str = "python") -> Dict:
        """
        Анализирует ошибки выполнения и генерирует исправления

        Args:
            code: исходный код
            execution_result: результат выполнения
            language: язык программирования

        Returns:
            dict: анализ и предложения по исправлению
        """
        errors = self.executor.extract_errors(execution_result)

        if not errors:
            return {
                "needs_fix": False,
                "message": "No errors found"
            }

        # Классифицируем ошибки
        error_analysis = self._classify_errors(errors)

        # Ищем известные решения в памяти
        known_solutions = self._find_known_solutions(error_analysis)

        # Генерируем контекст для исправления
        fix_context = self._generate_fix_context(
            code=code,
            errors=errors,
            error_analysis=error_analysis,
            known_solutions=known_solutions
        )

        return {
            "needs_fix": True,
            "errors": errors,
            "error_analysis": error_analysis,
            "known_solutions": known_solutions,
            "fix_context": fix_context,
            "suggestions": self._generate_suggestions(error_analysis)
        }

    def _classify_errors(self, errors: List[Dict]) -> Dict:
        """Классифицирует ошибки по типам"""
        classification = {
            "syntax_errors": [],
            "import_errors": [],
            "name_errors": [],
            "type_errors": [],
            "attribute_errors": [],
            "index_errors": [],
            "key_errors": [],
            "value_errors": [],
            "runtime_errors": [],
            "other_errors": []
        }

        for error in errors:
            message = error.get("message", "").lower()

            if "syntaxerror" in message or "invalid syntax" in message:
                classification["syntax_errors"].append(error)
            elif "importerror" in message or "modulenotfounderror" in message:
                classification["import_errors"].append(error)
            elif "nameerror" in message:
                classification["name_errors"].append(error)
            elif "typeerror" in message:
                classification["type_errors"].append(error)
            elif "attributeerror" in message:
                classification["attribute_errors"].append(error)
            elif "indexerror" in message:
                classification["index_errors"].append(error)
            elif "keyerror" in message:
                classification["key_errors"].append(error)
            elif "valueerror" in message:
                classification["value_errors"].append(error)
            else:
                classification["runtime_errors"].append(error)

        return classification

    def _find_known_solutions(self, error_analysis: Dict) -> List[Dict]:
        """Ищет известные решения в памяти"""
        solutions = []

        # Загружаем паттерны решений из памяти
        patterns = self.memory._load_json(
            os.path.join(self.memory.memory_path, "error_patterns.json")
        ) if hasattr(self.memory, 'memory_path') else {}

        for error_type, errors in error_analysis.items():
            if errors and error_type in patterns:
                for pattern in patterns[error_type]:
                    solutions.append({
                        "error_type": error_type,
                        "pattern": pattern.get("pattern"),
                        "solution": pattern.get("solution"),
                        "success_rate": pattern.get("success_rate", 0)
                    })

        return solutions

    def _generate_fix_context(self, code: str, errors: List[Dict],
                              error_analysis: Dict, known_solutions: List[Dict]) -> str:
        """Генерирует контекст для Developer для исправления"""
        context = "## 🔴 РЕАЛЬНЫЕ ОШИБКИ ВЫПОЛНЕНИЯ\n\n"
        context += "Код был запущен и выдал следующие ошибки:\n\n"

        # Добавляем ошибки
        for i, error in enumerate(errors, 1):
            context += f"### Ошибка {i}\n"
            context += f"**Тип:** {error.get('type', 'unknown')}\n"
            if 'line' in error:
                context += f"**Строка:** {error['line']}\n"
            context += f"**Сообщение:**\n```\n{error.get('message', 'No message')}\n```\n\n"

        # Добавляем классификацию
        context += "## 📊 Классификация ошибок\n\n"
        for error_type, error_list in error_analysis.items():
            if error_list:
                context += f"- **{error_type}**: {len(error_list)} шт.\n"

        # Добавляем известные решения
        if known_solutions:
            context += "\n## 💡 Известные решения из памяти\n\n"
            for solution in known_solutions:
                context += f"### {solution['error_type']}\n"
                context += f"**Паттерн:** {solution['pattern']}\n"
                context += f"**Решение:** {solution['solution']}\n"
                context += f"**Success rate:** {solution['success_rate']:.0%}\n\n"

        # Добавляем инструкции
        context += "\n## ⚠️ КРИТИЧНО\n\n"
        context += "1. Это РЕАЛЬНЫЕ ошибки, не предположения\n"
        context += "2. Код был запущен и упал\n"
        context += "3. Исправь ИМЕННО эти ошибки\n"
        context += "4. После исправления код будет запущен снова\n"
        context += "5. Используй известные решения если они есть\n\n"

        return context

    def _generate_suggestions(self, error_analysis: Dict) -> List[str]:
        """Генерирует конкретные предложения по исправлению"""
        suggestions = []

        if error_analysis["import_errors"]:
            suggestions.append("Проверь импорты - возможно не установлены зависимости")
            suggestions.append("Добавь requirements.txt с нужными пакетами")

        if error_analysis["name_errors"]:
            suggestions.append("Проверь имена переменных - возможно опечатка или переменная не определена")

        if error_analysis["type_errors"]:
            suggestions.append("Проверь типы данных - возможно передаёшь неправильный тип")

        if error_analysis["attribute_errors"]:
            suggestions.append("Проверь атрибуты объектов - возможно объект не имеет такого атрибута")

        if error_analysis["index_errors"]:
            suggestions.append("Проверь индексы массивов - возможно выход за границы")

        if error_analysis["key_errors"]:
            suggestions.append("Проверь ключи словарей - возможно ключ не существует")

        if error_analysis["syntax_errors"]:
            suggestions.append("Исправь синтаксические ошибки - проверь скобки, двоеточия, отступы")

        return suggestions

    def save_fix_pattern(self, error_type: str, error_message: str,
                        solution: str, success: bool):
        """
        Сохраняет паттерн исправления в память

        Args:
            error_type: тип ошибки
            error_message: сообщение об ошибке
            solution: как исправили
            success: сработало ли исправление
        """
        patterns_file = os.path.join(
            getattr(self.memory, 'memory_path', 'memory'),
            "error_patterns.json"
        )

        patterns = {}
        if os.path.exists(patterns_file):
            try:
                with open(patterns_file, 'r', encoding='utf-8') as f:
                    patterns = json.load(f)
            except:
                patterns = {}

        if error_type not in patterns:
            patterns[error_type] = []

        # Ищем существующий паттерн
        pattern_found = False
        for pattern in patterns[error_type]:
            if pattern.get("pattern") == error_message:
                # Обновляем статистику
                total = pattern.get("total_attempts", 0) + 1
                successes = pattern.get("successes", 0) + (1 if success else 0)
                pattern["total_attempts"] = total
                pattern["successes"] = successes
                pattern["success_rate"] = successes / total
                pattern["last_used"] = datetime.now().isoformat()
                if success:
                    pattern["solution"] = solution
                pattern_found = True
                break

        # Добавляем новый паттерн
        if not pattern_found:
            patterns[error_type].append({
                "pattern": error_message,
                "solution": solution,
                "total_attempts": 1,
                "successes": 1 if success else 0,
                "success_rate": 1.0 if success else 0.0,
                "first_seen": datetime.now().isoformat(),
                "last_used": datetime.now().isoformat()
            })

        # Сохраняем
        os.makedirs(os.path.dirname(patterns_file), exist_ok=True)
        with open(patterns_file, 'w', encoding='utf-8') as f:
            json.dump(patterns, f, indent=2, ensure_ascii=False)

        logger.info(f"Saved fix pattern for {error_type}: {success}")

    def get_fix_statistics(self) -> Dict:
        """Возвращает статистику исправлений"""
        patterns_file = os.path.join(
            getattr(self.memory, 'memory_path', 'memory'),
            "error_patterns.json"
        )

        if not os.path.exists(patterns_file):
            return {
                "total_patterns": 0,
                "by_type": {}
            }

        try:
            with open(patterns_file, 'r', encoding='utf-8') as f:
                patterns = json.load(f)

            stats = {
                "total_patterns": sum(len(v) for v in patterns.values()),
                "by_type": {}
            }

            for error_type, pattern_list in patterns.items():
                total_attempts = sum(p.get("total_attempts", 0) for p in pattern_list)
                total_successes = sum(p.get("successes", 0) for p in pattern_list)

                stats["by_type"][error_type] = {
                    "patterns": len(pattern_list),
                    "total_attempts": total_attempts,
                    "total_successes": total_successes,
                    "success_rate": total_successes / total_attempts if total_attempts > 0 else 0
                }

            return stats

        except Exception as e:
            logger.error(f"Error loading fix statistics: {e}")
            return {
                "total_patterns": 0,
                "by_type": {},
                "error": str(e)
            }
