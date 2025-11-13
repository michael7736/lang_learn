"""
Unit tests for Project 1.1 - Enhanced Tool Calling Agent

Tests for the new subtract and power tools, plus verification of tool registration.
"""

from project_1_1 import subtract, power, add, multiply, divide, tools_by_name


# ============================================================================
# Test New Tools
# ============================================================================

def test_subtract():
    """Test subtract function with various inputs."""
    assert subtract.invoke({"a": 10, "b": 3}) == 7
    assert subtract.invoke({"a": 5, "b": 10}) == -5
    assert subtract.invoke({"a": 0, "b": 0}) == 0
    assert subtract.invoke({"a": -10, "b": -5}) == -5
    assert subtract.invoke({"a": 100, "b": 50}) == 50
    print("✅ subtract() tests passed")


def test_power():
    """Test power function with valid inputs."""
    assert power.invoke({"base": 2, "exponent": 3}) == 8
    assert power.invoke({"base": 5, "exponent": 2}) == 25
    assert power.invoke({"base": 10, "exponent": 0}) == 1
    assert power.invoke({"base": 3, "exponent": 4}) == 81
    assert power.invoke({"base": 2, "exponent": 10}) == 1024
    print("✅ power() valid cases passed")


def test_power_edge_cases():
    """Test power function edge cases and error handling."""
    # 测试负指数
    try:
        power.invoke({"base": 2, "exponent": -1})
        assert False, "Should raise ValueError for negative exponent"
    except ValueError as e:
        assert "non-negative" in str(e)
        print("  ✓ Negative exponent error handled correctly")

    # 测试过大的 base
    try:
        power.invoke({"base": 1001, "exponent": 2})
        assert False, "Should raise ValueError for large base"
    except ValueError as e:
        assert "too large" in str(e)
        print("  ✓ Large base error handled correctly")

    # 测试过大的 exponent
    try:
        power.invoke({"base": 10, "exponent": 11})
        assert False, "Should raise ValueError for large exponent"
    except ValueError as e:
        assert "too large" in str(e)
        print("  ✓ Large exponent error handled correctly")

    print("✅ power() edge cases passed")


# ============================================================================
# Test Existing Tools (Regression Tests)
# ============================================================================

def test_add():
    """Test add function (regression test)."""
    assert add.invoke({"a": 3, "b": 4}) == 7
    assert add.invoke({"a": -5, "b": 10}) == 5
    assert add.invoke({"a": 0, "b": 0}) == 0
    print("✅ add() tests passed (regression)")


def test_multiply():
    """Test multiply function (regression test)."""
    assert multiply.invoke({"a": 3, "b": 4}) == 12
    assert multiply.invoke({"a": 7, "b": 8}) == 56
    assert multiply.invoke({"a": -5, "b": 3}) == -15
    print("✅ multiply() tests passed (regression)")


def test_divide():
    """Test divide function (regression test)."""
    assert divide.invoke({"a": 10, "b": 2}) == 5.0
    assert divide.invoke({"a": 100, "b": 5}) == 20.0

    # 测试除零
    try:
        divide.invoke({"a": 10, "b": 0})
        assert False, "Should raise ValueError for division by zero"
    except ValueError as e:
        assert "Cannot divide by zero" in str(e)

    print("✅ divide() tests passed (regression)")


# ============================================================================
# Test Tool Registration
# ============================================================================

def test_tools_registration():
    """Test that all 5 tools are properly registered."""
    expected_tools = ["add", "multiply", "divide", "subtract", "power"]
    for tool_name in expected_tools:
        assert tool_name in tools_by_name, f"Tool '{tool_name}' not registered"
    assert len(tools_by_name) == 5, f"Expected 5 tools, found {len(tools_by_name)}"
    print("✅ All 5 tools registered correctly")


def test_tool_metadata():
    """Test that new tools have proper metadata."""
    # Check subtract
    assert subtract.name == "subtract"
    assert subtract.description is not None
    assert "subtract" in subtract.description.lower()

    # Check power
    assert power.name == "power"
    assert power.description is not None
    assert ("power" in power.description.lower() or
            "exponent" in power.description.lower())

    print("✅ Tool metadata tests passed")


# ============================================================================
# Integration Tests
# ============================================================================

def test_combined_operations():
    """Test combinations of operations."""
    # (10 - 5) * 2 = 10
    result1 = subtract.invoke({"a": 10, "b": 5})
    result2 = multiply.invoke({"a": result1, "b": 2})
    assert result2 == 10

    # 2^3 + 4 = 12
    result1 = power.invoke({"base": 2, "exponent": 3})
    result2 = add.invoke({"a": result1, "b": 4})
    assert result2 == 12

    # (100 / 10) - 5 = 5
    result1 = divide.invoke({"a": 100, "b": 10})
    result2 = subtract.invoke({"a": int(result1), "b": 5})
    assert result2 == 5

    print("✅ Combined operations tests passed")


# ============================================================================
# Run All Tests
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("Running Unit Tests for Project 1.1")
    print("="*60 + "\n")

    tests = [
        ("Subtract (New)", test_subtract),
        ("Power (New)", test_power),
        ("Power Edge Cases (New)", test_power_edge_cases),
        ("Add (Regression)", test_add),
        ("Multiply (Regression)", test_multiply),
        ("Divide (Regression)", test_divide),
        ("Tools Registration", test_tools_registration),
        ("Tool Metadata", test_tool_metadata),
        ("Combined Operations", test_combined_operations),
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
        print("\n🎉 All tests passed! Project 1.1 Task 1 completed!")
        print("\n📋 Next steps:")
        print("1. Review test results")
        print("2. Run the agent with new tools:")
        print("   export ANTHROPIC_API_KEY='your-key'")
        print("   python project_1_1.py")
        print("3. Move on to implementing calculation history")
    else:
        print(f"\n⚠️  {failed} test(s) failed. Please fix the issues.")
