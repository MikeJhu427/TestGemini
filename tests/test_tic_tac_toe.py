import pytest
from src.tic_tac_toe import TicTacToe

@pytest.fixture
def game() -> TicTacToe:
    """
    為每個測試提供一個新的 TicTacToe 實例。

    Returns:
        TicTacToe: 一個新的 TicTacToe 遊戲實例。
    """
    return TicTacToe()

def test_get_best_move_win_game(game: TicTacToe) -> None:
    """
    測試電腦玩家 (O) 是否能在有機會時主動完成三連線獲勝。

    Args:
        game (TicTacToe): 遊戲實例。
    """
    # 設置一個讓 'O' 可以立即獲勝的局面
    game.board = [
        ['X', 'O', ' '],
        ['X', 'O', ' '],
        [' ', ' ', ' ']
    ]
    # 'O' 應該下在 (2, 1) 來獲勝
    expected_move = (2, 1)
    actual_move = game.get_best_move('O')
    assert actual_move == expected_move

    game.board = [
        ['O', 'O', ' '],
        ['X', 'X', ' '],
        [' ', ' ', ' ']
    ]
    # 'O' 應該下在 (0, 2) 來獲勝
    expected_move = (0, 2)
    actual_move = game.get_best_move('O')
    assert actual_move == expected_move

def test_get_best_move_block_opponent(game: TicTacToe) -> None:
    """
    測試電腦玩家 (O) 是否能成功阻擋玩家 (X) 即將連成的三連線。

    Args:
        game (TicTacToe): 遊戲實例。
    """
    # 設置一個讓 'X' 可以立即獲勝的局面，'O' 必須阻擋
    game.board = [
        ['X', 'X', ' '],
        ['O', ' ', ' '],
        [' ', ' ', ' ']
    ]
    # 'O' 應該下在 (0, 2) 來阻擋 'X'
    expected_move = (0, 2)
    actual_move = game.get_best_move('O')
    assert actual_move == expected_move

    game.board = [
        ['X', 'O', ' '],
        [' ', 'X', ' '],
        [' ', ' ', ' ']
    ]
    # 'O' 應該下在 (2, 2) 來阻擋 'X' (對角線)
    expected_move = (2, 2)
    actual_move = game.get_best_move('O')
    assert actual_move == expected_move

def test_get_best_move_optimal_start(game: TicTacToe) -> None:
    """
    測試電腦玩家 (O) 在開局時是否選擇最佳位置 (例如中心或角落)。

    Args:
        game (TicTacToe): 遊戲實例。
    """
    # 假設 'X' 先手下在 (0,0)
    game.board = [
        ['X', ' ', ' '],
        [' ', ' ', ' '],
        [' ', ' ', ' ']
    ]
    # 'O' 的最佳第一步通常是中心 (1,1)
    expected_move = (1, 1)
    actual_move = game.get_best_move('O')
    assert actual_move == expected_move

    game.reset_game()
    # 假設 'X' 先手下在 (1,1) 中心
    game.board = [
        [' ', ' ', ' '],
        [' ', 'X', ' '],
        [' ', ' ', ' ']
    ]
    # 'O' 的最佳第一步通常是角落 (0,0) 或其他角落
    # Minimax 會找到一個能導致平局或獲勝的策略
    actual_move = game.get_best_move('O')
    assert actual_move in [(0, 0), (0, 2), (2, 0), (2, 2)]

def test_get_best_move_draw_scenario(game: TicTacToe) -> None:
    """
    測試電腦玩家 (O) 在無法獲勝或阻擋時，是否能做出導致平局的最佳移動。

    Args:
        game (TicTacToe): 遊戲實例。
    """
    # 設置一個局面，如果 'O' 走錯會輸，走對會平局
    game.board = [
        ['X', 'O', 'X'],
        ['O', 'X', ' '],
        ['O', ' ', ' ']
    ]
    # 在這個局面下，'X' 的下一手在 (1,2) 或 (2,1) 都能贏
    # 'O' 必須下在 (1,2) 或 (2,1) 來阻擋，但這裡沒有直接阻擋
    # 實際上，'O' 應該下在 (2,2) 來確保平局
    expected_move = (2, 2)
    actual_move = game.get_best_move('O')
    assert actual_move == expected_move

    game.board = [
        ['X', 'O', 'X'],
        ['O', 'X', 'O'],
        [' ', ' ', 'X']
    ]
    # 'O' 應該下在 (2,1) 來確保平局
    expected_move = (2, 1)
    actual_move = game.get_best_move('O')
    assert actual_move == expected_move

def test_get_best_move_board_full_raises_error(game: TicTacToe) -> None:
    """
    測試當遊戲板已滿時，呼叫 get_best_move 是否會拋出 ValueError。

    Args:
        game (TicTacToe): 遊戲實例。
    """
    game.board = [
        ['X', 'O', 'X'],
        ['O', 'X', 'O'],
        ['O', 'X', 'O']
    ]
    with pytest.raises(ValueError, match="遊戲板已滿，無法計算最佳移動。"):
        game.get_best_move('O')
