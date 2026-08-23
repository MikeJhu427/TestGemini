from typing import Optional, List, Tuple

class TicTacToe:
    """
    圈圈叉叉遊戲的核心邏輯類別。

    負責管理遊戲板狀態、玩家移動、勝負判斷以及電腦玩家的 Minimax 決策。
    """

    def __init__(self) -> None:
        """
        初始化遊戲板和當前玩家。
        """
        self.board: List[List[str]] = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player: str = 'X'

    def reset_game(self) -> None:
        """
        重置遊戲板至初始狀態，並將當前玩家設為 'X'。
        """
        self.board = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player = 'X'

    def make_move(self, row: int, col: int, player: str) -> bool:
        """
        在指定位置落子。

        Args:
            row (int): 落子的行索引 (0-2)。
            col (int): 落子的列索引 (0-2)。
            player (str): 落子的玩家標誌 ('X' 或 'O')。

        Returns:
            bool: 如果落子成功則返回 True，否則返回 False (例如：位置無效或已被佔用)。

        Raises:
            ValueError: 如果行或列索引超出範圍。
            TypeError: 如果 player 不是 'X' 或 'O'。
        """
        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError("行或列索引超出範圍 (0-2)。")
        if player not in ['X', 'O']:
            raise TypeError("玩家標誌必須是 'X' 或 'O'。")

        if self.board[row][col] == ' ':
            self.board[row][col] = player
            return True
        return False

    def undo_move(self, row: int, col: int) -> None:
        """
        撤銷在指定位置的落子，將該位置清空。

        Args:
            row (int): 撤銷的行索引。
            col (int): 撤銷的列索引。
        """
        if 0 <= row < 3 and 0 <= col < 3:
            self.board[row][col] = ' '

    def check_winner(self) -> Optional[str]:
        """
        檢查當前遊戲板是否有玩家獲勝。

        Returns:
            Optional[str]: 如果 'X' 獲勝則返回 'X'，'O' 獲勝則返回 'O'，否則返回 None。
        """
        # 檢查行
        for row in self.board:
            if row[0] != ' ' and row[0] == row[1] == row[2]:
                return row[0]

        # 檢查列
        for col_idx in range(3):
            if self.board[0][col_idx] != ' ' and \
               self.board[0][col_idx] == self.board[1][col_idx] == self.board[2][col_idx]:
                return self.board[0][col_idx]

        # 檢查對角線
        if self.board[0][0] != ' ' and self.board[0][0] == self.board[1][1] == self.board[2][2]:
            return self.board[0][0]
        if self.board[0][2] != ' ' and self.board[0][2] == self.board[1][1] == self.board[2][0]:
            return self.board[0][2]

        return None

    def is_board_full(self) -> bool:
        """
        檢查遊戲板是否已滿。

        Returns:
            bool: 如果遊戲板已滿則返回 True，否則返回 False。
        """
        for row in self.board:
            if ' ' in row:
                return False
        return True

    def get_empty_cells(self) -> List[Tuple[int, int]]:
        """
        獲取所有空閒的單元格座標。

        Returns:
            List[Tuple[int, int]]: 一個包含 (row, col) 元組的列表，表示所有空閒的單元格。
        """
        empty_cells = []
        for r in range(3):
            for c in range(3):
                if self.board[r][c] == ' ':
                    empty_cells.append((r, c))
        return empty_cells

    def _evaluate(self, ai_player: str, human_player: str) -> int:
        """
        評估當前遊戲板狀態的得分。

        Args:
            ai_player (str): 電腦玩家的標誌 ('X' 或 'O')。
            human_player (str): 人類玩家的標誌 ('X' 或 'O')。

        Returns:
            int: 如果 AI 獲勝返回 10，人類獲勝返回 -10，平手返回 0。
        """
        winner = self.check_winner()
        if winner == ai_player:
            return 10
        elif winner == human_player:
            return -10
        return 0

    def _minimax(self, board: List[List[str]], depth: int, is_maximizing_player: bool, ai_player: str, human_player: str) -> int:
        """
        Minimax 演算法的遞迴實現，用於計算最佳移動的得分。

        Args:
            board (List[List[str]]): 當前的遊戲板狀態。
            depth (int): 當前遞迴的深度。
            is_maximizing_player (bool): 如果為 True，表示當前是 AI 玩家在尋求最大化得分；
                                         如果為 False，表示是人類玩家在尋求最小化得分。
            ai_player (str): 電腦玩家的標誌 ('X' 或 'O')。
            human_player (str): 人類玩家的標誌 ('X' 或 'O')。

        Returns:
            int: 當前遊戲狀態的最佳得分。
        """
        score = self._evaluate(ai_player, human_player)

        # 終止條件：遊戲結束或達到最大深度 (這裡不限制深度，因為棋盤小)
        if score == 10 or score == -10:
            return score
        if self.is_board_full():
            return 0

        if is_maximizing_player:
            best_score = -float('inf')
            for r, c in self.get_empty_cells():
                self.board[r][c] = ai_player
                best_score = max(best_score, self._minimax(self.board, depth + 1, False, ai_player, human_player))
                self.board[r][c] = ' '  # 撤銷移動
            return best_score
        else:
            best_score = float('inf')
            for r, c in self.get_empty_cells():
                self.board[r][c] = human_player
                best_score = min(best_score, self._minimax(self.board, depth + 1, True, ai_player, human_player))
                self.board[r][c] = ' '  # 撤銷移動
            return best_score

    def get_best_move(self, ai_player: str) -> Tuple[int, int]:
        """
        使用 Minimax 演算法計算電腦玩家的最佳移動。

        Args:
            ai_player (str): 電腦玩家的標誌 ('X' 或 'O')。

        Returns:
            Tuple[int, int]: 最佳移動的 (row, col) 座標。

        Raises:
            ValueError: 如果遊戲板已滿，無法進行移動。
        """
        if self.is_board_full():
            raise ValueError("遊戲板已滿，無法計算最佳移動。")

        human_player = 'X' if ai_player == 'O' else 'O'
        best_score = -float('inf')
        best_move = (-1, -1)

        for r, c in self.get_empty_cells():
            self.board[r][c] = ai_player
            score = self._minimax(self.board, 0, False, ai_player, human_player)
            self.board[r][c] = ' '  # 撤銷移動

            if score > best_score:
                best_score = score
                best_move = (r, c)

        return best_move

