"""
Multi-Tool API Agent
A flexible agent that can use multiple tools to accomplish various tasks.
"""

import json
import requests
from typing import Any, Dict, List, Callable
from datetime import datetime
import re
from config import config, get_env


class Tool:
    """Base class for all tools"""
    def __init__(self, name: str, description: str, function: Callable):
        self.name = name
        self.description = description
        self.function = function
    
    def execute(self, *args, **kwargs) -> Any:
        """Execute the tool function"""
        return self.function(*args, **kwargs)


class MultiToolAgent:
    """
    An intelligent agent that can use multiple tools to accomplish tasks.
    """
    
    def __init__(self):
        self.tools: Dict[str, Tool] = {}
        self.conversation_history: List[Dict] = []
        self._register_default_tools()
    
    def _register_default_tools(self):
        """Register default tools available to the agent"""
        
        # Calculator tool
        self.register_tool(
            name="calculator",
            description="Performs mathematical calculations. Input: mathematical expression as string",
            function=self._calculator
        )
        
        # Web search tool (mock implementation - replace with actual API)
        self.register_tool(
            name="web_search",
            description="Searches the web for information. Input: search query string",
            function=self._web_search
        )
        
        # Text analyzer tool
        self.register_tool(
            name="text_analyzer",
            description="Analyzes text and returns statistics. Input: text string",
            function=self._text_analyzer
        )
        
        # Date/Time tool
        self.register_tool(
            name="datetime_info",
            description="Gets current date and time information",
            function=self._datetime_info
        )
        
        # Unit converter tool
        self.register_tool(
            name="unit_converter",
            description="Converts between units. Input: value, from_unit, to_unit",
            function=self._unit_converter
        )
    
    def register_tool(self, name: str, description: str, function: Callable):
        """Register a new tool with the agent"""
        tool = Tool(name, description, function)
        self.tools[name] = tool
        print(f"✓ Registered tool: {name}")
    
    def list_tools(self) -> List[str]:
        """List all available tools"""
        return [f"{name}: {tool.description}" for name, tool in self.tools.items()]
    
    def use_tool(self, tool_name: str, *args, **kwargs) -> Any:
        """Use a specific tool by name"""
        if tool_name not in self.tools:
            return f"Error: Tool '{tool_name}' not found. Available tools: {', '.join(self.tools.keys())}"
        
        try:
            result = self.tools[tool_name].execute(*args, **kwargs)
            self._log_interaction(tool_name, args, kwargs, result)
            return result
        except Exception as e:
            error_msg = f"Error executing tool '{tool_name}': {str(e)}"
            self._log_interaction(tool_name, args, kwargs, error_msg)
            return error_msg
    
    def _log_interaction(self, tool_name: str, args: tuple, kwargs: dict, result: Any):
        """Log tool interactions"""
        self.conversation_history.append({
            "timestamp": datetime.now().isoformat(),
            "tool": tool_name,
            "args": args,
            "kwargs": kwargs,
            "result": str(result)[:200]  # Truncate long results
        })
    
    def get_history(self) -> List[Dict]:
        """Get conversation/interaction history"""
        return self.conversation_history
    
    # Tool implementations
    
    def _calculator(self, expression: str) -> float:
        """Safe calculator that evaluates mathematical expressions"""
        try:
            # Remove any potentially dangerous characters
            safe_expr = re.sub(r'[^0-9+\-*/().\s]', '', expression)
            result = eval(safe_expr)
            return result
        except Exception as e:
            return f"Calculation error: {str(e)}"
    
    def _web_search(self, query: str) -> str:
        """
        Mock web search implementation.
        Replace with actual API like Google Custom Search, Bing Search, or SerpAPI
        """
        # This is a placeholder - you'd integrate with a real search API here
        return f"Mock search results for: '{query}'\n" \
               f"[This is a placeholder. Integrate with real search API like:\n" \
               f"- Google Custom Search API\n" \
               f"- Bing Search API\n" \
               f"- SerpAPI\n" \
               f"- DuckDuckGo API]"
    
    def _text_analyzer(self, text: str) -> Dict[str, Any]:
        """Analyze text and return statistics"""
        words = text.split()
        sentences = text.split('.')
        
        return {
            "character_count": len(text),
            "word_count": len(words),
            "sentence_count": len([s for s in sentences if s.strip()]),
            "average_word_length": sum(len(word) for word in words) / len(words) if words else 0,
            "unique_words": len(set(word.lower() for word in words))
        }
    
    def _datetime_info(self) -> Dict[str, str]:
        """Get current date and time information"""
        now = datetime.now()
        return {
            "current_datetime": now.isoformat(),
            "date": now.strftime("%Y-%m-%d"),
            "time": now.strftime("%H:%M:%S"),
            "day_of_week": now.strftime("%A"),
            "month": now.strftime("%B"),
            "year": str(now.year)
        }
    
    def _unit_converter(self, value: float, from_unit: str, to_unit: str) -> str:
        """Convert between common units"""
        conversions = {
            # Length
            ("meters", "feet"): 3.28084,
            ("feet", "meters"): 0.3048,
            ("km", "miles"): 0.621371,
            ("miles", "km"): 1.60934,
            # Temperature
            ("celsius", "fahrenheit"): lambda x: (x * 9/5) + 32,
            ("fahrenheit", "celsius"): lambda x: (x - 32) * 5/9,
            # Weight
            ("kg", "lbs"): 2.20462,
            ("lbs", "kg"): 0.453592,
        }
        
        key = (from_unit.lower(), to_unit.lower())
        if key not in conversions:
            return f"Conversion from {from_unit} to {to_unit} not supported"
        
        converter = conversions[key]
        if callable(converter):
            result = converter(value)
        else:
            result = value * converter
        
        return f"{value} {from_unit} = {result:.2f} {to_unit}"
    
    def process_query(self, query: str) -> str:
        """
        Process a natural language query and determine which tool to use.
        This is a simple implementation - you could integrate with an LLM for better routing.
        """
        query_lower = query.lower()
        
        # Simple keyword-based routing
        if any(word in query_lower for word in ["calculate", "compute", "math", "+", "-", "*", "/"]):
            # Extract mathematical expression
            match = re.search(r'[\d+\-*/().\s]+', query)
            if match:
                expr = match.group()
                return f"Using calculator: {self.use_tool('calculator', expr)}"
        
        elif any(word in query_lower for word in ["search", "find", "look up", "google"]):
            # Extract search query
            search_terms = re.sub(r'(search|find|look up|google|for|about)', '', query_lower).strip()
            return f"Searching: {self.use_tool('web_search', search_terms)}"
        
        elif any(word in query_lower for word in ["analyze", "text", "count words", "statistics"]):
            # Extract text to analyze
            text = query  # Use the full query as text
            return f"Text analysis: {json.dumps(self.use_tool('text_analyzer', text), indent=2)}"
        
        elif any(word in query_lower for word in ["time", "date", "today", "now"]):
            return f"Date/Time info: {json.dumps(self.use_tool('datetime_info'), indent=2)}"
        
        elif "convert" in query_lower:
            # Try to extract conversion parameters
            match = re.search(r'(\d+\.?\d*)\s*(\w+)\s*to\s*(\w+)', query_lower)
            if match:
                value, from_unit, to_unit = match.groups()
                return self.use_tool('unit_converter', float(value), from_unit, to_unit)
        
        return f"I'm not sure which tool to use for: '{query}'\nAvailable tools:\n" + "\n".join(self.list_tools())


def main():
    """Demo of the Multi-Tool Agent"""
    print("=" * 60)
    print("Multi-Tool API Agent")
    print("=" * 60)
    print()
    
    # Display configuration
    print(config.display_config())
    print()
    
    # Initialize agent
    agent = MultiToolAgent()
    
    print("Available Tools:")
    for tool_desc in agent.list_tools():
        print(f"  • {tool_desc}")
    print()
    
    # Demo queries
    demo_queries = [
        "Calculate 25 * 4 + 100",
        "What is the current date and time?",
        "Convert 100 meters to feet",
        "Analyze this text: The quick brown fox jumps over the lazy dog",
        "Search for Python programming tutorials"
    ]
    
    print("Demo Queries:")
    print("-" * 60)
    for query in demo_queries:
        print(f"\n📝 Query: {query}")
        result = agent.process_query(query)
        print(f"🤖 Response: {result}")
    
    print("\n" + "=" * 60)
    print("Interactive Mode")
    print("=" * 60)
    print("Type 'quit' to exit, 'tools' to list tools, 'history' to see history\n")
    
    while True:
        try:
            user_input = input("You: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() == 'quit':
                print("Goodbye! 👋")
                break
            
            elif user_input.lower() == 'tools':
                print("\nAvailable Tools:")
                for tool_desc in agent.list_tools():
                    print(f"  • {tool_desc}")
                continue
            
            elif user_input.lower() == 'history':
                print("\nInteraction History:")
                history = agent.get_history()
                for i, entry in enumerate(history[-10:], 1):  # Show last 10
                    print(f"{i}. [{entry['timestamp']}] {entry['tool']}: {entry['result'][:100]}...")
                continue
            
            result = agent.process_query(user_input)
            print(f"Agent: {result}\n")
        
        except KeyboardInterrupt:
            print("\n\nGoodbye! 👋")
            break
        except Exception as e:
            print(f"Error: {str(e)}\n")


if __name__ == "__main__":
    main()

