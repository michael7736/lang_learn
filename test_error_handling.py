"""
Test error handling by directly invoking tools with problematic inputs
"""

from quickstart_fix import divide, tools_by_name
from langchain.messages import ToolMessage

print("="*60)
print("Testing Direct Tool Invocation Error Handling")
print("="*60)

# Test 1: Direct divide by zero
print("\nTest 1: Direct divide by zero")
print("-"*60)
try:
    result = divide.invoke({"a": 10, "b": 0})
    print(f"❌ FAILED: Should have raised ValueError, got {result}")
except ValueError as e:
    print(f"✅ PASSED: Caught ValueError - {e}")
except Exception as e:
    print(f"❌ FAILED: Wrong exception type - {type(e).__name__}: {e}")

# Test 2: Simulate tool_node behavior with divide by zero
print("\nTest 2: Simulate tool_node with divide by zero")
print("-"*60)
try:
    tool = tools_by_name["divide"]
    observation = tool.invoke({"a": 10, "b": 0})
    print(f"❌ FAILED: Should have raised ValueError, got {observation}")
except ValueError as e:
    # This is what we expect - the tool should raise ValueError
    # In the actual tool_node, this would be caught and converted to a ToolMessage
    error_message = ToolMessage(
        content=f"Error: {str(e)}",
        tool_call_id="test_call_id"
    )
    print(f"✅ PASSED: Would create ToolMessage with content: '{error_message.content}'")
except Exception as e:
    print(f"❌ FAILED: Wrong exception type - {type(e).__name__}: {e}")

# Test 3: Test invalid tool name
print("\nTest 3: Invalid tool name")
print("-"*60)
tool_name = "nonexistent_tool"
if tool_name not in tools_by_name:
    error_message = ToolMessage(
        content=f"Error: Tool '{tool_name}' not found",
        tool_call_id="test_call_id"
    )
    print(f"✅ PASSED: Would create ToolMessage with content: '{error_message.content}'")
else:
    print(f"❌ FAILED: Tool should not exist")

print("\n" + "="*60)
print("All error handling tests completed!")
print("="*60)
