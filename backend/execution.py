"""
Execution Layer - реальное выполнение и проверка кода
"""

import os
import json
import subprocess
import tempfile
import shutil
import logging
from typing import Dict, List, Optional, Tuple
from pathlib import Path

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class CodeExecutor:
    """Выполняет код и возвращает реальные результаты"""

    def __init__(self, project_path: str):
        self.project_path = project_path
        self.temp_dir = None

    def execute_code(self, code: str, language: str = "python") -> Dict:
        """
        Выполняет код и возвращает результат

        Args:
            code: исходный код
            language: язык программирования

        Returns:
            dict: результат выполнения
        """
        if language == "python":
            return self._execute_python(code)
        elif language == "javascript":
            return self._execute_javascript(code)
        else:
            return {
                "success": False,
                "error": f"Unsupported language: {language}"
            }

    def _execute_python(self, code: str) -> Dict:
        """Выполняет Python код"""
        try:
            # Создаём временный файл
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
                f.write(code)
                temp_file = f.name

            # Запускаем
            result = subprocess.run(
                ['python', temp_file],
                capture_output=True,
                text=True,
                timeout=30,
                encoding='utf-8',
                errors='replace'
            )

            # Удаляем временный файл
            os.unlink(temp_file)

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode
            }

        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": "Execution timeout (30s)",
                "stderr": "Process killed due to timeout"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "stderr": str(e)
            }

    def _execute_javascript(self, code: str) -> Dict:
        """Выполняет JavaScript код через Node.js"""
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False, encoding='utf-8') as f:
                f.write(code)
                temp_file = f.name

            result = subprocess.run(
                ['node', temp_file],
                capture_output=True,
                text=True,
                timeout=30,
                encoding='utf-8',
                errors='replace'
            )

            os.unlink(temp_file)

            return {
                "success": result.returncode == 0,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode
            }

        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": "Execution timeout (30s)",
                "stderr": "Process killed due to timeout"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "stderr": str(e)
            }

    def run_tests(self, test_file: str) -> Dict:
        """Запускает тесты"""
        try:
            # Пытаемся pytest
            result = subprocess.run(
                ['pytest', test_file, '-v', '--tb=short'],
                capture_output=True,
                text=True,
                timeout=60,
                encoding='utf-8',
                errors='replace'
            )

            return {
                "success": result.returncode == 0,
                "output": result.stdout,
                "errors": result.stderr,
                "returncode": result.returncode
            }

        except FileNotFoundError:
            # pytest не установлен, пробуем unittest
            try:
                result = subprocess.run(
                    ['python', '-m', 'unittest', test_file],
                    capture_output=True,
                    text=True,
                    timeout=60,
                    encoding='utf-8',
                    errors='replace'
                )

                return {
                    "success": result.returncode == 0,
                    "output": result.stdout,
                    "errors": result.stderr,
                    "returncode": result.returncode
                }
            except Exception as e:
                return {
                    "success": False,
                    "error": f"Failed to run tests: {e}"
                }

        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "error": "Tests timeout (60s)"
            }
        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def lint_code(self, code: str, language: str = "python") -> Dict:
        """Проверяет код линтером"""
        if language == "python":
            return self._lint_python(code)
        elif language == "javascript":
            return self._lint_javascript(code)
        else:
            return {"success": True, "issues": []}

    def _lint_python(self, code: str) -> Dict:
        """Линтинг Python кода"""
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.py', delete=False, encoding='utf-8') as f:
                f.write(code)
                temp_file = f.name

            # Пробуем flake8
            try:
                result = subprocess.run(
                    ['flake8', temp_file, '--max-line-length=120'],
                    capture_output=True,
                    text=True,
                    timeout=10,
                    encoding='utf-8',
                    errors='replace'
                )

                os.unlink(temp_file)

                issues = []
                if result.stdout:
                    for line in result.stdout.split('\n'):
                        if line.strip():
                            issues.append(line)

                return {
                    "success": len(issues) == 0,
                    "issues": issues,
                    "tool": "flake8"
                }

            except FileNotFoundError:
                # flake8 не установлен, пробуем pylint
                try:
                    result = subprocess.run(
                        ['pylint', temp_file, '--max-line-length=120'],
                        capture_output=True,
                        text=True,
                        timeout=10,
                        encoding='utf-8',
                        errors='replace'
                    )

                    os.unlink(temp_file)

                    return {
                        "success": result.returncode == 0,
                        "issues": result.stdout.split('\n') if result.stdout else [],
                        "tool": "pylint"
                    }

                except FileNotFoundError:
                    os.unlink(temp_file)
                    return {
                        "success": True,
                        "issues": [],
                        "warning": "No linter available (install flake8 or pylint)"
                    }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def _lint_javascript(self, code: str) -> Dict:
        """Линтинг JavaScript кода"""
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False, encoding='utf-8') as f:
                f.write(code)
                temp_file = f.name

            try:
                result = subprocess.run(
                    ['eslint', temp_file],
                    capture_output=True,
                    text=True,
                    timeout=10,
                    encoding='utf-8',
                    errors='replace'
                )

                os.unlink(temp_file)

                issues = []
                if result.stdout:
                    for line in result.stdout.split('\n'):
                        if line.strip():
                            issues.append(line)

                return {
                    "success": len(issues) == 0,
                    "issues": issues,
                    "tool": "eslint"
                }

            except FileNotFoundError:
                os.unlink(temp_file)
                return {
                    "success": True,
                    "issues": [],
                    "warning": "eslint not available"
                }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def check_syntax(self, code: str, language: str = "python") -> Dict:
        """Проверяет синтаксис кода"""
        if language == "python":
            return self._check_python_syntax(code)
        elif language == "javascript":
            return self._check_javascript_syntax(code)
        else:
            return {"valid": True}

    def _check_python_syntax(self, code: str) -> Dict:
        """Проверяет синтаксис Python"""
        try:
            compile(code, '<string>', 'exec')
            return {
                "valid": True,
                "message": "Syntax OK"
            }
        except SyntaxError as e:
            return {
                "valid": False,
                "error": str(e),
                "line": e.lineno,
                "offset": e.offset,
                "text": e.text
            }
        except Exception as e:
            return {
                "valid": False,
                "error": str(e)
            }

    def _check_javascript_syntax(self, code: str) -> Dict:
        """Проверяет синтаксис JavaScript"""
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False, encoding='utf-8') as f:
                f.write(code)
                temp_file = f.name

            result = subprocess.run(
                ['node', '--check', temp_file],
                capture_output=True,
                text=True,
                timeout=5,
                encoding='utf-8',
                errors='replace'
            )

            os.unlink(temp_file)

            return {
                "valid": result.returncode == 0,
                "error": result.stderr if result.returncode != 0 else None
            }

        except Exception as e:
            return {
                "valid": False,
                "error": str(e)
            }

    def install_dependencies(self, requirements_file: str) -> Dict:
        """Устанавливает зависимости"""
        try:
            if requirements_file.endswith('.txt'):
                # Python requirements
                result = subprocess.run(
                    ['pip', 'install', '-r', requirements_file],
                    capture_output=True,
                    text=True,
                    timeout=300,
                    encoding='utf-8',
                    errors='replace'
                )

                return {
                    "success": result.returncode == 0,
                    "output": result.stdout,
                    "errors": result.stderr
                }

            elif requirements_file.endswith('package.json'):
                # Node.js dependencies
                result = subprocess.run(
                    ['npm', 'install'],
                    capture_output=True,
                    text=True,
                    timeout=300,
                    cwd=os.path.dirname(requirements_file),
                    encoding='utf-8',
                    errors='replace'
                )

                return {
                    "success": result.returncode == 0,
                    "output": result.stdout,
                    "errors": result.stderr
                }

        except Exception as e:
            return {
                "success": False,
                "error": str(e)
            }

    def extract_errors(self, execution_result: Dict) -> List[Dict]:
        """
        Извлекает структурированные ошибки из результата выполнения

        Returns:
            list: список ошибок с типом, сообщением, строкой
        """
        errors = []

        if not execution_result.get("success"):
            stderr = execution_result.get("stderr", "")

            # Парсим Python traceback
            if "Traceback" in stderr:
                lines = stderr.split('\n')
                for i, line in enumerate(lines):
                    if 'File' in line and 'line' in line:
                        # Извлекаем номер строки
                        try:
                            line_num = int(line.split('line')[1].split(',')[0].strip())
                            error_type = lines[i+1].strip() if i+1 < len(lines) else "Unknown"

                            errors.append({
                                "type": "runtime_error",
                                "line": line_num,
                                "message": error_type,
                                "traceback": stderr
                            })
                        except:
                            pass

            # Общая ошибка если не распарсили
            if not errors and stderr:
                errors.append({
                    "type": "execution_error",
                    "message": stderr,
                    "traceback": stderr
                })

        return errors
