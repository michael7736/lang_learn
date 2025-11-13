"""
Unit tests for quickstart_fix.py

Tests the individual components without requiring API calls.
"""

from quickstart_fix import multiply, add, divide, tools_by_name


# ============================================================================
# Test Tool Functions
# ============================================================================

def test_add():
    """Test add function with various inputs."""
    assert add.invoke({"a": 3, "b": 4}) == 7
    assert add.invoke({"a": -5, "b": 10}) == 5
    assert add.invoke({"a": 0, "b": 0}) == 0
    assert add.invoke({"a": -3, "b": -7}) == -10
    print("✅ add() tests passed")


def test_multiply():
    """Test multiply function with various inputs."""
    assert multiply.invoke({"a": 3, "b": 4}) == 12
    assert multiply.invoke({"a": 7, "b": 8}) == 56
    assert multiply.invoke({"a": -5, "b": 3}) == -15
    assert multiply.invoke({"a": 0, "b": 100}) == 0
    print("✅ multiply() tests passed")


def test_divide_valid():
    """Test divide function with valid inputs."""
    assert divide.invoke({"a": 10, "b": 2}) == 5.0
    assert divide.invoke({"a": 100, "b": 5}) == 20.0
    assert divide.invoke({"a": 7, "b": 2}) == 3.5
    assert divide.invoke({"a": -10, "b": 2}) == -5.0
    print("✅ divide() valid cases passed")


def test_divide_by_zero():
    """Test divide function with zero divisor."""
    try:
        result = divide.invoke({"a": 10, "b": 0})
        assert False, "Should have raised ValueError"
    except ValueError as e:
        assert str(e) == "Cannot divide by zero"
        print("✅ divide() zero check passed")


def test_tools_registration():
    """Test that all tools are properly registered."""
    assert "add" in tools_by_name
    assert "multiply" in tools_by_name
    assert "divide" in tools_by_name
    assert len(tools_by_name) == 3
    print("✅ tools registration passed")


def test_tool_metadata():
    """Test that tools have proper metadata."""
    # Check that tools have names
    assert add.name == "add"
    assert multiply.name == "multiply"
    assert divide.name == "divide"

    # Check that tools have descriptions
    assert add.description is not None
    assert "add" in add.description.lower() or "sum" in add.description.lower()

    assert multiply.description is not None
    assert "multiply" in multiply.description.lower()

    assert divide.description is not None
    assert "divide" in divide.description.lower()

    print("✅ tool metadata tests passed")


# ============================================================================
# Test Edge Cases
# ============================================================================

def test_large_numbers():
    """Test with large numbers."""
    assert add.invoke({"a": 1000000, "b": 2000000}) == 3000000
    assert multiply.invoke({"a": 1000, "b": 1000}) == 1000000
    assert divide.invoke({"a": 1000000, "b": 1000}) == 1000.0
    print("✅ large number tests passed")


def test_negative_numbers():
    """Test with negative numbers."""
    assert add.invoke({"a": -10, "b": -20}) == -30
    assert multiply.invoke({"a": -5, "b": -5}) == 25
    assert divide.invoke({"a": -20, "b": -4}) == 5.0
    print("✅ negative number tests passed")


# ============================================================================
# Run All Tests
# ============================================================================

if __name__ == "__main__":
    print("\n" + "="*60)
    print("Running Unit Tests for quickstart_fix.py")
    print("="*60 + "\n")

    tests = [
        ("Addition", test_add),
        ("Multiplication", test_multiply),
        ("Division (valid)", test_divide_valid),
        ("Division by Zero", test_divide_by_zero),
        ("Tools Registration", test_tools_registration),
        ("Tool Metadata", test_tool_metadata),
        ("Large Numbers", test_large_numbers),
        ("Negative Numbers", test_negative_numbers),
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
    else:
        print(f"\n⚠️  {failed} test(s) failed")
