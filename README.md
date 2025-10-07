# Multi-Tool API Agent

A comprehensive multi-tool agent system featuring both a Python CLI agent and a web-based Global Event & Resource Tracker.

## 🌐 Web Application: Global Event & Resource Tracker

An AI-powered travel intelligence agent that provides comprehensive event analysis using multiple tools:

- **Real-time Google Search** for event details
- **Weather API simulation** for forecasts
- **Currency Exchange simulation** for financial planning
- **Local Context API** for cultural insights

### Quick Start (Web App)

1. Open `index.html` in a modern web browser
2. Get a Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
3. Enter event details, location, and currency information
4. Get instant, comprehensive travel intelligence reports

---

## 🐍 Python CLI Agent

A flexible Python agent that can use multiple tools to accomplish various tasks.

## Features

- **Calculator**: Performs mathematical calculations
- **Web Search**: Search capability (mock implementation - integrate with real API)
- **Text Analyzer**: Analyzes text and provides statistics
- **DateTime Info**: Gets current date and time information
- **Unit Converter**: Converts between common units (length, temperature, weight)

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Run the Agent

```bash
python multi_tool_agent.py
```

### Demo Mode

The agent starts with a demo showing example queries, then enters interactive mode.

### Interactive Mode

Type queries in natural language:

```
You: Calculate 50 * 2 + 10
Agent: Using calculator: 110.0

You: What is the current date?
Agent: Date/Time info: ...

You: Convert 100 kg to lbs
Agent: 100.0 kg = 220.46 lbs
```

### Commands

- `tools` - List all available tools
- `history` - View interaction history
- `quit` - Exit the program

## Extending the Agent

### Add Custom Tools

```python
agent = MultiToolAgent()

# Define your custom function
def my_custom_tool(param):
    return f"Custom result: {param}"

# Register it
agent.register_tool(
    name="my_tool",
    description="Description of what it does",
    function=my_custom_tool
)

# Use it
result = agent.use_tool("my_tool", "test")
```

### Integrate Real APIs

Replace the mock implementations with real API integrations:

1. **Web Search**: Use Google Custom Search API, Bing API, or SerpAPI
2. **Weather**: Integrate OpenWeatherMap API
3. **Translation**: Add Google Translate API
4. **AI**: Integrate OpenAI or other LLM APIs

## Architecture

- `Tool`: Base class for all tools
- `MultiToolAgent`: Main agent class that manages and orchestrates tools
- `process_query()`: Natural language query processor (simple keyword matching)

## Future Enhancements

- Integrate with LLM for better natural language understanding
- Add more tools (weather, translation, database queries, etc.)
- Implement better query routing logic
- Add conversation memory and context
- Create REST API interface
- Add authentication and rate limiting

## License

MIT

