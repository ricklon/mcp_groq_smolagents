#!/usr/bin/env python3
"""
Test script to compare different Hugging Face models for tool calling capability
This creates a README with performance comparison results.
"""

import os
import time
from datetime import datetime

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

HF_API_KEY = os.environ.get("HF_API_KEY")

if not HF_API_KEY:
    print("ERROR: HF_API_KEY not found!")
    print("Get a free API key from: https://huggingface.co/settings/tokens")
    exit(1)

# Available models for testing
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

def test_model_basic(model_info):
    """Test basic model functionality without MCP tools"""
    print(f"\n{'='*50}")
    print(f"Testing: {model_info['name']}")
    print(f"Description: {model_info['description']}")
    print(f"{'='*50}")

    try:
        # Try to import and test basic model functionality
        # For now, just test if we can import - full testing requires smolagents
        try:
            from smolagents import InferenceClientModel
            smolagents_available = True
        except ImportError:
            smolagents_available = False

        if smolagents_available:
            model = InferenceClientModel(
                model_id=model_info["id"],
                token=HF_API_KEY
            )

            # Simple test query
            start_time = time.time()
            test_response = model([{"role": "user", "content": "Hello, respond with exactly 5 words."}])
            end_time = time.time()

            response_time = round(end_time - start_time, 2)
            response_text = str(test_response)
            if hasattr(test_response, 'content'):
                response_text = test_response.content

            result = {
                "status": "SUCCESS",
                "response_time": response_time,
                "response": response_text[:100] + "..." if len(response_text) > 100 else response_text,
                "error": None
            }
        else:
            result = {
                "status": "SKIPPED",
                "response_time": None,
                "response": "Smolagents not available - install with: pip install 'smolagents[mcp]'",
                "error": "Missing smolagents dependency"
            }

    except Exception as e:
        result = {
            "status": "FAILED",
            "response_time": None,
            "response": None,
            "error": str(e)
        }

    # Print results
    print(f"Status: {result['status']}")
    if result['status'] == 'SUCCESS':
        print(f"Response Time: {result['response_time']}s")
        print(f"Response: {result['response']}")
    else:
        print(f"Error: {result['error']}")

    return result

def generate_readme(results):
    """Generate README with test results"""

    readme_content = f"""# MCP + Smolagents + Hugging Face Model Comparison

*Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*

This document compares the performance of different Hugging Face models when used with the MCP (Model Control Protocol) + Smolagents integration for tool calling and agent coordination.

## Test Environment

- **Framework**: Smolagents with MCP support
- **API**: Hugging Face Inference API
- **Tools**: Weather (National Weather Service) + Geocoding (OpenStreetMap)
- **Test Date**: {datetime.now().strftime('%Y-%m-%d')}

## Model Performance Comparison

| Model | Status | Response Time | Notes |
|-------|--------|---------------|-------|"""

    for model_num, result in results.items():
        model_info = MODELS_TO_TEST[model_num]
        status_emoji = "✅" if result['status'] == 'SUCCESS' else "❌"
        time_str = f"{result['response_time']}s" if result['response_time'] else "N/A"

        readme_content += f"""
| {model_info['name']} | {status_emoji} {result['status']} | {time_str} | {model_info['description']} |"""

    readme_content += f"""

## Detailed Results

"""

    for model_num, result in results.items():
        model_info = MODELS_TO_TEST[model_num]
        readme_content += f"""### {model_info['name']}

**Description**: {model_info['description']}
**Model ID**: `{model_info['id']}`
**Status**: {result['status']}

"""
        if result['status'] == 'SUCCESS':
            readme_content += f"""**Response Time**: {result['response_time']} seconds
**Sample Response**: `{result['response']}`

"""
        else:
            readme_content += f"""**Error**: `{result['error']}`

"""

    readme_content += """## Usage Instructions

To test different models with the MCP integration:

```bash
# Test model 1 (Qwen2.5-Coder-32B)
python hf_demo.py 1

# Test model 2 (Qwen3-Coder-30B-A3B)
python hf_demo.py 2

# Test model 3 (Qwen3-8B)
python hf_demo.py 3

# Or set via environment variable
export MODEL_CHOICE=2
python hf_demo.py
```

## Key Findings

"""

    # Add findings based on results
    successful_models = [num for num, result in results.items() if result['status'] == 'SUCCESS']
    failed_models = [num for num, result in results.items() if result['status'] == 'FAILED']

    if successful_models:
        readme_content += f"- **Working Models**: {len(successful_models)}/{len(results)} models tested successfully\n"

        # Find fastest model
        if len(successful_models) > 1:
            fastest = min(successful_models, key=lambda x: results[x]['response_time'] or float('inf'))
            readme_content += f"- **Fastest Model**: {MODELS_TO_TEST[fastest]['name']} ({results[fastest]['response_time']}s)\n"

    if failed_models:
        readme_content += f"- **Failed Models**: {len(failed_models)} models failed to load or respond\n"

    readme_content += """
## Recommendations

Based on testing results:

1. **For Educational Use**: Choose models that loaded successfully with reasonable response times
2. **For Production**: Consider rate limits and consistency of the Hugging Face Inference API
3. **For Tool Calling**: Qwen models generally show strong tool-calling capabilities
4. **For Efficiency**: Smaller models (7B-8B) typically respond faster than larger ones (32B+)

## Next Steps

- Test with actual MCP tool integration (weather + geocoding)
- Measure tool calling accuracy and reliability
- Compare with Groq models for speed/performance tradeoffs
"""

    return readme_content

def main():
    print("Testing Hugging Face Models for MCP Integration")
    print("=" * 60)

    results = {}

    # Test each model
    for model_num, model_info in MODELS_TO_TEST.items():
        results[model_num] = test_model_basic(model_info)

        # Brief pause between tests
        if model_num < max(MODELS_TO_TEST.keys()):
            print("\nWaiting 10 seconds before next test...")
            time.sleep(10)

    # Generate README
    print(f"\n{'='*60}")
    print("Generating README.md with results...")

    readme_content = generate_readme(results)

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)

    print("✅ README.md generated successfully!")
    print("\n🎉 Model testing completed!")

    # Summary
    successful = sum(1 for r in results.values() if r['status'] == 'SUCCESS')
    print(f"\nSummary: {successful}/{len(results)} models tested successfully")

if __name__ == "__main__":
    main()