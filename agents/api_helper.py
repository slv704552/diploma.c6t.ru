"""
API Helper - реальные вызовы Claude API через OmniRoute
"""

import anthropic
import os
import time
import logging
from config import MODEL, MAX_TOKENS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class ClaudeAPI:
    """Класс для работы с Claude API"""

    def __init__(self):
        self.client = anthropic.Anthropic(
            api_key=os.environ.get("ANTHROPIC_AUTH_TOKEN"),
            base_url=os.environ.get("ANTHROPIC_BASE_URL", "http://localhost:20128")
        )
        self.model = os.environ.get("ANTHROPIC_MODEL", MODEL)
        logger.info(f"ClaudeAPI initialized: base_url={os.environ.get('ANTHROPIC_BASE_URL', 'http://localhost:20128/v1')}, model={self.model}")

    def call(self, prompt, system_prompt=None, max_tokens=MAX_TOKENS, temperature=0.7):
        """
        Базовый вызов Claude API

        Args:
            prompt: текст запроса
            system_prompt: системный промпт
            max_tokens: максимум токенов
            temperature: температура (0-1)

        Returns:
            str: ответ от Claude
        """
        try:
            kwargs = {
                "model": self.model,
                "max_tokens": max_tokens,
                "temperature": temperature,
                "messages": [{"role": "user", "content": prompt}]
            }

            if system_prompt:
                kwargs["system"] = system_prompt

            response = self.client.messages.create(**kwargs)

            # Логирование
            usage = response.usage
            logger.info(f"API call: input={usage.input_tokens}, output={usage.output_tokens}")

            return response.content[0].text

        except Exception as e:
            logger.error(f"API error: {str(e)}")
            raise

    def call_with_retry(self, prompt, system_prompt=None, max_retries=3, **kwargs):
        """
        Вызов с автоматическими повторами
        """
        for attempt in range(max_retries):
            try:
                return self.call(prompt, system_prompt, **kwargs)
            except Exception as e:
                if attempt < max_retries - 1:
                    wait_time = 2 ** attempt
                    logger.warning(f"Retry {attempt + 1}/{max_retries} after {wait_time}s")
                    time.sleep(wait_time)
                else:
                    raise

    def call_streaming(self, prompt, system_prompt=None, callback=None):
        """
        Потоковый вызов с callback для каждого чанка
        """
        try:
            kwargs = {
                "model": self.model,
                "max_tokens": MAX_TOKENS,
                "messages": [{"role": "user", "content": prompt}],
                "stream": True
            }

            if system_prompt:
                kwargs["system"] = system_prompt

            full_response = ""

            with self.client.messages.stream(**kwargs) as stream:
                for text in stream.text_stream:
                    full_response += text
                    if callback:
                        callback(text)

            return full_response

        except Exception as e:
            logger.error(f"Streaming error: {str(e)}")
            raise


# Глобальный экземпляр
api = ClaudeAPI()


def call_claude(prompt, system_prompt=None, **kwargs):
    """Удобная функция для быстрого вызова"""
    return api.call_with_retry(prompt, system_prompt, **kwargs)


def call_claude_streaming(prompt, system_prompt=None, callback=None):
    """Удобная функция для потокового вызова"""
    return api.call_streaming(prompt, system_prompt, callback)
