import pytest
from src.tic_tac_toe import TicTacToe

@pytest.fixture
def game_instance() -> TicTacToe:
    """
    提供一個新的 TicTacToe 遊戲實例給每個測試。
    """
    return TicTacToe()

def test_board_initial_state(game_instance: TicTacToe) -> None:
    """
    測試棋盤的初始狀態是否為空白。
    """
    expected_board = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    assert game_instance._board == expected_board
    assert not game_instance.is_board_full()
    assert game_instance.check_winner() is None
    assert game_instance.is_game_over() == (False, None)

def test_reset_board(game_instance: TicTacToe) -> None:
    """
    測試重設棋盤功能。
    """
    game_instance.make_move(0, 0, 'X')
    game_instance.make_move(1, 1, 'O')
    assert game_instance._board[0][0] == 'X'
    game_instance.reset()
    expected_board = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    assert game_instance._board == expected_board
    assert not game_instance.is_board_full()
    assert game_instance.check_winner() is None
    assert game_instance.is_game_over() == (False, None)

def test_make_move_valid(game_instance: TicTacToe) -> None:
    """
    測試正常落子流程。
    """
    assert game_instance.make_move(0, 0, 'X')
    assert game_instance._board[0][0] == 'X'
    assert game_instance.make_move(1, 1, 'O')
    assert game_instance._board[1][1] == 'O'

def test_make_move_occupied_cell_raises_value_error(game_instance: TicTacToe) -> None:
    """
    測試落子到已被佔用的位置時是否拋出 ValueError。
    """
    game_instance.make_move(0, 0, 'X')
    with pytest.raises(ValueError, match="已被佔用"):
        game_instance.make_move(0, 0, 'O')

def test_make_move_out_of_bounds_raises_index_error(game_instance: TicTacToe) -> None:
    """
    測試落子座標超出範圍時是否拋出 IndexError。
    """
    with pytest.raises(IndexError, match="超出棋盤範圍"):
        game_instance.make_move(-1, 0, 'X')
    with pytest.raises(IndexError, match="超出棋盤範圍"):
        game_instance.make_move(3, 0, 'X')
    with pytest.raises(IndexError, match="超出棋盤範圍"):
        game_instance.make_move(0, -1, 'X')
    with pytest.raises(IndexError, match="超出棋盤範圍"):
        game_instance.make_move(0, 3, 'X')

def test_make_move_invalid_player_raises_value_error(game_instance: TicTacToe) -> None:
    """
    測試使用無效玩家標記落子時是否拋出 ValueError。
    """
    with pytest.raises(ValueError, match="無效的玩家標記"):
        game_instance.make_move(0, 0, 'A')
    with pytest.raises(ValueError, match="無效的玩家標記"):
        game_instance.make_move(0, 0, '')
    with pytest.raises(ValueError, match="無效的玩家標記"):
        game_instance.make_move(0, 0, 'x') # Case sensitive

def test_check_winner_row(game_instance: TicTacToe) -> None:
    """
    測試橫排連線獲勝。
    """
    game_instance.make_move(0, 0, 'X')
    game_instance.make_move(0, 1, 'X')
    game_instance.make_move(0, 2, 'X')
    assert game_instance.check_winner() == 'X'
    assert game_instance.is_game_over() == (True, 'X')

    game_instance.reset()
    game_instance.make_move(1, 0, 'O')
    game_instance.make_move(1, 1, 'O')
    game_instance.make_move(1, 2, 'O')
    assert game_instance.check_winner() == 'O'
    assert game_instance.is_game_over() == (True, 'O')

def test_check_winner_column(game_instance: TicTacToe) -> None:
    """
    測試直排連線獲勝。
    """
    game_instance.make_move(0, 0, 'X')
    game_instance.make_move(1, 0, 'X')
    game_instance.make_move(2, 0, 'X')
    assert game_instance.check_winner() == 'X'
    assert game_instance.is_game_over() == (True, 'X')

    game_instance.reset()
    game_instance.make_move(0, 1, 'O')
    game_instance.make_move(1, 1, 'O')
    game_instance.make_move(2, 1, 'O')
    assert game_instance.check_winner() == 'O'
    assert game_instance.is_game_over() == (True, 'O')

def test_check_winner_main_diagonal(game_instance: TicTacToe) -> None:
    """
    測試主對角線連線獲勝 (左上到右下)。
    """
    game_instance.make_move(0, 0, 'X')
    game_instance.make_move(1, 1, 'X')
    game_instance.make_move(2, 2, 'X')
    assert game_instance.check_winner() == 'X'
    assert game_instance.is_game_over() == (True, 'X')

def test_check_winner_anti_diagonal(game_instance: TicTacToe) -> None:
    """
    測試副對角線連線獲勝 (右上到左下)。
    """
    game_instance.make_move(0, 2, 'O')
    game_instance.make_move(1, 1, 'O')
    game_instance.make_move(2, 0, 'O')
    assert game_instance.check_winner() == 'O'
    assert game_instance.is_game_over() == (True, 'O')

def test_no_winner_yet(game_instance: TicTacToe) -> None:
    """
    測試在遊戲進行中但尚未有贏家時的狀態。
    """
    game_instance.make_move(0, 0, 'X')
    game_instance.make_move(0, 1, 'O')
    game_instance.make_move(1, 0, 'X')
    assert game_instance.check_winner() is None
    assert game_instance.is_game_over() == (False, None)

def test_is_board_full_and_draw(game_instance: TicTacToe) -> None:
    """
    測試棋盤下滿且和局的情況。
    """
    # 模擬一個和局的棋盤
    game_instance.make_move(0, 0, 'X') # X O X
    game_instance.make_move(0, 1, 'O') # O X O
    game_instance.make_move(0, 2, 'X') # X O X
    game_instance.make_move(1, 0, 'O')
    game_instance.make_move(1, 1, 'X')
    game_instance.make_move(1, 2, 'O')
    game_instance.make_move(2, 1, 'X') # X at 2,1
    game_instance.make_move(2, 0, 'O') # O at 2,0
    game_instance.make_move(2, 2, 'X') # X at 2,2

    assert game_instance.is_board_full()
    assert game_instance.check_winner() is None
    assert game_instance.is_game_over() == (True, None) # Game over, no winner (draw)

def test_render_board(game_instance: TicTacToe) -> None:
    """
    測試棋盤渲染功能。
    """
    expected_empty_board = (
        "   |   |   \n"
        "---+---+---\n"
        "   |   |   \n"
        "---+---+---\n"
        "   |   |   "
    )
    assert game_instance.render_board() == expected_empty_board

    game_instance.make_move(0, 0, 'X')
    game_instance.make_move(1, 1, 'O')
    game_instance.make_move(2, 2, 'X')
    expected_partial_board = (
        " X |   |   \n"
        "---+---+---\n"
        "   | O |   \n"
        "---+---+---\n"
        "   |   | X "
    )
    assert game_instance.render_board() == expected_partial_board
