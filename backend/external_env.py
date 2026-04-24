"""
External Environment - доступ к внешнему миру
"""

import os
import logging
import requests
from typing import Dict, List, Optional

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ExternalEnvironment:
    """Доступ к внешним источникам информации"""

    def __init__(self):
        self.tavily_api_key = os.environ.get("TAVILY_API_KEY")
        self.github_token = os.environ.get("GITHUB_TOKEN")

    def search_web(self, query: str, max_results: int = 5) -> List[Dict]:
        """
        Поиск в интернете через Tavily

        Args:
            query: поисковый запрос
            max_results: максимум результатов

        Returns:
            list: результаты поиска
        """
        if not self.tavily_api_key:
            logger.warning("Tavily API key not set, using mock results")
            return self._mock_search_results(query)

        try:
            response = requests.post(
                "https://api.tavily.com/search",
                json={
                    "api_key": self.tavily_api_key,
                    "query": query,
                    "max_results": max_results,
                    "search_depth": "advanced"
                },
                timeout=10
            )

            if response.status_code == 200:
                data = response.json()
                return data.get("results", [])
            else:
                logger.error(f"Tavily API error: {response.status_code}")
                return []

        except Exception as e:
            logger.error(f"Search error: {e}")
            return []

    def _mock_search_results(self, query: str) -> List[Dict]:
        """Mock результаты для тестирования без API ключа"""
        return [
            {
                "title": f"Documentation for {query}",
                "url": f"https://docs.example.com/{query.replace(' ', '-')}",
                "content": f"Official documentation and best practices for {query}",
                "score": 0.95
            },
            {
                "title": f"{query} Tutorial",
                "url": f"https://tutorial.example.com/{query.replace(' ', '-')}",
                "content": f"Step-by-step tutorial for implementing {query}",
                "score": 0.85
            }
        ]

    def search_documentation(self, technology: str, topic: str) -> str:
        """
        Ищет документацию по технологии

        Args:
            technology: название технологии
            topic: тема

        Returns:
            str: найденная информация
        """
        query = f"{technology} {topic} documentation best practices"
        results = self.search_web(query, max_results=3)

        if not results:
            return f"Документация для {technology} не найдена"

        summary = f"## Документация: {technology} - {topic}\n\n"

        for i, result in enumerate(results, 1):
            summary += f"### {i}. {result['title']}\n"
            summary += f"**URL:** {result['url']}\n"
            summary += f"{result['content']}\n\n"

        return summary

    def search_stackoverflow(self, problem: str) -> str:
        """
        Ищет решения на Stack Overflow

        Args:
            problem: описание проблемы

        Returns:
            str: найденные решения
        """
        query = f"site:stackoverflow.com {problem}"
        results = self.search_web(query, max_results=3)

        if not results:
            return "Решения не найдены"

        summary = f"## Stack Overflow: {problem}\n\n"

        for i, result in enumerate(results, 1):
            summary += f"### {i}. {result['title']}\n"
            summary += f"**URL:** {result['url']}\n"
            summary += f"{result['content']}\n\n"

        return summary

    def search_github_examples(self, technology: str, use_case: str) -> str:
        """
        Ищет примеры на GitHub

        Args:
            technology: технология
            use_case: use case

        Returns:
            str: найденные примеры
        """
        query = f"site:github.com {technology} {use_case} example"
        results = self.search_web(query, max_results=3)

        if not results:
            return "Примеры не найдены"

        summary = f"## GitHub Examples: {technology} - {use_case}\n\n"

        for i, result in enumerate(results, 1):
            summary += f"### {i}. {result['title']}\n"
            summary += f"**URL:** {result['url']}\n"
            summary += f"{result['content']}\n\n"

        return summary

    def get_latest_version(self, package: str) -> str:
        """
        Получает последнюю версию пакета

        Args:
            package: название пакета

        Returns:
            str: информация о версии
        """
        query = f"{package} latest version npm pypi"
        results = self.search_web(query, max_results=2)

        if not results:
            return f"Информация о {package} не найдена"

        return f"**{package}:** {results[0]['content']}"

    def search_security_vulnerabilities(self, technology: str) -> str:
        """
        Ищет известные уязвимости

        Args:
            technology: технология

        Returns:
            str: информация об уязвимостях
        """
        query = f"{technology} security vulnerabilities CVE"
        results = self.search_web(query, max_results=3)

        if not results:
            return f"Уязвимости для {technology} не найдены"

        summary = f"## Security: {technology}\n\n"

        for i, result in enumerate(results, 1):
            summary += f"### {i}. {result['title']}\n"
            summary += f"{result['content']}\n\n"

        return summary

    def research_architecture_pattern(self, pattern: str) -> str:
        """
        Исследует архитектурный паттерн

        Args:
            pattern: название паттерна

        Returns:
            str: информация о паттерне
        """
        query = f"{pattern} architecture pattern pros cons when to use"
        results = self.search_web(query, max_results=3)

        if not results:
            return f"Информация о {pattern} не найдена"

        summary = f"## Architecture Pattern: {pattern}\n\n"

        for i, result in enumerate(results, 1):
            summary += f"### {i}. {result['title']}\n"
            summary += f"{result['content']}\n\n"

        return summary

    def get_best_practices(self, technology: str, category: str) -> str:
        """
        Получает best practices

        Args:
            technology: технология
            category: категория (security/performance/testing)

        Returns:
            str: best practices
        """
        query = f"{technology} {category} best practices 2026"
        results = self.search_web(query, max_results=3)

        if not results:
            return f"Best practices для {technology} не найдены"

        summary = f"## Best Practices: {technology} - {category}\n\n"

        for i, result in enumerate(results, 1):
            summary += f"### {i}. {result['title']}\n"
            summary += f"{result['content']}\n\n"

        return summary

    def research_for_agent(self, agent_type: str, context: str) -> str:
        """
        Проводит исследование для конкретного агента

        Args:
            agent_type: тип агента
            context: контекст задачи

        Returns:
            str: результаты исследования
        """
        if agent_type == "planner":
            # Planner ищет похожие проекты и подходы
            return self.search_web(f"how to build {context} architecture approach", max_results=3)

        elif agent_type == "architect":
            # Architect ищет архитектурные паттерны
            return self.research_architecture_pattern(context)

        elif agent_type == "developer":
            # Developer ищет примеры кода
            return self.search_github_examples(context, "implementation")

        elif agent_type == "reviewer":
            # Reviewer ищет security best practices
            return self.get_best_practices(context, "security")

        elif agent_type == "tester":
            # Tester ищет testing strategies
            return self.get_best_practices(context, "testing")

        return ""

    def get_current_trends(self, technology: str) -> str:
        """
        Получает текущие тренды

        Args:
            technology: технология

        Returns:
            str: информация о трендах
        """
        query = f"{technology} trends 2026 what's new"
        results = self.search_web(query, max_results=3)

        if not results:
            return f"Тренды для {technology} не найдены"

        summary = f"## Trends 2026: {technology}\n\n"

        for i, result in enumerate(results, 1):
            summary += f"### {i}. {result['title']}\n"
            summary += f"{result['content']}\n\n"

        return summary
