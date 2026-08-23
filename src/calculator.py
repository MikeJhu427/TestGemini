"""
此模組提供一個簡單的計算機功能。
"""

from typing import Union


class Calculator:
    """
    Calculator 類別提供基本的四則運算功能。
    支援加法、減法、乘法和除法。
    """

    def _validate_numeric_input(self, a: Union[int, float], b: Union[int, float]) -> None:
        """
        驗證輸入參數是否為數值型別 (int 或 float)。

        Args:
            a (Union[int, float]): 第一個運算元。
            b (Union[int, float]): 第二個運算元。

        Raises:
            TypeError: 如果任一參數不是 int 或 float 型別。
        """
        if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
            raise TypeError("所有運算元必須是數值型別 (int 或 float)。")

    def add(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        執行兩個數值的加法運算。

        Args:
            a (Union[int, float]): 第一個加數。
            b (Union[int, float]): 第二個加數。

        Returns:
            Union[int, float]: 兩個數值的和。

        Raises:
            TypeError: 如果任一參數不是 int 或 float 型別。
        """
        self._validate_numeric_input(a, b)
        return a + b

    def subtract(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        執行兩個數值的減法運算。

        Args:
            a (Union[int, float]): 被減數。
            b (Union[int, float]): 減數。

        Returns:
            Union[int, float]: 兩個數值的差。

        Raises:
            TypeError: 如果任一參數不是 int 或 float 型別。
        """
        self._validate_numeric_input(a, b)
        return a - b

    def multiply(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        執行兩個數值的乘法運算。

        Args:
            a (Union[int, float]): 第一個乘數。
            b (Union[int, float]): 第二個乘數。

        Returns:
            Union[int, float]: 兩個數值的積。

        Raises:
            TypeError: 如果任一參數不是 int 或 float 型別。
        """
        self._validate_numeric_input(a, b)
        return a * b

    def divide(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        執行兩個數值的除法運算。

        Args:
            a (Union[int, float]): 被除數。
            b (Union[int, float]): 除數。

        Returns:
            Union[int, float]: 兩個數值的商。

        Raises:
            TypeError: 如果任一參數不是 int 或 float 型別。
            ZeroDivisionError: 如果除數為零。
        """
        self._validate_numeric_input(a, b)
        if b == 0:
            raise ZeroDivisionError("除數不能為零。")
        return a / b
