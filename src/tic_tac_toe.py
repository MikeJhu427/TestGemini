from typing import List, Tuple, Optional

class TicTacToe:
    """
    井字遊戲 (Tic-Tac-Toe) 邏輯實作。
    提供遊戲板狀態管理、落子、勝負判斷、平局判斷以及基於 Minimax 演算法的最佳落子建議。
    """

    def __init__(self) -> None:
        """
        初始化井字遊戲板。
        遊戲板為 3x3 的二維列表，初始時所有格子皆為空 (' ')。
        當前玩家預設為 'X'。
        """
        self.board: List[List[str]] = [[' ' for _ in range(3)] for _ in range(3)]
        self.current_player: str = 'X'

    def make_move(self, row: int, col: int) -> bool:
        """
        在指定位置落子。

        Args:
            row (int): 落子的行索引 (0-2)。
            col (int): 落子的列索引 (0-2)。

        Returns:
            bool: 如果落子成功則返回 True，否則返回 False (例如位置無效或已被佔用)。

        Raises:
            ValueError: 如果 row 或 col 超出有效範圍 (0-2)。
            TypeError: 如果 row 或 col 不是整數型別。
        """
        if not isinstance(row, int) or not isinstance(col, int):
            raise TypeError("行和列索引必須是整數。")
        if not (0 <= row < 3 and 0 <= col < 3):
            raise ValueError("行和列索引必須在 0 到 2 之間。")
        if self.board[row][col] != ' ':
            return False  # 位置已被佔用

        self.board[row][col] = self.current_player
        self.current_player = 'O' if self.current_player == 'X' else 'X'
        return True

    def check_winner(self, board: Optional[List[List[str]]] = None) -> Optional[str]:
        """
        檢查當前遊戲板是否有贏家。

        Args:
            board (Optional[List[List[str]]]): 要檢查的遊戲板。如果為 None，則使用當前實例的遊戲板。

        Returns:
            Optional[str]: 如果 'X' 贏，返回 'X'；如果 'O' 贏，返回 'O'；否則返回 None。
        """
        current_board = board if board is not None else self.board

        # 檢查行
        for r in range(3):
            if current_board[r][0] == current_board[r][1] == current_board[r][2] and current_board[r][0] != ' ':
                return current_board[r][0]
        # 檢查列
        for c in range(3):
            if current_board[0][c] == current_board[1][c] == current_board[2][c] and current_board[0][c] != ' ':
                return current_board[0][c]
        # 檢查對角線
        if current_board[0][0] == current_board[1][1] == current_board[2][2] and current_board[0][0] != ' ':
            return current_board[0][0]
        if current_board[0][2] == current_board[1][1] == current_board[2][0] and current_board[0][2] != ' ':
            return current_board[0][2]
        return None

    def is_board_full(self, board: Optional[List[List[str]]] = None) -> bool:
        """
        檢查遊戲板是否已滿。

        Args:
            board (Optional[List[List[str]]]): 要檢查的遊戲板。如果為 None，則使用當前實例的遊戲板。

        Returns:
            bool: 如果遊戲板已滿，返回 True；否則返回 False。
        """
        current_board = board if board is not None else self.board
        for r in range(3):
            for c in range(3):
                if current_board[r][c] == ' ':
                    return False
        return True

    def get_empty_cells(self, board: Optional[List[List[str]]] = None) -> List[Tuple[int, int]]:
        """
        獲取遊戲板上所有空閒的格子座標。

        Args:
            board (Optional[List[List[str]]]): 要檢查的遊戲板。如果為 None，則使用當前實例的遊戲板。

        Returns:
            List[Tuple[int, int]]: 包含所有空閒格子 (row, col) 座標的列表。
        """
        current_board = board if board is not None else self.board
        empty_cells: List[Tuple[int, int]] = []
        for r in range(3):
            for c in range(3):
                if current_board[r][c] == ' ':
                    empty_cells.append((r, c))
        return empty_cells

    def _evaluate(self, board: List[List[str]]) -> int:
        """
        評估當前遊戲板狀態的分數。
        分數是從 'X' 玩家的角度來看的。

        Args:
            board (List[List[str]]): 當前的遊戲板狀態。

        Returns:
            int: 如果 'X' 贏，返回 1；如果 'O' 贏，返回 -1；如果平局，返回 0。
        """
        winner = self.check_winner(board)
        if winner == 'X':
            return 1
        elif winner == 'O':
            return -1
        return 0 # 平局或遊戲進行中

    def minimax(self, board: List[List[str]], depth: int, is_maximizing_player: bool) -> int:
        """
        Minimax 演算法實作，用於評估給定遊戲板狀態的最佳分數。

        Args:
            board (List[List[str]]): 當前的遊戲板狀態。
            depth (int): 遞歸深度，用於優化或避免無限循環 (井字遊戲通常不需要，因為狀態有限)。
            is_maximizing_player (bool): 如果為 True，表示當前是最大化玩家的回合；否則為最小化玩家。

        Returns:
            int: 當前玩家在該遊戲板狀態下能獲得的最佳分數。
                 分數是從 'X' 玩家的角度來看的。例如，1 表示 'X' 獲勝，-1 表示 'O' 獲勝，0 表示平局。
        """
        score = self._evaluate(board)

        # 終止條件：遊戲結束 (有贏家或平局)
        if score == 1: # 'X' 贏
            return score
        if score == -1: # 'O' 贏
            return score
        if self.is_board_full(board): # 平局
            return 0

        if is_maximizing_player:
            best_score = -float('inf')
            for r, c in self.get_empty_cells(board):
                board[r][c] = 'X' # 假設最大化玩家是 'X'
                best_score = max(best_score, self.minimax(board, depth + 1, False))
                board[r][c] = ' ' # 撤銷落子
            return best_score
        else: # 最小化玩家
            best_score = float('inf')
            for r, c in self.get_empty_cells(board):
                board[r][c] = 'O' # 假設最小化玩家是 'O'
                best_score = min(best_score, self.minimax(board, depth + 1, True))
                board[r][c] = ' ' # 撤銷落子
            return best_score

    def get_best_move(self) -> Optional[Tuple[int, int]]:
        """
        使用 Minimax 演算法計算當前玩家的最佳落子位置。
        此函數假設 `self.current_player` 是 AI 玩家。

        Returns:
            Optional[Tuple[int, int]]: 最佳落子位置 (row, col)。如果沒有可用的落子位置，則返回 None。
        """
        best_score = -float('inf') if self.current_player == 'X' else float('inf')
        best_move: Optional[Tuple[int, int]] = None

        empty_cells = self.get_empty_cells(self.board)
        if not empty_cells:
            return None

        for r, c in empty_cells:
            # 嘗試落子
            self.board[r][c] = self.current_player

            # 評估該落子後，輪到對手時的局面。
            # minimax 的 is_maximizing_player 參數是針對當前遞迴層次的玩家。
            # 如果 self.current_player 是 'X' (最大化玩家)，那麼下一步就是 'O' (最小化玩家)。
            # 如果 self.current_player 是 'O' (最小化玩家)，那麼下一步就是 'X' (最大化玩家)。
            is_opponent_maximizing = (self.current_player == 'O') # 如果當前玩家是O，則對手X是最大化玩家
            score = self.minimax(self.board, 0, is_opponent_maximizing)
            
            # 撤銷落子，恢復板狀態
            self.board[r][c] = ' '

            # 根據當前玩家 (AI) 更新最佳分數和最佳落子
            if self.current_player == 'X':  # AI 是 'X'，嘗試最大化分數
                if score > best_score:
                    best_score = score
                    best_move = (r, c)
            else:  # AI 是 'O'，嘗試最小化分數 (因為 minimax 評分是從 'X' 角度，所以 'O' 要找最低分)
                if score < best_score:
                    best_score = score
                    best_move = (r, c)
        return best_move
