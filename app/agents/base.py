from openai import OpenAI, APIConnectionError, APITimeoutError, APIError
from flask import current_app
from app.utils.cache import cache
from app.utils.token_tracker import token_tracker
import logging
import time

class BaseAgent:
    def __init__(self):
        # Cache TTL in minutes (adjust based on how often content should refresh)
        self.cache_ttl_minutes = 1440  # 24 hours for explanations, 1 hour for quizzes

    def get_client(self):
        api_key = current_app.config.get('OPENAI_API_KEY')
        if not api_key:
            raise ValueError("OPENAI_API_KEY not found in configuration")
        # Increase default timeout to 60 seconds
        return OpenAI(api_key=api_key, timeout=60.0)

    def generate_response(self, system_prompt, user_prompt, response_model):
        # Create cache key based on prompt content to avoid duplicate API calls
        cache_key = (system_prompt, user_prompt, response_model.__name__)

        # Check if result is in cache
        cached_result = cache.get(*cache_key)
        if cached_result is not None:
            logging.info(f"Cache hit for {response_model.__name__}")
            return cached_result

        # Make API call if not in cache
        client = self.get_client()
        
        max_retries = 3
        retry_delay = 2
        
        for attempt in range(max_retries):
            try:
                completion = client.beta.chat.completions.parse(
                    model="gpt-4o-2024-08-06",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_prompt},
                    ],
                    response_format=response_model,
                )

                # Track token usage
                usage = completion.usage
                token_tracker.track_usage(
                    prompt_tokens=usage.prompt_tokens,
                    completion_tokens=usage.completion_tokens,
                    total_tokens=usage.total_tokens
                )

                result = completion.choices[0].message.parsed

                # Cache the result (different TTLs for different types of content)
                ttl = 60 if 'quiz' in system_prompt.lower() or 'exam' in system_prompt.lower() else 1440  # 1 hour for quizzes, 24 hours for explanations
                cache.set(ttl, value=result, *cache_key)

                logging.info(f"API call completed for {response_model.__name__}, tokens used: {usage.total_tokens}")

                return result

            except (APIConnectionError, APITimeoutError) as e:
                if attempt == max_retries - 1:
                    logging.error(f"OpenAI API persistent timeout/connection error: {e}")
                    raise
                logging.warning(f"OpenAI API timeout/connection error (attempt {attempt+1}/{max_retries}): {e}. Retrying in {retry_delay}s...")
                time.sleep(retry_delay)
                retry_delay *= 2
            except APIError as e:
                logging.error(f"OpenAI API error: {e}")
                raise
            except Exception as e:
                logging.error(f"Unexpected error during API call: {e}")
                raise
