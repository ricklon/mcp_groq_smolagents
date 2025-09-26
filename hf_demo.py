#!/usr/bin/env python3
"""
Simple MCP + Smolagents + Hugging Face Demo

A streamlined version without notebook cells, using Hugging Face inference
for better rate limits and student accessibility.
"""

import os
import sys
import time
from smolagents import CodeAgent, InferenceClientModel
from smolagents.tools import ToolCollection

# Load environment variables
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # dotenv not required if env vars are set

# Get API keys
HF_API_KEY = os.environ.get("HF_API_KEY")
SMITHERY_API_KEY = os.environ.get("SMITHERY_API_KEY")

# Validate API keys
def check_api_keys():
    if not HF_API_KEY:
        print("ERROR: HF_API_KEY not found!")
        print("Get a free API key from: https://huggingface.co/settings/tokens")
        print("Add it to your .env file: HF_API_KEY=your_key_here")
        return False
    if not SMITHERY_API_KEY:
        print("ERROR: SMITHERY_API_KEY not found!")
        print("Get a free API key from: https://smithery.ai")
        print("Add it to your .env file: SMITHERY_API_KEY=your_key_here")
        return False
    return True

def main():
    print("Simple MCP + HuggingFace Demo")
    print("=" * 40)

    # Check API keys first
    if not check_api_keys():
        return

    # Available models for tool calling (easily switchable)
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

    # Model selection - can be set via environment variable or command line
    model_choice = os.environ.get("MODEL_CHOICE", "1")  # Default to Qwen2.5-Coder-32B (best for tool calling)

    if len(sys.argv) > 1:
        model_choice = sys.argv[1]

    try:
        selected_model = AVAILABLE_MODELS[int(model_choice)]
        print(f"\nUsing Model {model_choice}: {selected_model['name']}")
        print(f"Description: {selected_model['description']}")
    except (ValueError, KeyError):
        print(f"Invalid model choice: {model_choice}. Using default (Qwen2.5-Coder-32B-Instruct)")
        selected_model = AVAILABLE_MODELS[1]

    print(f"Setting up {selected_model['name']} ({selected_model['description']})...")
    model = InferenceClientModel(
        model_id=selected_model["id"],
        token=HF_API_KEY
    )

    # Test model connection
    print("Testing model connection...")
    try:
        test_response = model([{"role": "user", "content": "Hi"}])
        print("SUCCESS: Model connection successful!")
        # Handle different response formats
        response_text = str(test_response)
        if hasattr(test_response, 'content'):
            response_text = test_response.content
        print(f"Test response: {response_text[:50]}..." if len(response_text) > 50 else f"Test response: {response_text}")
    except Exception as e:
        print(f"ERROR: Model test failed: {e}")
        print("This might be due to:")
        print("- Invalid HuggingFace API key")
        print("- Model not available or overloaded")
        print("- Network connectivity issues")
        return

    # Connect to both MCP servers (Qwen2.5-Coder can handle large context)
    print("Connecting to weather and geocoding tools...")
    weather_server_config = {
        "url": f"https://server.smithery.ai/@smithery-ai/national-weather-service/mcp?api_key={SMITHERY_API_KEY}&profile=impressive-silverfish-sioPSW",
        "transport": "streamable-http"
    }

    osm_server_config = {
        "url": f"https://server.smithery.ai/@ngoiyaeric/open-streetmap-mcp/mcp?api_key={SMITHERY_API_KEY}",
        "transport": "streamable-http"
    }

    try:
        with ToolCollection.from_mcp(weather_server_config, trust_remote_code=True) as weather_tools, \
             ToolCollection.from_mcp(osm_server_config, trust_remote_code=True) as geo_tools:

            print(f"SUCCESS: Connected to weather tools: {[tool.name for tool in weather_tools.tools]}")
            print(f"SUCCESS: Connected to geocoding tools: {[tool.name for tool in geo_tools.tools]}")

            # Combine all tools
            all_tools = [*weather_tools.tools, *geo_tools.tools]
            print(f"Total tools available: {len(all_tools)}")

            # Create agent with all tools
            agent = CodeAgent(
                tools=all_tools,
                model=model,
                add_base_tools=False,
                verbosity_level=1  # Moderate verbosity for learning
            )

            # Run enhanced examples
            run_examples(agent)

    except Exception as e:
        print(f"ERROR: Failed to connect to MCP servers: {e}")
        return

def run_examples(agent):
    """Run enhanced examples using both weather and geocoding tools"""

    examples = [
        "What's the current weather in Seattle, WA?",
        "I'm planning a trip to San Francisco next week. What are the coordinates and current weather?",
        "Find the location of Tokyo, Japan and tell me if it's raining there now.",
        "What's the weather forecast for Paris, France this week?"
    ]

    for i, query in enumerate(examples, 1):
        print(f"\nExample {i}: {query}")
        print("-" * 40)

        try:
            result = agent.run(query)
            print(f"Result: {result}")

            # Small delay between queries (HuggingFace + Qwen2.5-Coder is efficient)
            if i < len(examples):
                print("Waiting 5 seconds...")
                time.sleep(5)

        except Exception as e:
            print(f"ERROR: {e}")
            continue

    print("\nDemo completed!")
    print("Try modifying the cities in the examples list!")

if __name__ == "__main__":
    main()