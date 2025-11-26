"""
DeepSeek API Wrapper for OpenAI compatibility.
This module provides a wrapper to use DeepSeek API with OpenAI-like interface.
"""

import openai
import time
from typing import Dict, List, Optional, Any
from utils import deepseek_api_key, deepseek_base_url, deepseek_model, model_params

class DeepSeekAPI:
    def __init__(self):
        """Initialize DeepSeek API with OpenAI compatibility."""
        # Configure OpenAI library to use DeepSeek endpoint
        openai.api_key = deepseek_api_key
        openai.api_base = deepseek_base_url + "/v1"  # DeepSeek uses OpenAI-compatible endpoint

        self.model = deepseek_model
        self.default_params = model_params.copy()

        # Rate limiting
        self.last_request_time = 0
        self.min_request_interval = 0.1  # Minimum time between requests (seconds)

        print(f"🚀 DeepSeek API wrapper initialized")
        print(f"   Model: {self.model}")
        print(f"   Endpoint: {openai.api_base}")

    def _rate_limit(self):
        """Implement rate limiting to avoid API throttling."""
        current_time = time.time()
        time_since_last = current_time - self.last_request_time

        if time_since_last < self.min_request_interval:
            time.sleep(self.min_request_interval - time_since_last)

        self.last_request_time = time.time()

    def chat_completion(self,
                        messages: List[Dict[str, str]],
                        temperature: Optional[float] = None,
                        max_tokens: Optional[int] = None,
                        **kwargs) -> Dict[str, Any]:
        """
        Create a chat completion using DeepSeek API.

        Args:
            messages: List of message dictionaries with 'role' and 'content'
            temperature: Sampling temperature (0-2)
            max_tokens: Maximum tokens to generate
            **kwargs: Additional parameters

        Returns:
            API response dictionary
        """
        self._rate_limit()

        # Prepare parameters
        params = self.default_params.copy()
        if temperature is not None:
            params['temperature'] = temperature
        if max_tokens is not None:
            params['max_tokens'] = max_tokens

        # Update with any additional kwargs
        params.update(kwargs)

        # Ensure model is set to DeepSeek
        params['model'] = self.model

        try:
            # Use OpenAI library with DeepSeek endpoint
            response = openai.ChatCompletion.create(
                messages=messages,
                **params
            )

            # Log token usage for cost tracking
            if 'usage' in response:
                usage = response['usage']
                print(f"📊 Tokens used - Prompt: {usage.get('prompt_tokens', 0)}, "
                      f"Completion: {usage.get('completion_tokens', 0)}, "
                      f"Total: {usage.get('total_tokens', 0)}")

            return response

        except openai.error.RateLimitError as e:
            print(f"⚠️ Rate limit hit, waiting 5 seconds...")
            time.sleep(5)
            return self.chat_completion(messages, temperature, max_tokens, **kwargs)

        except openai.error.APIError as e:
            print(f"❌ API Error: {e}")
            # Fallback or retry logic
            raise

        except Exception as e:
            print(f"❌ Unexpected error: {e}")
            raise

    def completion(self,
                  prompt: str,
                  temperature: Optional[float] = None,
                  max_tokens: Optional[int] = None,
                  **kwargs) -> Dict[str, Any]:
        """
        Create a text completion using DeepSeek API.
        Converts to chat format for compatibility.

        Args:
            prompt: The prompt text
            temperature: Sampling temperature
            max_tokens: Maximum tokens to generate
            **kwargs: Additional parameters

        Returns:
            API response dictionary
        """
        # Convert to chat format for DeepSeek
        messages = [
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt}
        ]

        response = self.chat_completion(messages, temperature, max_tokens, **kwargs)

        # Format response to match completion API
        if 'choices' in response and len(response['choices']) > 0:
            # Extract the message content
            content = response['choices'][0]['message']['content']

            # Reformat to match completion API response
            response['choices'][0]['text'] = content

        return response

    def generate_embedding(self, text: str) -> List[float]:
        """
        Generate text embedding using DeepSeek API.

        Args:
            text: Text to embed

        Returns:
            Embedding vector
        """
        # Note: DeepSeek may not have a dedicated embedding endpoint
        # This is a placeholder - you may need to use a different service
        # or implement a workaround

        try:
            response = openai.Embedding.create(
                model="text-embedding-ada-002",  # Use a compatible embedding model
                input=text
            )
            return response['data'][0]['embedding']
        except:
            # Fallback: Use a simple hash-based embedding for testing
            import hashlib
            import numpy as np

            # Generate deterministic pseudo-embedding from text
            hash_obj = hashlib.sha256(text.encode())
            hash_bytes = hash_obj.digest()

            # Convert to normalized float vector
            embedding = np.frombuffer(hash_bytes, dtype=np.uint8).astype(np.float32)
            embedding = embedding[:1536] if len(embedding) >= 1536 else np.pad(embedding, (0, 1536 - len(embedding)))
            embedding = (embedding - 128) / 128  # Normalize to [-1, 1]

            return embedding.tolist()

# Global instance
deepseek_api = DeepSeekAPI()

# Monkey-patch OpenAI functions for compatibility
original_create = openai.ChatCompletion.create

def patched_chat_create(**kwargs):
    """Patched version of OpenAI ChatCompletion.create that uses DeepSeek."""
    # Remove 'model' if it's GPT-3.5 or GPT-4 and replace with DeepSeek
    if 'model' in kwargs and ('gpt' in kwargs['model'].lower()):
        kwargs['model'] = deepseek_model

    # Set the API base for this request
    openai.api_base = deepseek_base_url + "/v1"
    openai.api_key = deepseek_api_key

    return original_create(**kwargs)

# Apply the patch
openai.ChatCompletion.create = patched_chat_create

print("✅ DeepSeek API wrapper loaded and OpenAI compatibility patched")