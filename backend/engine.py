"""
AI Team Engine - Autonomous Edition
Полностью автономная система с памятью, обучением и внешней средой
"""

import os
import json
import logging
import time
from datetime import datetime
from typing import Dict, Optional

from agents.planner import run_planner
from agents.architect import run_architect
from agents.developer import run_developer
from agents.reviewer import run_reviewer
from agents.tester import run_tester
from backend.quality_control import QualityControl
from backend.discussion import TeamDiscussion
from backend.personalities import format_agent_message
from backend.memory import TeamMemory
from backend.external_env import ExternalEnvironment
from backend.self_improvement import SelfImprovement
from backend.autonomous import AutonomousMode
from config import *

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AITeamEngineAutonomous:
    """Автономный движок AI команды с памятью и обучением"""

    def __init__(self, websocket_callback=None):
        self.ws_callback = websocket_callback

        # Основные системы
        self.quality_control = QualityControl(
            min_iterations=MIN_ITERATIONS,
            max_iterations=MAX_ITERATIONS,
            quality_threshold=QUALITY_THRESHOLD
        )
        self.discussion = TeamDiscussion(websocket_callback=websocket_callback)

        # Новые системы
        self.memory = TeamMemory(memory_path=MEMORY_PATH)
        self.external_env = ExternalEnvironment()
        self.self_improvement = SelfImprovement(memory_path=MEMORY_PATH)
        self.autonomous = AutonomousMode(
            self.memory,
            self.external_env,
            self.self_improvement
        )

        self.current_project = None
        self.projects_completed = 0

    def emit(self, event: str, data: Dict):
        """Отправляет событие в WebSocket"""
        if self.ws_callback:
            self.ws_callback(event, data)
        logger.info(f"Event: {event} - {data.get('message', '')}")

    def save_artifact(self, project_id: str, stage: str, content: str, metadata: Dict = None):
        """Сохраняет артефакт этапа"""
        project_path = os.path.join(PROJECTS_PATH, project_id)
        os.makedirs(project_path, exist_ok=True)

        file_path = os.path.join(project_path, f"{stage}.txt")
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(content)

        if metadata:
            meta_path = os.path.join(project_path, f"{stage}_meta.json")
            with open(meta_path, "w", encoding="utf-8") as f:
                json.dump(metadata, f, indent=2, ensure_ascii=False)

        logger.info(f"Saved: {file_path}")

    def run_project(self, task: str, project_id: Optional[str] = None) -> Dict:
        """
        Запускает проект с использованием всех систем

        Args:
            task: описание задачи
            project_id: ID проекта

        Returns:
            dict: результат работы
        """
        if not project_id:
            project_id = f"project_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

        self.current_project = project_id

        self.emit("project_start", {
            "project_id": project_id,
            "task": task,
            "message": f"🚀 Начинаем проект: {project_id}"
        })

        try:
            # ============================================
            # ПОДГОТОВКА: Загружаем знания
            # ============================================

            # Контекст из памяти
            memory_context = self.memory.generate_context_for_agent("planner", task)

            # Контекст из self-improvement
            improvement_context = self.self_improvement.generate_improvement_context()

            # Исследование внешней среды
            if ENABLE_WEB_SEARCH:
                self.emit("research_start", {
                    "message": "🔍 Команда исследует актуальную информацию..."
                })

                research = self.external_env.search_documentation("general", task[:100])
                self.save_artifact(project_id, "00_research", research)

            # ============================================
            # ЭТАП 1: ПЛАНИРОВАНИЕ (с контекстом)
            # ============================================
            self.emit("agent_start", {
                "agent": "planner",
                "message": "🧠 Alex Chen анализирует задачу с учётом прошлого опыта..."
            })

            full_context = f"{memory_context}\n{improvement_context}\n\nЗадача: {task}"
            plan = run_planner(full_context)
            plan_formatted = format_agent_message("planner", plan, add_personality=True)
            self.save_artifact(project_id, "01_plan", plan_formatted)

            self.emit("agent_complete", {
                "agent": "planner",
                "message": "✅ План готов (с учётом lessons learned)",
                "preview": plan[:500]
            })

            # ============================================
            # ОБСУЖДЕНИЕ: АРХИТЕКТУРА
            # ============================================
            arch_discussion = self.discussion.discuss_architecture_approach(plan)
            self.save_artifact(
                project_id,
                "01a_architecture_discussion",
                json.dumps(arch_discussion, indent=2, ensure_ascii=False)
            )

            # ============================================
            # ЭТАП 2: АРХИТЕКТУРА (с исследованием)
            # ============================================
            self.emit("agent_start", {
                "agent": "architect",
                "message": "🏗️ Sarah Martinez проектирует архитектуру..."
            })

            # Architect исследует паттерны
            if ENABLE_WEB_SEARCH:
                arch_research = self.external_env.research_architecture_pattern("microservices vs monolith")
                arch_context = f"Обсуждение:\n{json.dumps(arch_discussion, indent=2)}\n\nИсследование:\n{arch_research}"
            else:
                arch_context = f"Обсуждение:\n{json.dumps(arch_discussion, indent=2)}"

            architecture = run_architect(plan, arch_context)
            arch_formatted = format_agent_message("architect", architecture, add_personality=True)
            self.save_artifact(project_id, "02_architecture", arch_formatted)

            self.emit("agent_complete", {
                "agent": "architect",
                "message": "✅ Архитектура готова",
                "preview": architecture[:500]
            })

            # ============================================
            # ЭТАП 3: РАЗРАБОТКА + REVIEW ЦИКЛ
            # ============================================
            iteration = 0
            code = None
            review_result = None
            artifacts = {}

            while iteration < MAX_ITERATIONS:
                self.emit("iteration_start", {
                    "iteration": iteration + 1,
                    "message": f"🔄 Итерация {iteration + 1}/{MAX_ITERATIONS}"
                })

                # --- Developer (с контекстом памяти) ---
                self.emit("agent_start", {
                    "agent": "developer",
                    "message": f"💻 Mike Johnson пишет код (итерация {iteration + 1})..."
                })

                dev_context = self.memory.generate_context_for_agent("developer", task)

                if review_result:
                    quality = self.quality_control.evaluate_quality(review_result)
                    feedback = self.quality_control.generate_feedback(quality, iteration - 1)
                    dev_context += f"\n\n{feedback}\n\nREVIEW:\n{review_result['review']}"

                code = run_developer(architecture, dev_context, iteration)
                code_formatted = format_agent_message("developer", code, add_personality=True)
                self.save_artifact(
                    project_id,
                    f"03_code_iter_{iteration:02d}",
                    code_formatted,
                    {"iteration": iteration}
                )
                artifacts[f"code_{iteration}"] = code

                self.emit("agent_complete", {
                    "agent": "developer",
                    "message": f"✅ Код написан (итерация {iteration + 1})",
                    "preview": code[:500]
                })

                # --- Reviewer (с контекстом безопасности) ---
                self.emit("agent_start", {
                    "agent": "reviewer",
                    "message": f"🔍 Emma Wilson проверяет код (итерация {iteration + 1})..."
                })

                review_context = self.memory.generate_context_for_agent("reviewer", task)

                if ENABLE_WEB_SEARCH and iteration == 0:
                    # Первая итерация - ищем security best practices
                    security_info = self.external_env.get_best_practices("general", "security")
                    review_context += f"\n\nSecurity Best Practices:\n{security_info}"

                review_result = run_reviewer(code, review_context, iteration)
                review_formatted = format_agent_message("reviewer", review_result["review"], add_personality=True)
                self.save_artifact(
                    project_id,
                    f"04_review_iter_{iteration:02d}",
                    review_formatted,
                    {"iteration": iteration, "status": review_result["status"]}
                )
                artifacts[f"review_{iteration}"] = review_result["review"]

                self.emit("agent_complete", {
                    "agent": "reviewer",
                    "message": f"✅ Review завершён: {review_result['status']}",
                    "preview": review_result["review"][:500]
                })

                # --- ГОЛОСОВАНИЕ ---
                if iteration >= MIN_ITERATIONS - 1:
                    vote_result = self.discussion.review_and_vote(code, review_result["review"])
                    self.save_artifact(
                        project_id,
                        f"04a_vote_iter_{iteration:02d}",
                        json.dumps(vote_result, indent=2, ensure_ascii=False)
                    )

                # --- Quality Control ---
                quality = self.quality_control.evaluate_quality(review_result)

                self.emit("quality_update", {
                    "iteration": iteration + 1,
                    "score": quality["overall_score"],
                    "status": quality["status"],
                    "scores": quality["scores"]
                })

                should_continue, reason = self.quality_control.should_continue(iteration, quality)

                self.emit("iteration_complete", {
                    "iteration": iteration + 1,
                    "quality": quality["overall_score"],
                    "continue": should_continue,
                    "reason": reason
                })

                iteration += 1

                if not should_continue:
                    logger.info(f"Stopping: {reason}")
                    break

            # ============================================
            # ЭТАП 4: ТЕСТИРОВАНИЕ
            # ============================================
            self.emit("agent_start", {
                "agent": "tester",
                "message": "🧪 David Kim создаёт тесты..."
            })

            test_context = self.memory.generate_context_for_agent("tester", task)
            tests = run_tester(code, architecture, test_context)
            tests_formatted = format_agent_message("tester", tests, add_personality=True)
            self.save_artifact(project_id, "05_tests", tests_formatted)

            self.emit("agent_complete", {
                "agent": "tester",
                "message": "✅ Тесты готовы",
                "preview": tests[:500]
            })

            # ============================================
            # АНАЛИЗ И ОБУЧЕНИЕ
            # ============================================
            summary = self.quality_control.get_summary()

            final_metadata = {
                "project_id": project_id,
                "task": task,
                "created_at": datetime.now().isoformat(),
                "total_iterations": iteration,
                "final_quality": quality["overall_score"],
                "summary": summary,
                "status": "completed"
            }

            # Сохраняем метаданные
            meta_path = os.path.join(PROJECTS_PATH, project_id, "metadata.json")
            with open(meta_path, "w", encoding="utf-8") as f:
                json.dump(final_metadata, f, indent=2, ensure_ascii=False)

            # ОБУЧЕНИЕ: Анализируем проект
            if ENABLE_LEARNING:
                self.emit("learning_start", {
                    "message": "🧠 Система анализирует проект и учится..."
                })

                analysis = self.self_improvement.analyze_project(
                    project_id,
                    final_metadata,
                    artifacts
                )

                # Обновляем память
                self.memory.analyze_project_results(project_id, final_metadata)

                # Обновляем автономное состояние
                if AUTONOMOUS_MODE:
                    self.autonomous.update_after_project(project_id, final_metadata, analysis)

                # Применяем улучшения каждые N проектов
                self.projects_completed += 1
                if AUTO_APPLY_IMPROVEMENTS and self.projects_completed % ANALYSIS_FREQUENCY == 0:
                    improvements = self.self_improvement.apply_improvements()

                    self.emit("improvements_applied", {
                        "message": f"✨ Применены улучшения на основе {ANALYSIS_FREQUENCY} проектов",
                        "improvements": improvements
                    })

            self.emit("project_complete", {
                "project_id": project_id,
                "message": f"🎉 Проект завершён!",
                "iterations": iteration,
                "quality": quality["overall_score"],
                "summary": summary
            })

            return {
                "success": True,
                "project_id": project_id,
                "iterations": iteration,
                "quality": quality,
                "summary": summary
            }

        except Exception as e:
            logger.error(f"Project error: {str(e)}", exc_info=True)

            self.emit("project_error", {
                "project_id": project_id,
                "error": str(e),
                "message": f"❌ Ошибка: {str(e)}"
            })

            return {
                "success": False,
                "project_id": project_id,
                "error": str(e)
            }

    def run_autonomous_loop(self):
        """Запускает автономный цикл работы"""
        logger.info("Starting autonomous loop...")

        while self.autonomous.should_continue():
            # Генерируем задачу
            task = self.autonomous.generate_task()

            self.emit("autonomous_task_generated", {
                "message": f"🤖 Автономная система сгенерировала задачу",
                "task": task[:200]
            })

            # Выполняем проект
            result = self.run_project(task)

            # Пауза между проектами
            if AUTONOMOUS_PAUSE_BETWEEN > 0:
                logger.info(f"Pausing for {AUTONOMOUS_PAUSE_BETWEEN}s...")
                time.sleep(AUTONOMOUS_PAUSE_BETWEEN)

        logger.info("Autonomous loop finished")
