from src.tic_tac_toe import TicTacToe

def main():
    game = TicTacToe()
    current_player = "X"

    print("====================================")
    print("       🎮 圈圈叉叉對戰開始 🎮")
    print("====================================")
    print("輸入規則：請輸入 列 行 座標（0 到 2），例如：0 0 代表左上角\n")

    while True:
        print(game.render_board())
        try:
            user_input = input(f"👉 輪到玩家 [{current_player}]，請輸入座標 (row col): ")
            row_str, col_str = user_input.strip().split()
            row, col = int(row_str), int(col_str)

            game.make_move(row, col, current_player)
        except Exception as e:
            print(f"⚠️ 無效操作：{e}，請重新輸入！\n")
            continue

        is_over, winner = game.is_game_over()
        if is_over:
            print("\n====================================")
            print(game.render_board())
            if winner:
                print(f"🎉 恭喜玩家 [{winner}] 獲得勝利！")
            else:
                print("🤝 棋盤已滿，雙方平手（和局）！")
            print("====================================")
            break

        current_player = "O" if current_player == "X" else "X"

if __name__ == "__main__":
    main()
