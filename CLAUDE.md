# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an **educational demonstration project** showing MCP (Model Control Protocol) integration with Smolagents and Groq for fast AI inference. The codebase is designed to teach students how AI agents coordinate with external tools by connecting to MCP servers (weather and geocoding services) using Groq's LLM API.

### Educational Purpose
The project demonstrates AI agent concepts through progressive examples:
- Basic model functionality (no tools)
- Individual tool integration
- Multi-tool agent coordination
- Real-world problem solving workflows

## Architecture

### Core Components

#### Active Files
- **hf_demo.py**: HuggingFace model demo with MCP integration (formerly `simple_main.py`)
- **hf_model_tester.py**: Model comparison and testing script (formerly `test_models.py`)

#### Historical Reference
- **main.py**: Original Groq + MCP integration (kept for historical reference, may have compatibility issues)

#### Integration Details
- **MCP Integration**: Connects to two external MCP servers:
  - National Weather Service (via Smithery AI)
  - OpenStreetMap geocoding (via Smithery AI)
- **AI Models**:
  - Active: Configurable HuggingFace models via InferenceClient
  - Historical: Groq models via LiteLLM (in main.py)
- **Agent Framework**: Smolagents CodeAgent for tool orchestration

### Key Dependencies

- `smolagents[mcp]`: Agent framework with MCP support
- `litellm`: Unified LLM API interface for Groq
- `ddgs`: DuckDuckGo search integration
- `httpx`: Async HTTP client

## Environment Setup

### Required API Keys

The application requires two API keys to be configured:

1. **GROQ_API_KEY**: For Groq LLM inference
2. **SMITHERY_API_KEY**: For accessing MCP servers hosted by Smithery AI

### Python Version

- Requires Python >= 3.9.13 (specified in `.python-version`)

## Common Commands

### Installation

```bash
# Install dependencies using uv
uv pip install -r pyproject.toml

# Or install specific packages
uv pip install "smolagents[mcp]" mcp google-colab ddgs litellm httpx --system
```

### Running the Application

#### HuggingFace Demo (Recommended)
```bash
# Run the HuggingFace demo with default model (Qwen2.5-Coder-32B - best for tool calling)
python hf_demo.py

# Test specific models
python hf_demo.py 1  # Qwen2.5-Coder-32B
python hf_demo.py 2  # Qwen3-8B
python hf_demo.py 3  # Mistral-7B

# Or set via environment variable
export MODEL_CHOICE=2
python hf_demo.py
```

#### Model Testing and Comparison
```bash
# Test and compare multiple HuggingFace models
python hf_model_tester.py
```

#### Historical Groq Demo (Reference Only)
```bash
# Original Groq implementation (may have compatibility issues)
python main.py
```

**Note**: The HuggingFace demos are educational tools. Students should observe the progressive testing output and understand how each component builds upon the previous one.

### Development

```bash
# Check Python version
python --version

# Install in development mode
uv pip install -e .
```

## Code Architecture Notes

### Model Configuration Pattern

The code uses a flexible model configuration that can be easily changed:

```python
# Model can be swapped by changing the model name
model = LiteLLMModel(
    "llama-3.1-8b-instant",  # ← Change this for different models
    api_base="https://api.groq.com/openai/v1",
    api_key=GROQ_API_KEY,
    max_retries=3,
    timeout=30
)
```

**Standard LLM setup pattern:**
1. Configure model with Groq API settings
2. Set `flatten_messages_as_text = True` for compatibility
3. Test model connection before MCP integration
4. Create agent with MCP tools after validation

**LiteLLM Best Practices:**
- Always set API key via environment variable: `os.environ['GROQ_API_KEY']`
- Use consistent model naming: `"groq/model-name"` format for all Groq models
- Include timeout and retry configuration for reliability
- Test model connectivity before full application setup

**Supported Groq Models** (easily swappable):
- `groq/llama3-8b-8192` (fast, educational - matches LiteLLM naming)
- `groq/llama-3.1-8b-instant` (alternative fast model)
- `groq/llama-3.1-70b-versatile` (more capable, slower)
- `groq/mixtral-8x7b-32768` (alternative architecture)

### MCP Server Integration

**Best Practices from Official Documentation:**

- **Connection Pattern**: Use `ToolCollection.from_mcp()` for external servers
- **Context Management**: Always use context managers (`with` statements) for proper connection handling
- **Server Configuration**: Use dictionary format for HTTP servers:
  ```python
  server_config = {
      "url": "https://server-url/mcp",
      "transport": "streamable-http"
  }
  ```
- **Tool Combination**: Multiple MCP servers can be combined:
  ```python
  all_tools = [*osm_tools.tools, *weather_tools.tools]
  ```
- **Trust Settings**: Use `trust_remote_code=True` when connecting to trusted servers
- **Session Management**: Streamable HTTP servers support session-based connections

### Error Handling Strategy

The code implements defensive error handling:
- Model connectivity testing before full agent initialization
- Explicit error messages for API key issues
- Graceful degradation patterns

## Educational Code Patterns

### Progressive Testing Architecture
The code follows educational best practices with step-by-step validation:

```python
# 1. Test model connection first (no tools)
print("🧪 Testing Groq model connection...")
test_response = model(test_messages, max_new_tokens=10)
print(f"✅ Model test successful: {test_response}")

# 2. Test tools individually
osm_tools = osm_ctx.__enter__()
weather_tools = weather_ctx.__enter__()

# 3. Create agent with all tools combined
agent = CodeAgent(tools=all_tools, model=model, ...)
```

### Visual Feedback Pattern
The code uses clear status indicators for educational clarity:
- `🧪` for testing phases
- `✅` for successful operations
- `❌` for failures with learning opportunities
- `🎉` for completion milestones

### Example Complexity Progression
1. **Simple example**: `"What's the current weather in New Brunswick, NJ?"`
2. **Complex example**: `"I'm planning a trip to San Francisco next week. What are the coordinates of the city and should I pack warm clothes based on the forecast?"`

## Important Implementation Details

### Google Colab Integration
- Originally designed for Google Colab environment
- Uses `!uv pip install` command for Colab package installation
- Imports `google.colab.userdata` for secure API key management
- Uses `nest_asyncio.apply()` for async compatibility in notebook environments

### Educational Configuration

**Smolagents Best Practices from Official Documentation:**

- **Agent Configuration**: Use `add_base_tools=False` to use only MCP tools (students see explicit tool usage)
- **Verbosity**: Set verbosity level to 2 for detailed operation logging (students see agent reasoning)
- **Model Compatibility**: Use `flatten_messages_as_text = True` for transparency
- **Tool Registration**: Combine tools from multiple MCP servers: `tools=[*server1.tools, *server2.tools]`
- **Context Management**: Always use `with` statements for MCP connections:
  ```python
  with ToolCollection.from_mcp(server_config, trust_remote_code=True) as tools:
      agent = CodeAgent(tools=[*tools.tools], model=model)
  ```

### Fail-Fast Error Handling
The code implements educational error patterns:
- Test model connectivity before MCP integration
- Clear error messages that explain what went wrong
- Graceful degradation with learning opportunities

## Development Guidelines for Educational Code

### When Modifying This Educational Demo

#### Core Principle: Show, Don't Hide
Every step should remain visible to students. Prefer clarity over efficiency.

#### Required Elements for Changes
1. **Progressive Testing**: Test each component independently before integration
2. **Visual Feedback**: Use clear status indicators (`🧪 Testing...`, `✅ Success`, `❌ Error`)
3. **Educational Comments**: Explain the "why" behind each step
4. **Minimal Examples First**: Simple queries before complex ones

#### Code Structure Pattern
```python
# === SECTION 1: BASIC SETUP ===
# Students see individual components working

# === SECTION 2: TOOL INTEGRATION ===
# Students see tools working independently

# === SECTION 3: AGENT COORDINATION ===
# Students see everything working together
```

#### Anti-Patterns to Avoid
- Don't hide complexity in helper functions
- Don't skip validation steps
- Don't hardcode model names (keep them easily changeable)
- Don't remove educational comments

### Classroom-Ready Standards
- Clear success/failure indicators
- Predictable execution time
- Graceful error handling with learning opportunities
- Easy parameter modification for experimentation
- **Model swapping**: Students can test different models by changing one line
- **Rate limiting awareness**: Different models have different speed/capability tradeoffs

## Official Documentation Compatibility

This project follows current best practices from the official documentation:

### Smolagents Integration
- **Installation**: Use `pip install "smolagents[mcp]"` for MCP support
- **Model Integration**: Support for LiteLLM, InferenceClient, and other model providers
- **Tool Management**: Proper context management with MCP servers
- **Agent Configuration**: Educational settings for transparency

### LiteLLM Integration
- **Groq Support**: Full compatibility with Groq models via `"groq/model-name"` format
- **API Key Management**: Environment-based configuration for security
- **Error Handling**: Timeout and retry logic for reliability
- **Streaming**: Support for streaming responses when needed

### MCP Protocol
- **Server Configuration**: Proper HTTP transport configuration
- **Session Management**: Support for stateful connections
- **Security**: Trust settings for external servers
- **Resource Management**: Proper connection lifecycle management