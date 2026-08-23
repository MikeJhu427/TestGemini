import pytest
from src.tic_tac_toe import TicTacToeGame

class TestTicTacToeGame:
    """
    測試 TicTacToeGame 類別的功能。
    """

    @pytest.fixture
    def game(self) -> TicTacToeGame:
        """
        提供一個新的 TicTacToeGame 實例供每個測試使用。

        Returns:
            TicTacToeGame: 新的井字遊戲實例。
        """
        return TicTacToeGame()

    def test_initial_board_state(self, game: TicTacToeGame) -> None:
        """
        測試遊戲初始化時棋盤的初始狀態。
        """
        expected_board = [['', '', ''], ['', '', ''], ['', '', '']]
        assert game.board == expected_board
        assert game.current_player == 'X'
        assert game.winner is None

    def test_make_valid_move(self, game: TicTacToeGame) -> None:
        """
        測試玩家進行有效落子。
        """
        assert game.make_move(0, 0) is True
        assert game.board[0][0] == 'X'
        assert game.current_player == 'O' # 落子成功後應切換玩家
        assert game.winner is None

    def test_make_invalid_move_out_of_bounds(self, game: TicTacToeGame) -> None:
        """
        測試玩家嘗試在棋盤範圍外落子時是否拋出 ValueError。
        """
        with pytest.raises(ValueError, match="Row and column must be between 0 and 2."):
            game.make_move(3, 0)
        with pytest.raises(ValueError, match="Row and column must be between 0 and 2."):
            game.make_move(0, 3)
        with pytest.raises(ValueError, match="Row and column must be between 0 and 2."):
            game.make_move(-1, 0)

    def test_make_invalid_move_on_occupied_cell(self, game: TicTacToeGame) -> None:
        """
        測試玩家嘗試在已被佔用的格子落子時是否返回 False。
        """
        game.make_move(0, 0) # X 進行落子
        assert game.board[0][0] == 'X'
        assert game.current_player == 'O'
        assert game.make_move(0, 0) is False # O 嘗試在已被佔用的格子落子
        assert game.board[0][0] == 'X' # 棋盤狀態不應改變
        assert game.current_player == 'O' # 玩家不應切換

    def test_check_winner_row(self, game: TicTacToeGame) -> None:
        """
        測試橫向連線勝利的情況。
        """
        game.make_move(0, 0) # X
        game.make_move(1, 0) # O
        game.make_move(0, 1) # X
        game.make_move(1, 1) # O
        game.make_move(0, 2) # X 獲勝
        assert game.winner == 'X'
        assert game.is_board_full() is False
        assert game.is_draw() is False

    def test_check_winner_column(self, game: TicTacToeGame) -> None:
        """
        測試縱向連線勝利的情況。
        """
        game.make_move(0, 0) # X
        game.make_move(0, 1) # O
        game.make_move(1, 0) # X
        game.make_move(1, 1) # O
        game.make_move(2, 0) # X 獲勝
        assert game.winner == 'X'

    def test_check_winner_diagonal_top_left_to_bottom_right(self, game: TicTacToeGame) -> None:
        """
        測試主對角線連線勝利的情況。
        """
        game.make_move(0, 0) # X
        game.make_move(0, 1) # O
        game.make_move(1, 1) # X
        game.make_move(0, 2) # O
        game.make_move(2, 2) # X 獲勝
        assert game.winner == 'X'

    def test_check_winner_diagonal_top_right_to_bottom_left(self, game: TicTacToeGame) -> None:
        """
        測試副對角線連線勝利的情況。
        """
        game.make_move(0, 2) # X
        game.make_move(0, 0) # O
        game.make_move(1, 1) # X
        game.make_move(0, 1) # O
        game.make_move(2, 0) # X 獲勝
        assert game.winner == 'X'

    def test_is_board_full_and_draw(self, game: TicTacToeGame) -> None:
        """
        測試棋盤滿且無人獲勝的和局情況。
        模擬一個和局的棋盤狀態：
        X O X
        O O X
        X X O
        """
        game.make_move(0, 0) # X
        game.make_move(0, 1) # O
        game.make_move(0, 2) # X
        game.make_move(1, 1) # O
        game.make_move(2, 1) # X
        game.make_move(1, 0) # O
        game.make_move(2, 0) # X
        game.make_move(2, 2) # O
        game.make_move(1, 2) # X (最後一步，棋盤滿，無人獲勝)

        assert game.is_board_full() is True
        assert game.winner == 'Draw' # 遊戲邏輯應將 winner 設為 'Draw'
        assert game.is_draw() is True # 顯式檢查 is_draw 方法

    def test_reset_game(self, game: TicTacToeGame) -> None:
        """
        測試遊戲重置功能。
        """
        game.make_move(0, 0)
        game.make_move(0, 1)
        game.reset_game()
        expected_board = [['', '', ''], ['', '', ''], ['', '', '']]
        assert game.board == expected_board
        assert game.current_player == 'X'
        assert game.winner is None
