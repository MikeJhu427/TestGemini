"""
井字遊戲的核心邏輯實作。
"""

class TicTacToeGame:
    """
    井字遊戲的遊戲邏輯類別。
    管理棋盤狀態、玩家輪替、落子、勝負判斷及和局判斷。
    """

    def __init__(self) -> None:
        """
        初始化井字遊戲。
        建立一個空的 3x3 棋盤，設定起始玩家為 'X'，並清除勝者狀態。
        """
        self.board: list[list[str]] = [['' for _ in range(3)] for _ in range(3)]
        self.current_player: str = 'X'
        self.winner: str | None = None # None: 遊戲進行中, 'X'/'O': 玩家獲勝, 'Draw': 和局

    def make_move(self, row: int, col: int) -> bool:
        """
        在指定位置進行落子。

        Args:
            row (int): 落子的行索引 (0-2)。
            col (int): 落子的列索引 (0-2)。

        Returns:
            bool: 如果落子成功則返回 True，否則返回 False (例如，位置已被佔用)。

        Raises:
            ValueError: 如果行或列索引超出有效範圍 (0-2)。
        """
        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError("Row and column must be between 0 and 2.")

        if self.board[row][col] != '':
            return False # 位置已被佔用

        if self.winner is not None:
            return False # 遊戲已結束

        self.board[row][col] = self.current_player
        self._check_game_status()

        if self.winner is None: # 只有在遊戲尚未結束時才切換玩家
            self._switch_player()
        return True

    def _check_game_status(self) -> None:
        """
        檢查當前遊戲狀態，判斷是否有贏家或是否為和局。
        如果發現贏家，則設定 self.winner 為該玩家。
        如果棋盤已滿且無贏家，則設定 self.winner 為 'Draw'。
        """
        if self._check_winner():
            self.winner = self.current_player
        elif self.is_board_full():
            self.winner = 'Draw'

    def _check_winner(self) -> bool:
        """
        檢查當前棋盤是否有玩家連成一線獲勝。

        Returns:
            bool: 如果有玩家獲勝則返回 True，否則返回 False。
        """
        player = self.current_player
        # 檢查行
        for i in range(3):
            if all(self.board[i][j] == player for j in range(3)):
                return True
        # 檢查列
        for j in range(3):
            if all(self.board[i][j] == player for i in range(3)):
                return True
        # 檢查主對角線
        if all(self.board[i][i] == player for i in range(3)):
            return True
        # 檢查副對角線
        if all(self.board[i][2 - i] == player for i in range(3)):
            return True
        return False

    def is_board_full(self) -> bool:
        """
        檢查棋盤是否已滿。

        Returns:
            bool: 如果棋盤所有格子都已被佔用則返回 True，否則返回 False。
        """
        for row in self.board:
            if '' in row:
                return False
        return True

    def is_draw(self) -> bool:
        """
        判斷當前遊戲是否為和局。

        Returns:
            bool: 如果棋盤已滿且無人獲勝則返回 True，否則返回 False。
        """
        return self.is_board_full() and not self._check_winner()

    def reset_game(self) -> None:
        """
        重置遊戲到初始狀態。
        清空棋盤，將當前玩家設為 'X'，並清除勝者狀態。
        """
        self.board = [['' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'
        self.winner = None

    def _switch_player(self) -> None:
        """
        切換當前玩家。
        """
        self.current_player = 'O' if self.current_player == 'X' else 'X'
