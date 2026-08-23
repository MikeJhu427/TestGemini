import pytest
from src.tic_tac_toe import TicTacToe
from typing import List, Tuple

# 輔助函式：設定遊戲板狀態
def set_board_state(game: TicTacToe, board_state: List[str]) -> None:
    """
    設定 TicTacToe 遊戲板的狀態。

    Args:
        game (TicTacToe): TicTacToe 遊戲實例。
        board_state (List[str]): 包含 9 個字元的列表，代表 3x3 遊戲板的狀態。
                                 例如: ['X', 'O', 'X', 'O', 'X', 'O', ' ', ' ', ' ']
    """
    for r in range(3):
        for c in range(3):
            game.board[r][c] = board_state[r * 3 + c]

# 輔助函式：根據遊戲板狀態判斷當前玩家
def determine_current_player(board_state: List[str]) -> str:
    """
    根據遊戲板狀態判斷當前玩家。

    Args:
        board_state (List[str]): 包含 9 個字元的列表，代表 3x3 遊戲板的狀態。

    Returns:
        str: 當前玩家 ('X' 或 'O')。
    """
    x_count = board_state.count('X')
    o_count = board_state.count('O')
    return 'X' if x_count == o_count else 'O'


def test_initial_board_state() -> None:
    """
    測試遊戲初始化時的板狀態和當前玩家。
    """
    game = TicTacToe()
    expected_board = [[' ', ' ', ' '], [' ', ' ', ' '], [' ', ' ', ' ']]
    assert game.board == expected_board
    assert game.current_player == 'X'

def test_make_valid_move() -> None:
    """
    測試在有效且空閒的位置落子。
    """
    game = TicTacToe()
    assert game.make_move(0, 0) is True
    assert game.board[0][0] == 'X'
    assert game.current_player == 'O'

def test_make_move_on_occupied_cell() -> None:
    """
    測試在已被佔用的位置落子，應返回 False。
    """
    game = TicTacToe()
    game.make_move(0, 0) # X 佔用 (0,0)
    assert game.make_move(0, 0) is False # O 嘗試佔用 (0,0)
    assert game.board[0][0] == 'X' # 確保板狀態未改變
    assert game.current_player == 'O' # 確保玩家未切換

def test_make_move_invalid_coordinates() -> None:
    """
    測試在無效的座標落子，應拋出 ValueError。
    """
    game = TicTacToe()
    with pytest.raises(ValueError, match="行和列索引必須在 0 到 2 之間。"):
        game.make_move(3, 0)
    with pytest.raises(ValueError, match="行和列索引必須在 0 到 2 之間。"):
        game.make_move(0, -1)

def test_make_move_invalid_type() -> None:
    """
    測試使用非整數型別的座標落子，應拋出 TypeError。
    """
    game = TicTacToe()
    with pytest.raises(TypeError, match="行和列索引必須是整數。"):
        game.make_move(0.5, 0)
    with pytest.raises(TypeError, match="行和列索引必須是整數。"):
        game.make_move(0, "1")

def test_check_winner_row() -> None:
    """
    測試檢查行贏家。
    """
    game = TicTacToe()
    set_board_state(game, ['X', 'X', 'X', 'O', ' ', ' ', ' ', ' ', ' '])
    assert game.check_winner() == 'X'

def test_check_winner_column() -> None:
    """
    測試檢查列贏家。
    """
    game = TicTacToe()
    set_board_state(game, ['O', 'X', ' ', 'O', 'X', ' ', 'O', ' ', ' '])
    assert game.check_winner() == 'O'

def test_check_winner_diagonal() -> None:
    """
    測試檢查對角線贏家。
    """
    game = TicTacToe()
    set_board_state(game, ['X', 'O', ' ', ' ', 'X', ' ', ' ', 'O', 'X'])
    assert game.check_winner() == 'X'

def test_check_winner_anti_diagonal() -> None:
    """
    測試檢查反對角線贏家。
    """
    game = TicTacToe()
    set_board_state(game, [' ', 'O', 'X', ' ', 'X', ' ', 'X', ' ', 'O'])
    assert game.check_winner() == 'X'

def test_no_winner() -> None:
    """
    測試沒有贏家的情況。
    """
    game = TicTacToe()
    set_board_state(game, ['X', 'O', 'X', 'O', 'X', 'O', ' ', ' ', ' '])
    assert game.check_winner() is None

def test_is_board_full_true() -> None:
    """
    測試遊戲板已滿的情況。
    """
    game = TicTacToe()
    set_board_state(game, ['X', 'O', 'X', 'O', 'X', 'O', 'O', 'X', 'O'])
    assert game.is_board_full() is True

def test_is_board_full_false() -> None:
    """
    測試遊戲板未滿的情況。
    """
    game = TicTacToe()
    set_board_state(game, ['X', 'O', 'X', 'O', 'X', 'O', ' ', ' ', ' '])
    assert game.is_board_full() is False

def test_get_empty_cells() -> None:
    """
    測試獲取空閒格子。
    """
    game = TicTacToe()
    set_board_state(game, ['X', 'O', 'X', 'O', 'X', 'O', ' ', ' ', ' '])
    expected_empty = [(2, 0), (2, 1), (2, 2)]
    assert sorted(game.get_empty_cells()) == sorted(expected_empty)

def test_get_empty_cells_full_board() -> None:
    """
    測試滿板時獲取空閒格子。
    """
    game = TicTacToe()
    set_board_state(game, ['X', 'O', 'X', 'O', 'X', 'O', 'O', 'X', 'O'])
    assert game.get_empty_cells() == []

# --- Minimax 和 get_best_move 測試 ---

def test_get_best_move_immediate_win_x() -> None:
    """
    測試 AI (X) 能夠找到立即獲勝的落子。
    """
    game = TicTacToe()
    # 棋盤狀態：
    # X O X
    # O X O
    # . . .
    board_state = ['X', 'O', 'X', 'O', 'X', 'O', ' ', ' ', ' ']
    set_board_state(game, board_state)
    game.current_player = determine_current_player(board_state) # 應為 'X'
    assert game.current_player == 'X'
    best_move = game.get_best_move()
    # 'X' 可以下 (2,0) 形成對角線 X X X 獲勝
    assert best_move == (2, 0)

def test_get_best_move_immediate_win_o() -> None:
    """
    測試 AI (O) 能夠找到立即獲勝的落子。
    """
    game = TicTacToe()
    # 棋盤狀態：
    # X O X
    # O X .
    # O . .
    board_state = ['X', 'O', 'X', 'O', 'X', ' ', 'O', ' ', ' ']
    set_board_state(game, board_state)
    game.current_player = 'O' # 明確設定當前玩家為 'O'
    best_move = game.get_best_move()
    # 'O' 應該下 (1,2) 形成 O O O 獲勝
    assert best_move == (1, 2)

def test_get_best_move_block_opponent_win_x() -> None:
    """
    測試 AI (X) 能夠阻擋對手 (O) 立即獲勝。
    """
    game = TicTacToe()
    # 棋盤狀態：
    # X O .
    # X O .
    # . . .
    board_state = ['X', 'O', ' ', 'X', 'O', ' ', ' ', ' ', ' ']
    set_board_state(game, board_state)
    game.current_player = 'X' # 'X' 的回合
    best_move = game.get_best_move()
    # 'O' 可以在 (2,1) 獲勝，所以 'X' 必須阻擋
    assert best_move == (2, 1)

def test_get_best_move_block_opponent_win_o() -> None:
    """
    測試 AI (O) 能夠阻擋對手 (X) 立即獲勝。
    """
    game = TicTacToe()
    # 棋盤狀態：
    # O X .
    # O X .
    # . . .
    board_state = ['O', 'X', ' ', 'O', 'X', ' ', ' ', ' ', ' ']
    set_board_state(game, board_state)
    game.current_player = 'O' # 'O' 的回合
    best_move = game.get_best_move()
    # 'X' 可以在 (2,1) 獲勝，所以 'O' 必須阻擋
    assert best_move == (2, 1)

def test_get_best_move_draw_scenario() -> None:
    """
    測試 AI 在和局情境下選擇最佳落子。
    此測試修正了多重最佳解的斷言問題。
    """
    game = TicTacToe()
    # 棋盤狀態：
    # X O X
    # O X O
    # . . X
    # 輪到 'O' 落子。在 (2,0) 或 (2,1) 落子都會導致和局。
    board_state = ['X', 'O', 'X', 'O', 'X', 'O', ' ', ' ', 'X']
    set_board_state(game, board_state)
    game.current_player = determine_current_player(board_state) # 應為 'O'
    assert game.current_player == 'O'

    best_move = game.get_best_move()
    # 預期的和局落子位置。Minimax 演算法應返回其中之一。
    expected_draw_moves = [(2, 0), (2, 1)]
    assert best_move in expected_draw_moves

def test_get_best_move_early_game_center_preferred() -> None:
    """
    測試 AI 在遊戲初期選擇中心位置 (1,1)。
    當板為空時，中心 (1,1) 是最佳選擇。
    """
    game = TicTacToe()
    # 空棋盤，'X' 的回合
    game.current_player = 'X'
    best_move = game.get_best_move()
    assert best_move == (1, 1) # 中心是最佳的第一步

def test_get_best_move_early_game_multiple_optimal_moves() -> None:
    """
    測試 AI 在遊戲初期有多個同樣最佳的落子選擇時。
    例如，當中心已被佔用，AI 可能會選擇角落或邊緣位置，這些位置都能導向獲勝或和局。
    """
    game = TicTacToe()
    # 棋盤狀態：
    # X O .
    # . X .
    # . . O
    # 輪到 'X' 落子。有多個位置可以讓 'X' 立即獲勝或導向獲勝路徑。
    board_state = ['X', 'O', ' ', ' ', 'X', ' ', ' ', ' ', 'O']
    set_board_state(game, board_state)
    game.current_player = determine_current_player(board_state) # 應為 'X'
    assert game.current_player == 'X'

    best_move = game.get_best_move()
    # 在此狀態下，(0,2), (1,2), (2,0), (2,1) 都是能讓 'X' 獲勝的落子。
    expected_winning_moves = [(0, 2), (1, 2), (2, 0), (2, 1)]
    assert best_move in expected_winning_moves

def test_get_best_move_no_moves_left() -> None:
    """
    測試當遊戲板已滿時，get_best_move 應返回 None。
    """
    game = TicTacToe()
    set_board_state(game, ['X', 'O', 'X', 'O', 'X', 'O', 'O', 'X', 'O'])
    game.current_player = 'X' # 棋盤已滿，當前玩家不影響結果
    assert game.get_best_move() is None
