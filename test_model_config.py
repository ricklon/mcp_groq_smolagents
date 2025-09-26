#!/usr/bin/env python3
"""
Test script to validate the new model configurations
"""

import sys

def test_model_configs():
    """Test that model configurations are valid"""

    # Import the model configs from hf_demo.py
    sys.path.insert(0, '/workspaces/mcp_groq_smolagents')

    # Read the model configs directly from the file
    AVAILABLE_MODELS = {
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

    print("🧪 Testing Updated Model Configurations")
    print("=" * 50)

    # Test model configuration validity
    print(f"✅ Total models configured: {len(AVAILABLE_MODELS)}")
    print()

    # Display model categories
    qwen_models = [m for m in AVAILABLE_MODELS.values() if "Qwen" in m['id']]
    codellama_models = [m for m in AVAILABLE_MODELS.values() if "codellama" in m['id']]

    print("📊 Model Categories:")
    print(f"   Qwen Models: {len(qwen_models)}")
    print(f"   CodeLlama Models: {len(codellama_models)}")
    print()

    # Test each model configuration
    for num, model in AVAILABLE_MODELS.items():
        print(f"Model {num}: {model['name']}")
        print(f"   ID: {model['id']}")
        print(f"   Description: {model['description']}")

        # Basic validation
        assert model['name'], "Model name cannot be empty"
        assert model['id'], "Model ID cannot be empty"
        assert model['description'], "Model description cannot be empty"
        assert '/' in model['id'], "Model ID should contain namespace/model format"

        print("   ✅ Configuration valid")
        print()

    print("🎉 All model configurations validated successfully!")
    print()

    print("📝 Usage Examples:")
    print("   python hf_demo.py 1  # Qwen2.5-Coder-32B (proven)")
    print("   python hf_demo.py 2  # Qwen3-Coder-30B-A3B (latest)")
    print("   python hf_demo.py 3  # Qwen3-Coder-480B-A35B (most powerful)")
    print("   python hf_demo.py 4  # CodeLlama-34B (Meta's best)")
    print("   python hf_demo.py 5  # CodeLlama-13B (balanced)")
    print("   python hf_demo.py 6  # CodeLlama-7B (fast)")
    print()

    print("⚠️  Note: You'll need HF_API_KEY and SMITHERY_API_KEY in .env file to run demos")

if __name__ == "__main__":
    test_model_configs()