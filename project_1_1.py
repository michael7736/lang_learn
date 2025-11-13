"""
LangGraph Agent with Tool Calling - Project 1.1

Enhanced version with additional mathematical tools:
- ✅ Add, Multiply, Divide (from quickstart_fix.py)
- ✅ Subtract (NEW)
- ✅ Power/Exponentiation (NEW)
- ✅ Error handling for all edge cases
- ✅ Type safety improvements
- ✅ Boundary checks and validation
- ✅ Tool execution error handling
- ✅ Max iterations protection

Project 1.1: 改进工具调用 Agent
"""

# Standard library imports
import operator
import os
from typing import Literal
from pathlib import Path

# Third-party imports
from typing_extensions import TypedDict, Annotated

from langchain.tools import tool
from langchain.chat_models import init_chat_model
from langchain.messages import AnyMessage, SystemMessage, HumanMessage, ToolMessage
from langgraph.graph import StateGraph, START, END

# Load environment variables from .env file
try:
    from dotenv import load_dotenv
    # 获取当前文件所在目录
    current_dir = Path(__file__).parent
    env_path = current_dir / '.env'

    # 加载 .env 文件
    load_dotenv(dotenv_path=env_path)
    print(f"✅ 已加载环境变量从: {env_path}")
except ImportError:
    print("⚠️  python-dotenv 未安装，将从系统环境变量读取")
    print("   推荐安装: pip install python-dotenv")

# Optional IPython support
try:
    from IPython.display import Image, display
    HAS_IPYTHON = True
except ImportError:
    HAS_IPYTHON = False


# ============================================================================
# Step 1: Configuration and Model Setup
# ============================================================================

def get_model():
    """
    Initialize and return the LLM model based on configuration.

    Supports multiple providers:
    - anthropic: Direct Anthropic API
    - openrouter: OpenRouter unified API (recommended)
    - openai: Direct OpenAI API

    Returns:
        Initialized chat model
    """
    provider = os.getenv("LLM_PROVIDER", "anthropic").lower()
    temperature = float(os.getenv("MODEL_TEMPERATURE", "0"))

    print(f"\n🤖 正在初始化 LLM 提供者: {provider}")
    print("="*60)

    if provider == "openrouter":
        # OpenRouter 配置
        api_key = os.getenv("OPENROUTER_API_KEY")
        if not api_key:
            print(
                "❌ 错误: OPENROUTER_API_KEY 未设置\n"
                "请在 .env 文件中添加: OPENROUTER_API_KEY=your-key\n"
                "获取地址: https://openrouter.ai/keys"
            )
            raise EnvironmentError("OPENROUTER_API_KEY is required")

        model_name = os.getenv("OPENROUTER_MODEL", "anthropic/claude-3.5-sonnet")
        base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1")
        app_name = os.getenv("OPENROUTER_APP_NAME", "LangGraph-Learning")

        # 遮蔽显示密钥
        masked_key = f"{api_key[:10]}...{api_key[-4:]}"
        print(f"✅ OpenRouter API 密钥: {masked_key}")
        print(f"📦 使用模型: {model_name}")
        print(f"🌐 Base URL: {base_url}")
        print(f"📱 应用名称: {app_name}")

        # 使用 OpenRouter
        from langchain_openai import ChatOpenAI
        model = ChatOpenAI(
            model=model_name,
            openai_api_key=api_key,
            openai_api_base=base_url,
            temperature=temperature,
            default_headers={
                "HTTP-Referer": "https://github.com/yourusername/lang_learn",
                "X-Title": app_name,
            }
        )

    elif provider == "anthropic":
        # Anthropic 直接配置
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            print(
                "❌ 错误: ANTHROPIC_API_KEY 未设置\n"
                "请在 .env 文件中添加: ANTHROPIC_API_KEY=your-key\n"
                "获取地址: https://console.anthropic.com/settings/keys"
            )
            raise EnvironmentError("ANTHROPIC_API_KEY is required")

        # 遮蔽显示密钥
        masked_key = f"{api_key[:10]}...{api_key[-4:]}"
        print(f"✅ Anthropic API 密钥: {masked_key}")
        print(f"📦 使用模型: claude-sonnet-4-5-20250929")

        model = init_chat_model(
            "claude-sonnet-4-5-20250929",
            temperature=temperature
        )

    elif provider == "openai":
        # OpenAI 直接配置
        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            print(
                "❌ 错误: OPENAI_API_KEY 未设置\n"
                "请在 .env 文件中添加: OPENAI_API_KEY=your-key"
            )
            raise EnvironmentError("OPENAI_API_KEY is required")

        masked_key = f"{api_key[:10]}...{api_key[-4:]}"
        print(f"✅ OpenAI API 密钥: {masked_key}")
        print(f"📦 使用模型: gpt-4-turbo")

        from langchain_openai import ChatOpenAI
        model = ChatOpenAI(
            model="gpt-4-turbo",
            openai_api_key=api_key,
            temperature=temperature
        )

    else:
        raise ValueError(
            f"不支持的 LLM 提供者: {provider}\n"
            f"支持的提供者: anthropic, openrouter, openai"
        )

    print("="*60)
    print(f"✅ 模型初始化成功！\n")

    return model


# Initialize model
model = get_model()


# ============================================================================
# Step 2: Define Tools
# ============================================================================

@tool
def multiply(a: int, b: int) -> int:
    """Multiply `a` and `b`.

    Args:
        a: First int
        b: Second int

    Returns:
        The product of a and b
    """
    return a * b


@tool
def add(a: int, b: int) -> int:
    """Adds `a` and `b`.

    Args:
        a: First int
        b: Second int

    Returns:
        The sum of a and b
    """
    return a + b


@tool
def divide(a: int, b: int) -> float:
    """Divide `a` by `b`.

    Args:
        a: First int (dividend)
        b: Second int (divisor, must not be zero)

    Returns:
        The quotient of a divided by b

    Raises:
        ValueError: If b is zero
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


@tool
def subtract(a: int, b: int) -> int:
    """Subtract `b` from `a`.

    Args:
        a: First int (minuend)
        b: Second int (subtrahend)

    Returns:
        The difference of a minus b
    """
    return a - b


@tool
def power(base: int, exponent: int) -> int:
    """Raise `base` to the power of `exponent`.

    Args:
        base: The base number
        exponent: The exponent (must be non-negative)

    Returns:
        base raised to the power of exponent

    Raises:
        ValueError: If exponent is negative or result is too large
    """
    if exponent < 0:
        raise ValueError("Exponent must be non-negative")

    # 防止计算结果过大
    if base > 1000 or exponent > 10:
        raise ValueError("Numbers too large to compute safely")

    return base ** exponent


# Augment the LLM with tools
tools = [add, multiply, divide, subtract, power]
tools_by_name = {tool.name: tool for tool in tools}
model_with_tools = model.bind_tools(tools)


# ============================================================================
# Step 3: Define State
# ============================================================================

class MessagesState(TypedDict):
    """State for the agent containing messages and metadata."""
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int
    max_iterations: int


# ============================================================================
# Step 4: Define Nodes
# ============================================================================

def llm_call(state: MessagesState) -> dict:
    """LLM decides whether to call a tool or not.

    Args:
        state: Current state with messages and metadata

    Returns:
        Updated state with new LLM response
    """
    return {
        "messages": [
            model_with_tools.invoke(
                [
                    SystemMessage(
                        content="You are a helpful assistant tasked with performing arithmetic on a set of inputs."
                    )
                ]
                + state["messages"]
            )
        ],
        "llm_calls": state.get('llm_calls', 0) + 1
    }


def tool_node(state: MessagesState) -> dict:
    """Performs the tool call with error handling.

    Args:
        state: Current state with messages

    Returns:
        Updated state with tool execution results
    """
    # Boundary check: ensure messages exist
    if not state["messages"]:
        return {"messages": []}

    last_message = state["messages"][-1]

    # Check if the message has tool_calls attribute
    if not hasattr(last_message, 'tool_calls') or not last_message.tool_calls:
        return {"messages": []}

    result = []
    for tool_call in last_message.tool_calls:
        tool_name = tool_call["name"]
        tool_call_id = tool_call["id"]

        # Check if tool exists
        if tool_name not in tools_by_name:
            result.append(ToolMessage(
                content=f"Error: Tool '{tool_name}' not found",
                tool_call_id=tool_call_id
            ))
            continue

        # Execute tool with error handling
        try:
            tool = tools_by_name[tool_name]
            observation = tool.invoke(tool_call["args"])

            # Convert observation to string for ToolMessage
            result.append(ToolMessage(
                content=str(observation),
                tool_call_id=tool_call_id
            ))
        except ValueError as e:
            # Handle expected errors (like divide by zero)
            result.append(ToolMessage(
                content=f"Error: {str(e)}",
                tool_call_id=tool_call_id
            ))
        except Exception as e:
            # Handle unexpected errors
            result.append(ToolMessage(
                content=f"Unexpected error executing {tool_name}: {str(e)}",
                tool_call_id=tool_call_id
            ))

    return {"messages": result}


# ============================================================================
# Step 5: Define Control Flow
# ============================================================================

def should_continue(state: MessagesState) -> Literal["tool_node", END]:
    """Decide if we should continue the loop or stop.

    Args:
        state: Current state with messages and metadata

    Returns:
        "tool_node" if we should continue, END if we should stop
    """
    # Boundary check: ensure messages exist
    if not state["messages"]:
        return END

    # Check iteration limit to prevent infinite loops
    max_iterations = state.get("max_iterations", 10)
    current_iterations = state.get("llm_calls", 0)

    if current_iterations >= max_iterations:
        print(f"Warning: Reached maximum iterations ({max_iterations})")
        return END

    last_message = state["messages"][-1]

    # If the LLM makes a tool call, then perform an action
    if hasattr(last_message, 'tool_calls') and last_message.tool_calls:
        return "tool_node"

    # Otherwise, we stop (reply to the user)
    return END


# ============================================================================
# Step 6: Build Agent
# ============================================================================

# Build workflow
agent_builder = StateGraph(MessagesState)

# Add nodes
agent_builder.add_node("llm_call", llm_call)
agent_builder.add_node("tool_node", tool_node)

# Add edges to connect nodes
agent_builder.add_edge(START, "llm_call")
agent_builder.add_conditional_edges(
    "llm_call",
    should_continue,
    ["tool_node", END]
)
agent_builder.add_edge("tool_node", "llm_call")

# Compile the agent
agent = agent_builder.compile()


# ============================================================================
# Step 7: Visualization and Execution
# ============================================================================

if __name__ == "__main__":
    # Show the agent graph (if IPython is available)
    if HAS_IPYTHON:
        try:
            display(Image(agent.get_graph(xray=True).draw_mermaid_png()))
        except Exception as e:
            print(f"Could not display graph: {e}")
    else:
        print("Skipping graph visualization (IPython not available)")

    # Test cases
    test_cases = [
        "Add 3 and 4.",
        "Multiply 7 by 8, then add 5.",
        "What is 100 divided by 5?",
        "Calculate (10 + 5) * 3.",
        "Divide 10 by 0.",  # Test error handling
    ]

    for i, test_query in enumerate(test_cases, 1):
        print(f"\n{'='*60}")
        print(f"Test Case {i}: {test_query}")
        print('='*60)

        try:
            messages = [HumanMessage(content=test_query)]
            result = agent.invoke({
                "messages": messages,
                "llm_calls": 0,
                "max_iterations": 10
            })

            print(f"\nTotal LLM calls: {result.get('llm_calls', 0)}")
            print("\nMessages:")
            for m in result["messages"]:
                m.pretty_print()
        except Exception as e:
            print(f"Error processing query: {e}")
