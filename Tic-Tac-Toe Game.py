# Tic-Tac-Toe Game


print("Welcome to Tic-Tac-Toe!")

while True:

    # Create the board
    board = ["1", "2", "3",
             "4", "5", "6",
             "7", "8", "9"]

    current_player = "X"
    moves = 0

    print("\nNew Game!")

    # Display the initial board
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])

    # Main game loop
    while True:

        # Identify the current player
        if current_player == "X":
            player_name = "Player 1 (X)"
        else:
            player_name = "Player 2 (O)"

        # Get player input
        choice = input(
            "\n" + player_name + ", choose a position (1-9): "
        )

        # Check if input is valid
        if choice not in ["1", "2", "3", "4", "5",
                          "6", "7", "8", "9"]:
            print("Invalid input! Choose a number from 1 to 9.")
            continue

        # Convert position to list index
        position = int(choice) - 1

        # Check if position is already occupied
        if board[position] == "X" or board[position] == "O":
            print("This position is already occupied!")
            continue

        # Update the board
        board[position] = current_player
        moves += 1

        # Display updated board
        print()
        print(board[0], "|", board[1], "|", board[2])
        print("--+---+--")
        print(board[3], "|", board[4], "|", board[5])
        print("--+---+--")
        print(board[6], "|", board[7], "|", board[8])

        # Check all 8 winning combinations
        if (
            # Horizontal
            (board[0] == current_player and
             board[1] == current_player and
             board[2] == current_player)

            or

            (board[3] == current_player and
             board[4] == current_player and
             board[5] == current_player)

            or

            (board[6] == current_player and
             board[7] == current_player and
             board[8] == current_player)

            or

            # Vertical
            (board[0] == current_player and
             board[3] == current_player and
             board[6] == current_player)

            or

            (board[1] == current_player and
             board[4] == current_player and
             board[7] == current_player)

            or

            (board[2] == current_player and
             board[5] == current_player and
             board[8] == current_player)

            or

            # Diagonal
            (board[0] == current_player and
             board[4] == current_player and
             board[8] == current_player)

            or

            (board[2] == current_player and
             board[4] == current_player and
             board[6] == current_player)
        ):
            print("\nCongratulations!", player_name, "wins!")
            break

        # Check for a draw
        if moves == 9:
            print("\nIt's a draw!")
            break

        # Switch players
        if current_player == "X":
            current_player = "O"
        else:
            current_player = "X"

    # Bonus: Play again
    again = input("\nWould you like to play again? (yes/no): ")

    if again != "yes":
        print("Thanks for playing!")
        break