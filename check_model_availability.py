#!/usr/bin/env python3
"""
Check which of the new models are actually available on HuggingFace
without needing API keys - just checks if the model repos exist
"""

import requests
import time
from datetime import datetime

# Models to test
MODELS_TO_CHECK = {
    1: {
        "name": "Qwen2.5-Coder-32B-Instruct",
        "id": "Qwen/Qwen2.5-Coder-32B-Instruct",
        "description": "Proven excellent tool calling, 32K context"
    },
    2: {
        "name": "Qwen3-Coder-30B-A3B-Instruct",
        "id": "Qwen/Qwen3-Coder-30B-A3B-Instruct",
        "description": "Latest Qwen3-Coder, excellent for tool calling and agentic coding"
    },
    3: {
        "name": "Qwen3-Coder-480B-A35B-Instruct",
        "id": "Qwen/Qwen3-Coder-480B-A35B-Instruct",
        "description": "Most powerful Qwen3 variant, best for complex agent tasks"
    },
    4: {
        "name": "CodeLlama-34b-Instruct",
        "id": "codellama/CodeLlama-34b-Instruct-hf",
        "description": "Meta's CodeLlama 34B, strong code generation and tool calling"
    },
    5: {
        "name": "CodeLlama-13b-Instruct",
        "id": "codellama/CodeLlama-13b-Instruct-hf",
        "description": "CodeLlama 13B, balanced performance for code tasks"
    },
    6: {
        "name": "CodeLlama-7b-Instruct",
        "id": "codellama/CodeLlama-7b-Instruct-hf",
        "description": "CodeLlama 7B, fast and efficient for simple code tasks"
    }
}

def check_model_exists(model_id):
    """Check if a model exists on HuggingFace without API key"""
    url = f"https://huggingface.co/api/models/{model_id}"

    try:
        response = requests.get(url, timeout=10)

        if response.status_code == 200:
            model_info = response.json()
            return {
                "exists": True,
                "downloads": model_info.get("downloads", 0),
                "likes": model_info.get("likes", 0),
                "created_at": model_info.get("createdAt", "Unknown"),
                "pipeline_tag": model_info.get("pipeline_tag", "Unknown"),
                "error": None
            }
        elif response.status_code == 404:
            return {
                "exists": False,
                "error": "Model not found (404)"
            }
        elif response.status_code == 403:
            return {
                "exists": False,
                "error": "Access forbidden (403) - might be private/gated"
            }
        else:
            return {
                "exists": False,
                "error": f"HTTP {response.status_code}"
            }
    except requests.exceptions.RequestException as e:
        return {
            "exists": False,
            "error": f"Network error: {str(e)}"
        }

def main():
    print("🔍 Checking Model Availability on HuggingFace")
    print("=" * 60)
    print(f"Test started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    results = {}
    working_models = []
    failed_models = []

    for model_num, model_info in MODELS_TO_CHECK.items():
        print(f"Testing Model {model_num}: {model_info['name']}")
        print(f"  ID: {model_info['id']}")

        result = check_model_exists(model_info['id'])
        results[model_num] = {**model_info, **result}

        if result['exists']:
            print(f"  ✅ AVAILABLE")
            if 'downloads' in result:
                print(f"     Downloads: {result['downloads']:,}")
            if 'likes' in result:
                print(f"     Likes: {result['likes']}")
            if 'pipeline_tag' in result:
                print(f"     Pipeline: {result['pipeline_tag']}")
            working_models.append(model_num)
        else:
            print(f"  ❌ NOT AVAILABLE - {result['error']}")
            failed_models.append(model_num)

        print()

        # Small delay to be respectful to HF API
        if model_num < max(MODELS_TO_CHECK.keys()):
            time.sleep(1)

    # Summary
    print("=" * 60)
    print("📊 SUMMARY")
    print("=" * 60)

    print(f"✅ Working models: {len(working_models)}/{len(MODELS_TO_CHECK)}")
    for model_num in working_models:
        model = results[model_num]
        print(f"   {model_num}. {model['name']}")

    if failed_models:
        print(f"\n❌ Failed models: {len(failed_models)}")
        for model_num in failed_models:
            model = results[model_num]
            print(f"   {model_num}. {model['name']} - {model['error']}")

    print(f"\n🎯 RECOMMENDATIONS")
    print("=" * 30)

    if working_models:
        print("Use these working model numbers with hf_demo.py:")
        for model_num in working_models:
            print(f"  python hf_demo.py {model_num}  # {results[model_num]['name']}")

    if failed_models:
        print(f"\nAvoid these models (not available):")
        for model_num in failed_models:
            print(f"  Model {model_num}: {results[model_num]['name']}")

    print(f"\n⚠️  Note: This only checks model repository existence.")
    print("    Models might still fail with API key issues or rate limits.")

    return results

if __name__ == "__main__":
    main()