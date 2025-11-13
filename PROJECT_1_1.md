# 实践项目 1.1：改进工具调用 Agent

## 🎯 项目目标

在 quickstart_fix.py 基础上添加新功能，巩固对 LangGraph 基础概念的理解。

## 📝 任务列表

### 任务 1：添加新工具（30分钟）

在 quickstart_fix.py 中添加以下工具：

#### 1. 减法工具
```python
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
```

#### 2. 幂运算工具
```python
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
```

### 任务 2：添加计算历史记录（1小时）

修改状态定义，添加历史记录功能：

```python
from datetime import datetime

class MessagesState(TypedDict):
    """State for the agent containing messages and metadata."""
    messages: Annotated[list[AnyMessage], operator.add]
    llm_calls: int
    max_iterations: int
    calculation_history: list[dict]  # 新增：计算历史


def tool_node(state: MessagesState) -> dict:
    """Performs the tool call with error handling."""
    # ... 现有代码 ...

    history_entries = []

    for tool_call in last_message.tool_calls:
        tool_name = tool_call["name"]
        tool_call_id = tool_call["id"]

        # ... 现有的工具执行代码 ...

        # 记录到历史
        history_entries.append({
            "timestamp": datetime.now().isoformat(),
            "tool": tool_name,
            "args": tool_call["args"],
            "result": str(observation),
            "success": True
        })

    return {
        "messages": result,
        "calculation_history": history_entries
    }
```

### 任务 3：编写单元测试（45分钟）

创建 `test_project_1_1.py`：

```python
"""
Unit tests for Project 1.1
"""

from project_1_1 import subtract, power, tools_by_name


def test_subtract():
    """Test subtract function"""
    assert subtract.invoke({"a": 10, "b": 3}) == 7
    assert subtract.invoke({"a": 5, "b": 10}) == -5
    assert subtract.invoke({"a": 0, "b": 0}) == 0
    print("✅ subtract() tests passed")


def test_power():
    """Test power function"""
    assert power.invoke({"base": 2, "exponent": 3}) == 8
    assert power.invoke({"base": 5, "exponent": 2}) == 25
    assert power.invoke({"base": 10, "exponent": 0}) == 1
    print("✅ power() tests passed")


def test_power_edge_cases():
    """Test power function edge cases"""
    # 测试负指数
    try:
        power.invoke({"base": 2, "exponent": -1})
        assert False, "Should raise ValueError for negative exponent"
    except ValueError as e:
        assert "non-negative" in str(e)

    # 测试过大的数
    try:
        power.invoke({"base": 1001, "exponent": 2})
        assert False, "Should raise ValueError for large base"
    except ValueError as e:
        assert "too large" in str(e)

    print("✅ power() edge cases passed")


def test_tools_registration():
    """Test that all tools are properly registered"""
    expected_tools = ["add", "multiply", "divide", "subtract", "power"]
    for tool_name in expected_tools:
        assert tool_name in tools_by_name
    print("✅ All 5 tools registered")


if __name__ == "__main__":
    print("="*60)
    print("Running Project 1.1 Tests")
    print("="*60 + "\n")

    tests = [
        ("Subtract", test_subtract),
        ("Power", test_power),
        ("Power Edge Cases", test_power_edge_cases),
        ("Tools Registration", test_tools_registration),
    ]

    passed = 0
    failed = 0

    for test_name, test_func in tests:
        try:
            print(f"\nTest: {test_name}")
            print("-" * 60)
            test_func()
            passed += 1
        except AssertionError as e:
            print(f"❌ FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"❌ ERROR: {e}")
            failed += 1

    print("\n" + "="*60)
    print(f"Test Results: {passed} passed, {failed} failed")
    print("="*60)

    if failed == 0:
        print("\n🎉 All tests passed!")
```

### 任务 4：添加历史查看功能（30分钟）

在主程序中添加历史展示：

```python
def display_calculation_history(history: list[dict]):
    """Display calculation history in a formatted way"""
    if not history:
        print("\n📝 No calculations in history")
        return

    print("\n📝 Calculation History:")
    print("="*60)
    for i, entry in enumerate(history, 1):
        success_icon = "✅" if entry["success"] else "❌"
        print(f"{success_icon} {i}. {entry['tool']}({entry['args']}) = {entry['result']}")
    print("="*60)


# 在主程序中使用
if __name__ == "__main__":
    # ... 现有代码 ...

    result = agent.invoke({
        "messages": messages,
        "llm_calls": 0,
        "max_iterations": 10,
        "calculation_history": []
    })

    # 显示历史
    if "calculation_history" in result:
        display_calculation_history(result["calculation_history"])
```

## ✅ 验收标准

完成后，您的程序应该能够：

1. ✅ 支持 5 种数学运算（加、减、乘、除、幂）
2. ✅ 正确处理幂运算的边界情况（负指数、过大的数）
3. ✅ 记录所有计算历史
4. ✅ 所有单元测试通过
5. ✅ 能够显示格式化的计算历史

## 🧪 测试用例

运行以下测试确保功能正常：

```bash
# 测试用例 1：基本运算
输入："Calculate 15 minus 7"
期望：调用 subtract(15, 7)，返回 8

# 测试用例 2：幂运算
输入："What is 3 to the power of 4?"
期望：调用 power(3, 4)，返回 81

# 测试用例 3：复杂表达式
输入："Calculate (10 + 5) raised to the power of 2, then subtract 50"
期望：
  1. add(10, 5) → 15
  2. power(15, 2) → 225
  3. subtract(225, 50) → 175

# 测试用例 4：错误处理
输入："Calculate 2 to the power of -3"
期望：返回错误消息（负指数不允许）

# 测试用例 5：历史记录
执行多个计算后，应显示完整的计算历史
```

## 🎓 学习要点

完成这个项目后，您应该掌握：

1. **工具定义**：如何使用 `@tool` 装饰器定义新工具
2. **错误处理**：如何在工具中处理边界情况
3. **状态扩展**：如何向状态添加新字段
4. **数据收集**：如何在执行过程中收集和存储数据
5. **测试编写**：如何为新功能编写全面的单元测试

## 📂 项目结构

完成后，您应该有以下文件：

```
/Users/mdwong001/lang/overview/
├── quickstart_fix.py          # 原始修复版本
├── project_1_1.py             # 新项目文件
├── test_project_1_1.py        # 单元测试
└── PROJECT_1_1.md             # 本文档
```

## 🚀 开始实现

1. 复制 `quickstart_fix.py` 为 `project_1_1.py`
2. 按照任务顺序逐步实现
3. 每完成一个任务，运行测试验证
4. 记录遇到的问题和解决方案

## 💡 扩展挑战（可选）

如果您觉得太简单，可以尝试：

1. **添加更多工具**：平方根、取模、阶乘等
2. **持久化历史**：将历史保存到文件
3. **统计功能**：统计最常用的工具、平均执行时间等
4. **错误恢复**：失败的计算可以重试
5. **表达式解析**：支持更复杂的数学表达式

祝您学习愉快！遇到问题随时查阅文档或提问。
