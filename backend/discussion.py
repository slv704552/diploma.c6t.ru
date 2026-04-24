"""
Team Discussion System - система обсуждений и принятия решений
"""

import logging
from typing import List, Dict, Optional
from agents.api_helper import call_claude
from backend.personalities import AGENT_PERSONALITIES, get_agent_opinion_style

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class TeamDiscussion:
    """Система обсуждений между агентами"""

    def __init__(self, websocket_callback=None):
        self.ws_callback = websocket_callback
        self.discussion_history = []

    def emit(self, event: str, data: Dict):
        """Отправляет событие в WebSocket"""
        if self.ws_callback:
            self.ws_callback(event, data)

    def discuss_technology_choice(self, context: str, options: List[str]) -> Dict:
        """
        Агенты обсуждают выбор технологий

        Args:
            context: контекст задачи
            options: варианты технологий

        Returns:
            dict: результат обсуждения с выбором
        """
        self.emit("discussion_start", {
            "topic": "Выбор технологий",
            "message": "💬 Команда обсуждает технологии..."
        })

        # Каждый агент высказывает мнение
        opinions = {}

        # Architect предлагает варианты
        architect_opinion = self._get_agent_opinion(
            "architect",
            f"Предложи 2-3 варианта технологий для: {context}\n\nВарианты: {', '.join(options)}\n\nОбоснуй каждый вариант.",
            "Какие технологии использовать?"
        )
        opinions["architect"] = architect_opinion

        # Developer комментирует с практической точки зрения
        developer_opinion = self._get_agent_opinion(
            "developer",
            f"Architect предложил:\n{architect_opinion}\n\nКакой вариант проще в разработке и поддержке?",
            "Практичность решения"
        )
        opinions["developer"] = developer_opinion

        # Reviewer оценивает с точки зрения качества
        reviewer_opinion = self._get_agent_opinion(
            "reviewer",
            f"Обсуждение:\nArchitect: {architect_opinion}\nDeveloper: {developer_opinion}\n\nОцени с точки зрения качества кода и безопасности.",
            "Качество и безопасность"
        )
        opinions["reviewer"] = reviewer_opinion

        # Tester думает о тестируемости
        tester_opinion = self._get_agent_opinion(
            "tester",
            f"Команда обсуждает:\n{architect_opinion}\n\nНасколько легко будет тестировать каждый вариант?",
            "Тестируемость"
        )
        opinions["tester"] = tester_opinion

        # Planner принимает финальное решение на основе всех мнений
        final_decision = self._get_agent_opinion(
            "planner",
            f"Команда высказала мнения:\n\nArchitect: {architect_opinion}\n\nDeveloper: {developer_opinion}\n\nReviewer: {reviewer_opinion}\n\nTester: {tester_opinion}\n\nПрими финальное решение. Какой вариант выбираем и почему?",
            "Финальное решение"
        )
        opinions["planner"] = final_decision

        self.emit("discussion_complete", {
            "topic": "Выбор технологий",
            "message": "✅ Команда пришла к решению",
            "decision": final_decision
        })

        return {
            "topic": "technology_choice",
            "opinions": opinions,
            "decision": final_decision
        }

    def discuss_architecture_approach(self, plan: str) -> Dict:
        """
        Агенты обсуждают архитектурный подход

        Args:
            plan: план от Planner

        Returns:
            dict: результат обсуждения
        """
        self.emit("discussion_start", {
            "topic": "Архитектурный подход",
            "message": "💬 Команда обсуждает архитектуру..."
        })

        opinions = {}

        # Architect предлагает архитектуру
        architect_proposal = self._get_agent_opinion(
            "architect",
            f"На основе плана:\n{plan}\n\nПредложи архитектурный подход (monolith/microservices/modular monolith). Обоснуй выбор.",
            "Предложение архитектуры"
        )
        opinions["architect"] = architect_proposal

        # Developer может не согласиться если overengineering
        developer_response = self._get_agent_opinion(
            "developer",
            f"Architect предлагает:\n{architect_proposal}\n\nЭто не overengineering? Может быть проще? Выскажи своё мнение.",
            "Практичность архитектуры"
        )
        opinions["developer"] = developer_response

        # Если есть разногласия - обсуждение
        if "проще" in developer_response.lower() or "overengineering" in developer_response.lower():
            # Architect защищает позицию
            architect_defense = self._get_agent_opinion(
                "architect",
                f"Developer говорит:\n{developer_response}\n\nЗащити свою позицию. Почему твой подход лучше?",
                "Защита архитектуры"
            )
            opinions["architect_defense"] = architect_defense

            # Planner выступает медиатором
            planner_mediation = self._get_agent_opinion(
                "planner",
                f"Architect: {architect_proposal}\n\nDeveloper: {developer_response}\n\nArchitect защищается: {architect_defense}\n\nНайди компромисс. Какое решение оптимально?",
                "Поиск компромисса"
            )
            opinions["planner_mediation"] = planner_mediation

        self.emit("discussion_complete", {
            "topic": "Архитектурный подход",
            "message": "✅ Команда согласовала архитектуру"
        })

        return {
            "topic": "architecture_approach",
            "opinions": opinions
        }

    def review_and_vote(self, code: str, review: str) -> Dict:
        """
        Команда голосует: продолжать разработку или доработать

        Args:
            code: код
            review: результат review

        Returns:
            dict: результат голосования
        """
        self.emit("discussion_start", {
            "topic": "Голосование по коду",
            "message": "🗳️ Команда голосует..."
        })

        votes = {}

        # Reviewer уже дал оценку
        votes["reviewer"] = {
            "vote": "approve" if "APPROVED" in review else "reject",
            "reason": "Результат code review"
        }

        # Developer голосует
        dev_vote = self._get_vote(
            "developer",
            f"Review:\n{review}\n\nТы согласен с reviewer? Голосуй: APPROVE или REJECT. Обоснуй.",
            "Голос Developer"
        )
        votes["developer"] = dev_vote

        # Tester голосует
        tester_vote = self._get_vote(
            "tester",
            f"Review:\n{review}\n\nС точки зрения тестирования: APPROVE или REJECT?",
            "Голос Tester"
        )
        votes["tester"] = tester_vote

        # Architect голосует
        architect_vote = self._get_vote(
            "architect",
            f"Review:\n{review}\n\nАрхитектура соблюдена? APPROVE или REJECT?",
            "Голос Architect"
        )
        votes["architect"] = architect_vote

        # Подсчёт голосов
        approve_count = sum(1 for v in votes.values() if v.get("vote") == "approve")
        reject_count = len(votes) - approve_count

        decision = "continue" if approve_count > reject_count else "rework"

        self.emit("discussion_complete", {
            "topic": "Голосование",
            "message": f"✅ Голосование завершено: {approve_count} за, {reject_count} против",
            "decision": decision
        })

        return {
            "topic": "code_vote",
            "votes": votes,
            "approve_count": approve_count,
            "reject_count": reject_count,
            "decision": decision
        }

    def _get_agent_opinion(self, agent_type: str, prompt: str, topic: str) -> str:
        """Получает мнение агента"""
        agent = AGENT_PERSONALITIES.get(agent_type, {})
        name = agent.get("name", agent_type)
        personality = agent.get("personality", "neutral")
        traits = agent.get("traits", [])
        style = get_agent_opinion_style(agent_type)

        system_prompt = f"""Ты {name}, {agent.get('role', 'Team Member')}.

Твоя личность: {personality}
Твои черты:
{chr(10).join(f"- {trait}" for trait in traits)}

Стиль общения: {agent.get('communication_style', 'neutral')}

Выражай своё мнение в соответствии со своей личностью.
Будь конкретным и обоснованным.
Если не согласен - аргументируй.
Если согласен - поддержи.

Формат ответа: краткое мнение (2-4 предложения).
"""

        self.emit("agent_thinking", {
            "agent": agent_type,
            "message": f"💭 {name} думает..."
        })

        opinion = call_claude(prompt, system_prompt, temperature=0.8, max_tokens=500)

        self.emit("agent_opinion", {
            "agent": agent_type,
            "name": name,
            "topic": topic,
            "opinion": opinion
        })

        return opinion

    def _get_vote(self, agent_type: str, prompt: str, topic: str) -> Dict:
        """Получает голос агента"""
        opinion = self._get_agent_opinion(agent_type, prompt, topic)

        # Парсим голос
        vote = "approve" if "APPROVE" in opinion.upper() else "reject"

        return {
            "vote": vote,
            "reason": opinion
        }
