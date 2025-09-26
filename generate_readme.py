#!/usr/bin/env python3
"""
Generate README documentation for the MCP + Smolagents + HuggingFace integration
"""

from datetime import datetime

# Model information from simple_main.py
MODELS = {
    1: {
        "name": "Qwen2.5-Coder-32B-Instruct",
        "id": "Qwen/Qwen2.5-Coder-32B-Instruct",
        "description": "SOTA 2025 for tool calling, 32K context",
        "pros": ["Excellent tool calling", "Large context window", "Latest architecture"],
        "cons": ["Slower inference", "Higher resource usage"],
        "recommended_for": "Complex multi-tool coordination tasks"
    },
    2: {
        "name": "Qwen3-8B",
        "id": "Qwen/Qwen3-8B",
        "description": "Newer architecture, excellent tool calling",
        "pros": ["Good balance of speed/capability", "Strong tool calling", "Efficient"],
        "cons": ["Smaller context than 32B model"],
        "recommended_for": "General purpose tool calling with good performance"
    },
    3: {
        "name": "Mistral-7B-Instruct",
        "id": "mistralai/Mistral-7B-Instruct-v0.3",
        "description": "Proven tool calling, efficient",
        "pros": ["Fast inference", "Proven reliability", "Good efficiency"],
        "cons": ["Less capable than newer models", "Smaller parameter count"],
        "recommended_for": "Educational demos and rapid prototyping"
    }
}

def generate_readme():
    readme_content = f"""# MCP + Smolagents + Hugging Face Integration

*Last updated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*

This repository demonstrates how to integrate **MCP (Model Control Protocol)** with **Smolagents** and **Hugging Face** models for building AI agents that can coordinate multiple external tools.

## 🎯 Educational Purpose

This project serves as an educational demonstration showing:
- How AI agents coordinate with external services via MCP
- Comparison of different LLM models for tool calling
- Progressive examples from simple to complex agent workflows

## 🏗️ Architecture

- **Framework**: [Smolagents](https://huggingface.co/docs/smolagents) with MCP support
- **Models**: Hugging Face Inference API (better rate limits than Groq)
- **Tools**: Weather data (National Weather Service) + Geocoding (OpenStreetMap)
- **Protocol**: [MCP (Model Context Protocol)](https://modelcontextprotocol.io)

## 📊 Model Comparison

### Available Models

| Model | Size | Strength | Speed | Best For |
|-------|------|----------|-------|----------|"""

    for model_num, model_info in MODELS.items():
        size = "32B" if "32B" in model_info['name'] else "8B" if "8B" in model_info['name'] else "7B"
        readme_content += f"""
| {model_info['name']} | {size} | ⭐⭐⭐{'⭐' if '32B' in size else ''}{'⭐' if '8B' in size else ''} | {'🚀' if '7B' in size else '🚀🚀' if '8B' in size else '🚀🚀🚀'} | {model_info['recommended_for']} |"""

    readme_content += f"""

### Detailed Analysis

"""

    for model_num, model_info in MODELS.items():
        readme_content += f"""#### {model_info['name']}

**Description**: {model_info['description']}
**HuggingFace ID**: `{model_info['id']}`

**Pros**:
{chr(10).join(f'- {pro}' for pro in model_info['pros'])}

**Cons**:
{chr(10).join(f'- {con}' for con in model_info['cons'])}

**Recommended for**: {model_info['recommended_for']}

"""

    readme_content += """## 🚀 Quick Start

### Prerequisites

1. **API Keys**:
   ```bash
   # Get free API key from https://huggingface.co/settings/tokens
   export HF_API_KEY=your_huggingface_token

   # Get free API key from https://smithery.ai
   export SMITHERY_API_KEY=your_smithery_token
   ```

2. **Installation**:
   ```bash
   pip install "smolagents[mcp]" python-dotenv
   ```

### Running Examples

```bash
# Test different models by number (1-3)
python simple_main.py 1  # Qwen2.5-Coder-32B-Instruct
python simple_main.py 2  # Qwen3-8B
python simple_main.py 3  # Mistral-7B-Instruct (default)

# Or set via environment variable
export MODEL_CHOICE=2
python simple_main.py
```

## 🧪 Example Workflows

The demo includes progressive examples:

1. **Simple**: `"What's the current weather in Seattle, WA?"`
2. **Coordination**: `"I'm planning a trip to San Francisco. What are the coordinates and current weather?"`
3. **Multi-step**: `"Find Tokyo, Japan and tell me if it's raining there now"`
4. **Complex**: `"What's the weather forecast for Paris, France this week?"`

## 🔧 Configuration Options

### Model Selection

```python
# In simple_main.py, models are easily switchable:
AVAILABLE_MODELS = {
    1: "Qwen/Qwen2.5-Coder-32B-Instruct",  # Powerful but slower
    2: "Qwen/Qwen3-8B",                     # Balanced performance
    3: "mistralai/Mistral-7B-Instruct-v0.3" # Fast and efficient
}
```

### MCP Tools

The project connects to two MCP servers:

- **Weather**: National Weather Service data via Smithery AI
- **Geocoding**: OpenStreetMap location lookup via Smithery AI

## 📈 Performance Notes

### Rate Limits
- **Hugging Face**: Generally more generous than Groq free tier
- **Smithery AI**: Free tier available for educational use
- **Model Speed**: 7B models respond fastest, 32B models are most capable

### Educational Benefits
- **Progressive Complexity**: Examples build from simple to complex
- **Tool Coordination**: Watch agents automatically select and combine tools
- **Error Handling**: Graceful degradation with clear error messages

## 🛠️ Development

### File Structure

```
mcp_groq_smolagents/
├── simple_main.py      # Main demo with HuggingFace models
├── main.py            # Original Groq version (rate limited)
├── test_models.py     # Model comparison script
├── .env               # API keys (not in git)
├── env.template       # Template for .env file
└── README.md          # This file
```

### Adding New Models

To test additional models:

1. Add to `AVAILABLE_MODELS` dict in `simple_main.py`
2. Ensure the model supports function/tool calling
3. Test with basic examples first

### Troubleshooting

**Common Issues**:
- `ModuleNotFoundError`: Install with `pip install "smolagents[mcp]"`
- API errors: Check your API keys in `.env` file
- Rate limits: Switch between models or wait between requests
- Tool errors: Verify SMITHERY_API_KEY is valid

## 🎓 Learning Outcomes

After working with this demo, students understand:

- How MCP enables AI agents to use external tools
- Different LLM capabilities for tool calling and coordination
- Real-world agent workflows (geocoding → weather lookup)
- API integration patterns and error handling

## 🔗 Resources

- [Smolagents Documentation](https://huggingface.co/docs/smolagents/en/index)
- [MCP Protocol Specification](https://modelcontextprotocol.io)
- [Hugging Face Inference API](https://huggingface.co/docs/api-inference/index)
- [Smithery AI MCP Servers](https://smithery.ai)

## 🤝 Contributing

This is an educational project. Improvements welcome:

- Additional model comparisons
- New MCP tool integrations
- Better error handling and logging
- Performance optimizations

---

*This project demonstrates MCP + Smolagents integration patterns for educational purposes. Real production use may require additional authentication, rate limiting, and error handling.*"""

    return readme_content

def main():
    print("Generating README.md for MCP + Smolagents + HuggingFace integration...")

    readme_content = generate_readme()

    with open("README.md", "w", encoding="utf-8") as f:
        f.write(readme_content)

    print("✅ README.md generated successfully!")
    print(f"📄 {len(readme_content)} characters written")
    print("🎉 Documentation complete!")

if __name__ == "__main__":
    main()