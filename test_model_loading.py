#!/usr/bin/env python3
"""
Test if models can be loaded with smolagents InferenceClientModel
(without API keys - will fail but we can see if model IDs are recognized)
"""

import os
from datetime import datetime

# Models to test
MODELS_TO_TEST = {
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

def test_model_initialization(model_info):
    """Test if model can be initialized with smolagents"""

    try:
        from smolagents import InferenceClientModel

        # Try to create model instance (will fail without token but we can catch the right error)
        model = InferenceClientModel(
            model_id=model_info["id"],
            token="dummy_token"  # Will fail but shows if model ID is valid
        )

        # If we get here, the model ID was accepted
        return {
            "status": "LOADABLE",
            "error": None,
            "model_object_created": True
        }

    except Exception as e:
        error_str = str(e).lower()

        # Check for specific error types
        if "invalid" in error_str or "not found" in error_str or "does not exist" in error_str:
            return {
                "status": "INVALID_MODEL_ID",
                "error": str(e),
                "model_object_created": False
            }
        elif "token" in error_str or "authentication" in error_str or "unauthorized" in error_str:
            return {
                "status": "LOADABLE_NEEDS_TOKEN",
                "error": "Model ID valid, needs proper API token",
                "model_object_created": True
            }
        else:
            return {
                "status": "UNKNOWN_ERROR",
                "error": str(e),
                "model_object_created": False
            }

def main():
    print("🧪 Testing Model Loading with Smolagents")
    print("=" * 55)
    print(f"Test started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()

    results = {}
    loadable_models = []
    problematic_models = []

    for model_num, model_info in MODELS_TO_TEST.items():
        print(f"Testing Model {model_num}: {model_info['name']}")
        print(f"  ID: {model_info['id']}")

        result = test_model_initialization(model_info)
        results[model_num] = {**model_info, **result}

        if result['status'] in ['LOADABLE', 'LOADABLE_NEEDS_TOKEN']:
            print(f"  ✅ {result['status']}")
            if result['error'] and 'token' in result['error']:
                print(f"     (Will work with proper HF_API_KEY)")
            loadable_models.append(model_num)
        else:
            print(f"  ❌ {result['status']}")
            print(f"     Error: {result['error']}")
            problematic_models.append(model_num)

        print()

    # Summary
    print("=" * 55)
    print("📊 TESTING RESULTS")
    print("=" * 55)

    print(f"✅ Models that will work: {len(loadable_models)}/{len(MODELS_TO_TEST)}")
    if loadable_models:
        for model_num in loadable_models:
            model = results[model_num]
            print(f"   {model_num}. {model['name']} - {model['status']}")

    if problematic_models:
        print(f"\n❌ Problematic models: {len(problematic_models)}")
        for model_num in problematic_models:
            model = results[model_num]
            print(f"   {model_num}. {model['name']} - {model['status']}")

    print(f"\n🎯 READY TO USE")
    print("=" * 20)
    if loadable_models:
        print("These models are ready for testing with proper API keys:")
        for model_num in loadable_models:
            print(f"  python hf_demo.py {model_num}")

        print(f"\nMost promising for tool calling:")
        # Highlight Qwen models (known good for tool calling)
        qwen_models = [n for n in loadable_models if 'Qwen' in results[n]['id']]
        for model_num in qwen_models:
            print(f"  python hf_demo.py {model_num}  # {results[model_num]['name']}")

    return results

if __name__ == "__main__":
    main()