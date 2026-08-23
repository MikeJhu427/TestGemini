class TicTacToe:
    """
    實作經典圈圈叉叉（Tic-Tac-Toe）遊戲的核心邏輯。

    棋盤為 3x3 網格，玩家使用 'X' 或 'O' 標記。
    """

    BOARD_SIZE: int = 3
    EMPTY_CELL: str = ' '
    PLAYER_X: str = 'X'
    PLAYER_O: str = 'O'

    def __init__(self) -> None:
        """
        初始化 TicTacToe 遊戲。

        建立一個 3x3 的空白棋盤。
        """
        self._board: list[list[str]] = [[self.EMPTY_CELL for _ in range(self.BOARD_SIZE)] for _ in range(self.BOARD_SIZE)]

    def make_move(self, row: int, col: int, player: str) -> bool:
        """
        在指定座標放置玩家標記。

        Args:
            row (int): 棋盤的行索引 (0-2)。
            col (int): 棋盤的列索引 (0-2)。
            player (str): 玩家標記 ('X' 或 'O')。

        Returns:
            bool: 如果落子成功則回傳 True。

        Raises:
            IndexError: 如果座標 (row, col) 超出棋盤範圍 (0-2)。
            ValueError: 如果該格已被佔用，或玩家標記無效。
        """
        if not (0 <= row < self.BOARD_SIZE and 0 <= col < self.BOARD_SIZE):
            raise IndexError(f"座標 ({row}, {col}) 超出棋盤範圍 (0-{self.BOARD_SIZE-1})。")

        if player not in (self.PLAYER_X, self.PLAYER_O):
            raise ValueError(f"無效的玩家標記 '{player}'。玩家標記必須是 '{self.PLAYER_X}' 或 '{self.PLAYER_O}'。")

        if self._board[row][col] != self.EMPTY_CELL:
            raise ValueError(f"座標 ({row}, {col}) 已被佔用。")

        self._board[row][col] = player
        return True

    def _check_line(self, line: list[str]) -> str | None:
        """
        檢查一條線（行、列或對角線）是否有贏家。

        Args:
            line (list[str]): 包含三個單元的列表。

        Returns:
            str | None: 如果有贏家則回傳贏家標記 ('X' 或 'O')，否則回傳 None。
        """
        if line[0] != self.EMPTY_CELL and line[0] == line[1] == line[2]:
            return line[0]
        return None

    def check_winner(self) -> str | None:
        """
        檢查棋盤上是否有贏家。

        檢查所有橫排、直排和兩條對角線。

        Returns:
            str | None: 如果有贏家則回傳贏家標記 ('X' 或 'O')，否則回傳 None。
        """
        # 檢查橫排
        for row in self._board:
            winner = self._check_line(row)
            if winner:
                return winner

        # 檢查直排
        for col_idx in range(self.BOARD_SIZE):
            column = [self._board[row_idx][col_idx] for row_idx in range(self.BOARD_SIZE)]
            winner = self._check_line(column)
            if winner:
                return winner

        # 檢查主對角線 (從左上到右下)
        main_diagonal = [self._board[i][i] for i in range(self.BOARD_SIZE)]
        winner = self._check_line(main_diagonal)
        if winner:
                return winner

        # 檢查副對角線 (從右上到左下)
        anti_diagonal = [self._board[i][self.BOARD_SIZE - 1 - i] for i in range(self.BOARD_SIZE)]
        winner = self._check_line(anti_diagonal)
        if winner:
                return winner

        return None

    def is_board_full(self) -> bool:
        """
        檢查棋盤是否已下滿。

        Returns:
            bool: 如果棋盤已滿則回傳 True，否則回傳 False。
        """
        for row in self._board:
            if self.EMPTY_CELL in row:
                return False
        return True

    def is_game_over(self) -> tuple[bool, str | None]:
        """
        判斷遊戲是否結束。

        遊戲結束的條件是：有玩家獲勝，或者棋盤已滿（和局）。

        Returns:
            tuple[bool, str | None]: 一個元組，第一個元素表示遊戲是否結束 (True/False)，
                                     第二個元素表示獲勝者標記 ('X'/'O')，如果和局或遊戲未結束則為 None。
        """
        winner = self.check_winner()
        if winner:
            return True, winner
        if self.is_board_full():
            return True, None  # 和局
        return False, None

    def reset(self) -> None:
        """
        清空棋盤，重設遊戲到初始狀態。
        """
        self._board = [[self.EMPTY_CELL for _ in range(self.BOARD_SIZE)] for _ in range(self.BOARD_SIZE)]

    def render_board(self) -> str:
        """
        回傳排版美觀的 ASCII 文字棋盤字串。

        方便在終端機顯示遊戲狀態。

        Returns:
            str: 格式化的棋盤字串。
        """
        board_str_lines: list[str] = []
        for i, row in enumerate(self._board):
            board_str_lines.append(f" {row[0]} | {row[1]} | {row[2]} ")
            if i < self.BOARD_SIZE - 1:
                board_str_lines.append("---+---+---")
        return "\n".join(board_str_lines)
