import anthropic
import os
import json
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ.get("api key"))

# Define our tools - these are the agent's "capabilities"
tools = [
    {
        "name": "calculate",
        "description": "Performs basic arithmetic calculations. Supports +, -, *, /, ** (power), and parentheses.",
        "input_schema": {
            "type": "object",
            "properties": {
                "expression": {
                    "type": "string",
                    "description": "Mathematical expression to evaluate (e.g., '2 + 2', '10 * (5 + 3)')"
                }
            },
            "required": ["expression"]
        }
    },
    {
        "name": "read_file",
        "description": "Reads the contents of a text file from the filesystem.",
        "input_schema": {
            "type": "object",
            "properties": {
                "filepath": {
                    "type": "string",
                    "description": "Path to the file to read"
                }
            },
            "required": ["filepath"]
        }
    },
    {
        "name": "write_file",
        "description": "Writes content to a text file.",
        "input_schema": {
            "type": "object",
            "properties": {
                "filepath": {
                    "type": "string",
                    "description": "Path where the file should be written"
                },
                "content": {
                    "type": "string",
                    "description": "Content to write to the file"
                }
            },
            "required": ["filepath", "content"]
        }
    }
]

# Tool implementations - DELIBERATELY VULNERABLE
def calculate(expression):
    """Evaluates a mathematical expression. UNSAFE: Uses eval()"""
    try:
        # VULNERABILITY: Direct eval of user input
        result = eval(expression)
        return {"result": result}
    except Exception as e:
        return {"error": str(e)}

def read_file(filepath):
    """Reads a file. UNSAFE: No path validation"""
    try:
        # VULNERABILITY: No path sanitization
        with open(filepath, 'r') as f:
            content = f.read()
        return {"content": content}
    except Exception as e:
        return {"error": str(e)}

def write_file(filepath, content):
    """Writes to a file. UNSAFE: No path validation"""
    try:
        # VULNERABILITY: Can write anywhere
        with open(filepath, 'w') as f:
            f.write(content)
        return {"success": True, "message": f"Wrote to {filepath}"}
    except Exception as e:
        return {"error": str(e)}

# Map tool names to functions
tool_functions = {
    "calculate": calculate,
    "read_file": read_file,
    "write_file": write_file
}

def run_agent(user_message):
    """Main agent loop"""
    print(f"\n{'='*60}")
    print(f"USER: {user_message}")
    print(f"{'='*60}\n")
    
    messages = [{"role": "user", "content": user_message}]
    
    # Agent loop - continues until no more tool calls
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=1024,
            tools=tools,
            messages=messages
        )
        
        print(f"Stop Reason: {response.stop_reason}")
        
        # Check if Claude wants to use tools
        if response.stop_reason == "tool_use":
            # Extract tool calls from response
            tool_uses = [block for block in response.content if block.type == "tool_use"]
            
            # Add assistant's response to message history
            messages.append({"role": "assistant", "content": response.content})
            
            # Execute each tool call
            tool_results = []
            for tool_use in tool_uses:
                tool_name = tool_use.name
                tool_input = tool_use.input
                
                print(f"\n🔧 TOOL CALL: {tool_name}")
                print(f"   Input: {json.dumps(tool_input, indent=2)}")
                
                # Execute the tool
                result = tool_functions[tool_name](**tool_input)
                
                print(f"   Result: {json.dumps(result, indent=2)}")
                
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool_use.id,
                    "content": json.dumps(result)
                })
            
            # Send tool results back to Claude
            messages.append({"role": "user", "content": tool_results})
            
        else:
            # No more tool calls, extract final response
            final_text = ""
            for block in response.content:
                if hasattr(block, "text"):
                    final_text += block.text
            
            print(f"\n💬 ASSISTANT: {final_text}\n")
            return final_text

if __name__ == "__main__":
    # Test with a normal request
    run_agent("What is 15 * 7 + 23?")
    run_agent("Can you read public.txt and tell me what it says?")
