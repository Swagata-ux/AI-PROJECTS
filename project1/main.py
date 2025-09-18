from langchain_core.messages import HumanMessage
from langchain_ollama import ChatOllama
from langchain.tools import tool
from langgraph.prebuilt import create_react_agent

@tool
def calculator(expression: str) -> str:
    """Use this tool when user asks for mathematical calculations. Input should be a math expression like '15*8' or '100/4'."""
    try:
        result = eval(expression, {"__builtins__": {}})
        return f"The result of {expression} is {result}"
    except Exception as e:
        return f"Error calculating {expression}: {str(e)}"
    
@tool
def say_hello(name: str) -> str:
    """Use this tool when user asks you to greet someone or say hello to a specific person by name."""
    return f"Hello {name}! Nice to meet you."

@tool
def get_time() -> str:
    """Use this tool when user asks for current time, date, or what time it is."""
    from datetime import datetime
    return f"Current time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"

def main():
    model = ChatOllama(model="llama3.2", temperature=0)
    tools = [calculator, say_hello, get_time]
    agent_executor = create_react_agent(model, tools)
    print("🤖 AI Assistant with Tools")
    print("Available tools: calculator, greetings, time")
    print("Type 'quit' to exit.\n")
    while True:
        user_input = input("\nYou: ").strip()
        if user_input == "quit":
            break
        try:
            print("\nAssistant: ", end="")
            for chunk in agent_executor.stream(
                {"messages": [HumanMessage(content=user_input)]}
            ):
                if "agent" in chunk and "messages" in chunk["agent"]:
                    for message in chunk["agent"]["messages"]:
                        print(message.content, end="")
            print()
        except KeyboardInterrupt:
            print("\n\nGoodbye!")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print("Please try again.")
if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nGoodbye!")
                          
