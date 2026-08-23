"""
此模組包含針對 src.calculator 模組中 Calculator 類別的單元測試。
"""

import pytest
from src.calculator import Calculator


@pytest.fixture
def calculator() -> Calculator:
    """
    提供一個 Calculator 實例供測試使用。

    Returns:
        Calculator: 一個 Calculator 實例。
    """
    return Calculator()


def test_add_integers_normal(calculator: Calculator) -> None:
    """
    測試整數加法運算的正常情境。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.add(1, 2) == 3
    assert calculator.add(-1, 1) == 0
    assert calculator.add(0, 0) == 0


def test_add_floats_normal(calculator: Calculator) -> None:
    """
    測試浮點數加法運算的正常情境。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.add(1.5, 2.5) == 4.0
    assert calculator.add(-1.0, 0.5) == -0.5
    assert calculator.add(0.1, 0.2) == pytest.approx(0.3)


def test_add_large_numbers(calculator: Calculator) -> None:
    """
    測試大數值加法運算。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.add(1_000_000_000, 2_000_000_000) == 3_000_000_000
    assert calculator.add(1.23e20, 4.56e20) == pytest.approx(5.79e20)


def test_add_type_error(calculator: Calculator) -> None:
    """
    測試加法運算中非數值型別輸入時是否拋出 TypeError。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    with pytest.raises(TypeError, match="所有運算元必須是數值型別"):
        calculator.add(1, "2")
    with pytest.raises(TypeError, match="所有運算元必須是數值型別"):
        calculator.add("1", 2)
    with pytest.raises(TypeError, match="所有運算元必須是數值型別"):
        calculator.add(None, 2)
    with pytest.raises(TypeError, match="所有運算元必須是數值型別"):
        calculator.add(1, [2])


def test_subtract_integers_normal(calculator: Calculator) -> None:
    """
    測試整數減法運算的正常情境。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.subtract(5, 3) == 2
    assert calculator.subtract(3, 5) == -2
    assert calculator.subtract(0, 0) == 0
    assert calculator.subtract(-5, -3) == -2


def test_subtract_floats_normal(calculator: Calculator) -> None:
    """
    測試浮點數減法運算的正常情境。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.subtract(5.5, 2.5) == 3.0
    assert calculator.subtract(2.5, 5.5) == -3.0
    assert calculator.subtract(0.3, 0.1) == pytest.approx(0.2)


def test_subtract_large_numbers(calculator: Calculator) -> None:
    """
    測試大數值減法運算。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.subtract(3_000_000_000, 1_000_000_000) == 2_000_000_000
    assert calculator.subtract(5.79e20, 1.23e20) == pytest.approx(4.56e20)


def test_subtract_type_error(calculator: Calculator) -> None:
    """
    測試減法運算中非數值型別輸入時是否拋出 TypeError。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    with pytest.raises(TypeError, match="所有運算元必須是數值型別"):
        calculator.subtract(1, "2")


def test_multiply_integers_normal(calculator: Calculator) -> None:
    """
    測試整數乘法運算的正常情境。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.multiply(2, 3) == 6
    assert calculator.multiply(-2, 3) == -6
    assert calculator.multiply(0, 5) == 0
    assert calculator.multiply(-2, -3) == 6


def test_multiply_floats_normal(calculator: Calculator) -> None:
    """
    測試浮點數乘法運算的正常情境。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.multiply(2.5, 2.0) == 5.0
    assert calculator.multiply(-1.5, 2.0) == -3.0
    assert calculator.multiply(0.1, 0.2) == pytest.approx(0.02)


def test_multiply_large_numbers(calculator: Calculator) -> None:
    """
    測試大數值乘法運算。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.multiply(1_000_000, 2_000) == 2_000_000_000
    assert calculator.multiply(1.2e10, 3.0e10) == pytest.approx(3.6e20)


def test_multiply_type_error(calculator: Calculator) -> None:
    """
    測試乘法運算中非數值型別輸入時是否拋出 TypeError。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    with pytest.raises(TypeError, match="所有運算元必須是數值型別"):
        calculator.multiply(1, "2")


def test_divide_integers_normal(calculator: Calculator) -> None:
    """
    測試整數除法運算的正常情境。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.divide(6, 3) == 2.0
    assert calculator.divide(7, 2) == 3.5
    assert calculator.divide(-6, 3) == -2.0
    assert calculator.divide(0, 5) == 0.0


def test_divide_floats_normal(calculator: Calculator) -> None:
    """
    測試浮點數除法運算的正常情境。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.divide(5.0, 2.0) == 2.5
    assert calculator.divide(0.6, 0.3) == pytest.approx(2.0)


def test_divide_large_numbers(calculator: Calculator) -> None:
    """
    測試大數值除法運算。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    assert calculator.divide(1_000_000_000, 2) == 500_000_000.0
    assert calculator.divide(3.6e20, 1.2e10) == pytest.approx(3.0e10)


def test_divide_by_zero_error(calculator: Calculator) -> None:
    """
    測試除法運算中除數為零時是否拋出 ZeroDivisionError。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    with pytest.raises(ZeroDivisionError, match="除數不能為零"):
        calculator.divide(1, 0)
    with pytest.raises(ZeroDivisionError, match="除數不能為零"):
        calculator.divide(0, 0)


def test_divide_type_error(calculator: Calculator) -> None:
    """
    測試除法運算中非數值型別輸入時是否拋出 TypeError。

    Args:
        calculator (Calculator): pytest fixture 提供的 Calculator 實例。
    """
    with pytest.raises(TypeError, match="所有運算元必須是數值型別"):
        calculator.divide(1, "2")
