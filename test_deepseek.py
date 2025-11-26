#!/usr/bin/env python
"""
Test script to verify DeepSeek API integration with Generative Agents
"""

import sys
import os

# Add backend_server to path
sys.path.append('reverie/backend_server')
sys.path.append('reverie/backend_server/persona/prompt_template')

# Test 1: Import and configuration test
print("=" * 60)
print("🧪 TEST 1: Import and Configuration")
print("=" * 60)

try:
    from utils import deepseek_api_key, deepseek_base_url, deepseek_model
    print(f"✅ Utils imported successfully")
    print(f"   API Key: {deepseek_api_key[:20]}...")
    print(f"   Base URL: {deepseek_base_url}")
    print(f"   Model: {deepseek_model}")
except Exception as e:
    print(f"❌ Failed to import utils: {e}")
    exit(1)

# Test 2: DeepSeek wrapper test
print("\n" + "=" * 60)
print("🧪 TEST 2: DeepSeek Wrapper")
print("=" * 60)

try:
    from deepseek_wrapper import deepseek_api
    print("✅ DeepSeek wrapper imported successfully")
except Exception as e:
    print(f"❌ Failed to import DeepSeek wrapper: {e}")

# Test 3: OpenAI library configuration
print("\n" + "=" * 60)
print("🧪 TEST 3: OpenAI Library Configuration")
print("=" * 60)

try:
    import openai
    print(f"✅ OpenAI library version: {openai.__version__}")
    print(f"   API Base: {openai.api_base if hasattr(openai, 'api_base') else 'Not set'}")
except Exception as e:
    print(f"❌ Failed to configure OpenAI library: {e}")

# Test 4: Simple API call test
print("\n" + "=" * 60)
print("🧪 TEST 4: Simple API Call")
print("=" * 60)

try:
    from gpt_structure import ChatGPT_single_request

    test_prompt = "Hello! Please respond with a simple greeting. This is a test message."
    print(f"📝 Test prompt: {test_prompt}")
    print("⏳ Making API call to DeepSeek...")

    response = ChatGPT_single_request(test_prompt)
    print(f"✅ Response received: {response[:100]}...")

except Exception as e:
    print(f"❌ API call failed: {e}")
    import traceback
    traceback.print_exc()

# Test 5: Generative Agent specific test
print("\n" + "=" * 60)
print("🧪 TEST 5: Generative Agent Functions")
print("=" * 60)

try:
    from gpt_structure import ChatGPT_safe_generate_response

    def test_validate(response, prompt=""):
        return isinstance(response, str) and len(response) > 0

    def test_cleanup(response, prompt=""):
        return response.strip()

    test_response = ChatGPT_safe_generate_response(
        prompt="What is 2+2?",
        example_output="4",
        special_instruction="Provide only the numerical answer",
        func_validate=test_validate,
        func_clean_up=test_cleanup,
        verbose=True
    )

    print(f"✅ Safe generate response test: {test_response}")

except Exception as e:
    print(f"❌ Generative Agent function test failed: {e}")
    import traceback
    traceback.print_exc()

print("\n" + "=" * 60)
print("🎉 TESTING COMPLETE")
print("=" * 60)

# Summary
print("\n📊 Summary:")
print("   - DeepSeek API Key: Configured")
print("   - API Endpoint: " + deepseek_base_url)
print("   - Model: " + deepseek_model)
print("\nNext steps:")
print("1. Run the main simulation: python reverie/backend_server/reverie.py")
print("2. Start Django server: python environment/frontend_server/manage.py runserver")
print("3. Access http://localhost:8000 to view the simulation")