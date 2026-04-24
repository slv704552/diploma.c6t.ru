"""
AI Team Engine - Enhanced with Discussions and Personalities
"""

import os
import json
import logging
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
from config import *

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class AITeamEngine:
    """Главный движок AI команды с обсуждениями"""

    def __init__(self, websocket_callback=None):
        self.ws_callback = websocket_callback
        self.quality_control = QualityControl(
            min_iterations=MIN_ITERATIONS,
            max_iterations=MAX_ITERATIONS,
            quality_threshold=QUALITY_THRESHOLD
        )
        self.discussion = TeamDiscussion(websocket_callback=websocket_callback)
        self.current_project = None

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
        Запускает полный цикл разработки с обсуждениями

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
            # ЭТАП 1: ПЛАНИРОВАНИЕ
            # ============================================
            self.emit("agent_start", {
                "agent": "planner",
                "message": "🧠 Alex Chen (Planner) анализирует задачу..."
            })

            plan = run_planner(task)
            plan_formatted = format_agent_message("planner", plan, add_personality=True)
            self.save_artifact(project_id, "01_plan", plan_formatted)

            self.emit("agent_complete", {
                "agent": "planner",
                "message": "✅ План готов",
                "preview": plan[:500]
            })

            # ============================================
            # ОБСУЖДЕНИЕ: АРХИТЕКТУРНЫЙ ПОДХОД
            # ============================================
            arch_discussion = self.discussion.discuss_architecture_approach(plan)
            self.save_artifact(
                project_id,
                "01a_architecture_discussion",
                json.dumps(arch_discussion, indent=2, ensure_ascii=False)
            )

            # ============================================
            # ЭТАП 2: АРХИТЕКТУРА
            # ============================================
            self.emit("agent_start", {
                "agent": "architect",
                "message": "🏗️ Sarah Martinez (Architect) проектирует архитектуру..."
            })

            # Architect учитывает обсуждение
            arch_context = f"Обсуждение команды:\n{json.dumps(arch_discussion, indent=2, ensure_ascii=False)}"
            architecture = run_architect(plan, arch_context)
            arch_formatted = format_agent_message("architect", architecture, add_personality=True)
            self.save_artifact(project_id, "02_architecture", arch_formatted)

            self.emit("agent_complete", {
                "agent": "architect",
                "message": "✅ Архитектура готова",
                "preview": architecture[:500]
            })

            # ============================================
            # ОБСУЖДЕНИЕ: ВЫБОР ТЕХНОЛОГИЙ
            # ============================================
            # Извлекаем технологии из архитектуры (упрощённо)
            tech_options = ["React", "Vue", "Angular", "PostgreSQL", "MongoDB", "Redis"]
            tech_discussion = self.discussion.discuss_technology_choice(
                f"Проект: {task}\nАрхитектура: {architecture[:500]}",
                tech_options
            )
            self.save_artifact(
                project_id,
                "02a_technology_discussion",
                json.dumps(tech_discussion, indent=2, ensure_ascii=False)
            )

            # ============================================
            # ЭТАП 3: РАЗРАБОТКА + REVIEW ЦИКЛ
            # ============================================
            iteration = 0
            code = None
            review_result = None

            while iteration < MAX_ITERATIONS:
                self.emit("iteration_start", {
                    "iteration": iteration + 1,
                    "message": f"🔄 Итерация {iteration + 1}/{MAX_ITERATIONS}"
                })

                # --- Developer ---
                self.emit("agent_start", {
                    "agent": "developer",
                    "message": f"💻 Mike Johnson (Developer) пишет код (итерация {iteration + 1})..."
                })

                context = None
                if review_result:
                    quality = self.quality_control.evaluate_quality(review_result)
                    context = self.quality_control.generate_feedback(quality, iteration - 1)
                    context += f"\n\nREVIEW:\n{review_result['review']}"

                code = run_developer(architecture, context, iteration)
                code_formatted = format_agent_message("developer", code, add_personality=True)
                self.save_artifact(
                    project_id,
                    f"03_code_iter_{iteration:02d}",
                    code_formatted,
                    {"iteration": iteration}
                )

                self.emit("agent_complete", {
                    "agent": "developer",
                    "message": f"✅ Код написан (итерация {iteration + 1})",
                    "preview": code[:500]
                })

                # --- Reviewer ---
                self.emit("agent_start", {
                    "agent": "reviewer",
                    "message": f"🔍 Emma Wilson (Reviewer) проверяет код (итерация {iteration + 1})..."
                })

                review_result = run_reviewer(code, None, iteration)
                review_formatted = format_agent_message("reviewer", review_result["review"], add_personality=True)
                self.save_artifact(
                    project_id,
                    f"04_review_iter_{iteration:02d}",
                    review_formatted,
                    {"iteration": iteration, "status": review_result["status"]}
                )

                self.emit("agent_complete", {
                    "agent": "reviewer",
                    "message": f"✅ Review завершён: {review_result['status']}",
                    "preview": review_result["review"][:500]
                })

                # --- ГОЛОСОВАНИЕ КОМАНДЫ ---
                if iteration >= MIN_ITERATIONS - 1:  # Начинаем голосовать после минимума итераций
                    vote_result = self.discussion.review_and_vote(code, review_result["review"])
                    self.save_artifact(
                        project_id,
                        f"04a_vote_iter_{iteration:02d}",
                        json.dumps(vote_result, indent=2, ensure_ascii=False)
                    )

                    # Если команда проголосовала за продолжение
                    if vote_result["decision"] == "continue" and vote_result["approve_count"] >= 3:
                        logger.info("Team voted to continue - quality acceptable")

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
                "message": "🧪 David Kim (Tester) создаёт тесты..."
            })

            tests = run_tester(code, architecture)
            tests_formatted = format_agent_message("tester", tests, add_personality=True)
            self.save_artifact(project_id, "05_tests", tests_formatted)

            self.emit("agent_complete", {
                "agent": "tester",
                "message": "✅ Тесты готовы",
                "preview": tests[:500]
            })

            # ============================================
            # ФИНАЛ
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

            meta_path = os.path.join(PROJECTS_PATH, project_id, "metadata.json")
            with open(meta_path, "w", encoding="utf-8") as f:
                json.dump(final_metadata, f, indent=2, ensure_ascii=False)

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
