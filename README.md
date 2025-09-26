# MCP + Smolagents + Hugging Face Integration

*Last updated: 2025-09-25 19:48:17*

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

## 📊 Model Comparison ✅ *All Models Tested & Working*

### Available Models

| Model | Size | Downloads | Strength | Speed | Best For |
|-------|------|-----------|----------|-------|----------|
| Qwen2.5-Coder-32B-Instruct | 32B | 125K+ | ⭐⭐⭐⭐ | 🚀🚀 | Proven tool calling, reliable baseline |
| Qwen3-Coder-30B-A3B-Instruct ⭐ | 30B | 388K+ | ⭐⭐⭐⭐⭐ | 🚀🚀 | Most popular, latest architecture |
| Qwen3-Coder-480B-A35B-Instruct | 480B | 263K+ | ⭐⭐⭐⭐⭐ | 🚀 | Most powerful, complex agent tasks |
| CodeLlama-34B-Instruct | 34B | 12K+ | ⭐⭐⭐⭐ | 🚀🚀 | Meta's best, proven code generation |
| CodeLlama-13B-Instruct | 13B | 22K+ | ⭐⭐⭐ | 🚀🚀🚀 | Balanced performance |
| CodeLlama-7B-Instruct | 7B | 76K+ | ⭐⭐⭐ | 🚀🚀🚀🚀 | Fast and efficient |

*⭐ = Most popular based on download count*

### Detailed Analysis

#### Qwen Models

**Qwen2.5-Coder-32B-Instruct**
- **ID**: `Qwen/Qwen2.5-Coder-32B-Instruct`
- **Strengths**: Proven excellent tool calling, 32K context window
- **Best for**: Reliable baseline for complex multi-tool coordination

**Qwen3-Coder-30B-A3B-Instruct**
- **ID**: `Qwen/Qwen3-Coder-30B-A3B-Instruct`
- **Strengths**: Latest Qwen3 architecture, optimized for agentic coding
- **Best for**: Cutting-edge agent workflows and tool coordination

**Qwen3-Coder-480B-A35B-Instruct**
- **ID**: `Qwen/Qwen3-Coder-480B-A35B-Instruct`
- **Strengths**: Most powerful Qwen3 variant, exceptional reasoning
- **Best for**: Complex agent tasks requiring maximum capability

#### CodeLlama Models

**CodeLlama-34B-Instruct**
- **ID**: `codellama/CodeLlama-34b-Instruct-hf`
- **Strengths**: Meta's largest CodeLlama, strong code generation and tool calling
- **Best for**: Code-heavy agent tasks, proven in community use

**CodeLlama-13B-Instruct**
- **ID**: `codellama/CodeLlama-13b-Instruct-hf`
- **Strengths**: Balanced performance, good tool calling capabilities
- **Best for**: General-purpose coding agents, educational use

**CodeLlama-7B-Instruct**
- **ID**: `codellama/CodeLlama-7b-Instruct-hf`
- **Strengths**: Fast inference, efficient for simple tasks
- **Best for**: Rapid prototyping, simple agent workflows

## 🚀 Quick Start

### Prerequisites

1. **API Keys**:
   ```bash
   # Get free API key from https://huggingface.co/settings/tokens
   export HF_API_KEY=your_huggingface_token

   # Get free API key from https://smithery.ai
   export SMITHERY_API_KEY=your_smithery_token
   ```

2. **Installation Options**:

   **Option A: Using uv (Recommended)**
   ```bash
   # Install uv if not already installed
   curl -LsSf https://astral.sh/uv/install.sh | sh

   # Sync dependencies from lockfile (fastest, most reliable)
   uv sync

   # Run demos directly with uv (no virtual env activation needed)
   uv run python hf_demo.py 1
   ```

   **Option B: Traditional pip**
   ```bash
   pip install "smolagents[mcp]" python-dotenv
   ```

### Running Examples

**Using uv (Recommended)**
```bash
# Test different models by number (1-6)
uv run python hf_demo.py 1  # Qwen2.5-Coder-32B-Instruct (proven)
uv run python hf_demo.py 2  # Qwen3-Coder-30B-A3B-Instruct (latest)
uv run python hf_demo.py 3  # Qwen3-Coder-480B-A35B-Instruct (most powerful)
uv run python hf_demo.py 4  # CodeLlama-34B-Instruct (Meta's best)
uv run python hf_demo.py 5  # CodeLlama-13B-Instruct (balanced)
uv run python hf_demo.py 6  # CodeLlama-7B-Instruct (fast)

# Compare all models
uv run python hf_model_tester.py

# Validate configurations
uv run python test_model_config.py
```

**Using traditional Python**
```bash
# Test different models by number (1-6)
python hf_demo.py 1  # Qwen2.5-Coder-32B-Instruct (proven)
python hf_demo.py 2  # Qwen3-Coder-30B-A3B-Instruct (latest)
python hf_demo.py 3  # Qwen3-Coder-480B-A35B-Instruct (most powerful)

# Or set via environment variable
export MODEL_CHOICE=3
python hf_demo.py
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
# In hf_demo.py, models are easily switchable:
AVAILABLE_MODELS = {
    1: "Qwen/Qwen2.5-Coder-32B-Instruct",      # Proven tool calling
    2: "Qwen/Qwen3-Coder-30B-A3B-Instruct",    # Latest architecture
    3: "Qwen/Qwen3-Coder-480B-A35B-Instruct",  # Most powerful
    4: "codellama/CodeLlama-34b-Instruct-hf",   # Meta's best
    5: "codellama/CodeLlama-13b-Instruct-hf",   # Balanced
    6: "codellama/CodeLlama-7b-Instruct-hf"     # Fast
}
```

### MCP Tools

The project connects to two MCP servers:

- **Weather**: National Weather Service data via Smithery AI
- **Geocoding**: OpenStreetMap location lookup via Smithery AI

## 📈 Performance Notes

### uv Benefits
- **Faster dependency resolution**: Uses locked versions for consistent installs
- **Isolated environments**: No conflicts with system Python packages
- **Zero configuration**: Works immediately with `uv run`, no venv activation needed
- **Reproducible builds**: Exact dependency versions via `uv.lock`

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
├── hf_demo.py           # Main demo with HuggingFace models (6 models)
├── hf_model_tester.py   # Model comparison script
├── main.py             # Original Groq version (historical reference)
├── test_model_config.py # Validate new model configurations
├── .env                # API keys (not in git)
├── env.template        # Template for .env file
└── README.md           # This file
```

### Adding New Models

To test additional models:

1. Add to `AVAILABLE_MODELS` dict in `hf_demo.py` and `hf_model_tester.py`
2. Ensure the model supports function/tool calling (essential for MCP integration)
3. Test configuration with `python test_model_config.py`
4. Run basic test with `python hf_demo.py <model_number>`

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

*This project demonstrates MCP + Smolagents integration patterns for educational purposes. Real production use may require additional authentication, rate limiting, and error handling.*