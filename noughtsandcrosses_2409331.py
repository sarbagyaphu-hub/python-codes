#Sarbagya_Phuyal_2409331
import random
import os.path
import json
random.seed()

def draw_board(board):
    """This function draws the board fo the game"""
    for i in range(3):
        print("--------------")
        for j in range(3):
            print(f"| {board[i][j]}",end = " ")
        print("|")
    print("--------------")


def welcome(board):
    """This function welcome the player and display the board"""
    # prints the welcome message
    print("Hey\nWelcome To The Sarbagya's 0-X Game\n >>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>>")
    # Draw Board Function call
    draw_board(board)


def initialise_board(board):
    """makes board empty"""
    for i in range(3):
        for j in range(3):
            board[i][j] = ' '
    return board


def get_player_move(board):
    """This function ask the user for the cell they want to place "X" 
    and it keeps on asking the cell untill user enters a valid cell"""
    # develop code to ask the user for the cell to put the X in,
    while True:
        while True:
            n = ["1","2","3"]
            # asking input from user
            row_temp = input("Enter the row: ")
            if row_temp not in n:
                continue
            else:
                row = int(row_temp) - 1
                break
        while True:
            n = ["1","2","3"]
            #asking input from user
            col_temp = input("Enter the col: ")
            if col_temp not in n:
                continue
            else:
                col = int(col_temp) - 1
                break
        # Check if the cell is occupied
        if board[row][col] !=' ':
            print("Cell is occupied. Please try again.")
        else:
            break
    # and return row and col
    return row, col

def choose_computer_move(board):
    """This function generate random rows and colums for computer to place computer choice
    and loop will run until the selected cell is empty"""
    # develop code to let the computer chose a cell to put a nought in 
    # Choose a random row and col
    row = random.randint(0, 2)
    col = random.randint(0, 2)

    # Check if the cell is occupied
    while board[row][col] != ' ':
        row = random.randint(0, 2)
        col = random.randint(0, 2)
    # and return row and col
    return row, col


def check_for_win(board, mark):
     """This function checks all the possible win condition in the game"""
    # develop code to check if either the player or the computer has won
    # to check the win for rows in the board
     for i in range(3):
         if board[i][0] == board[i][1] == board[i][2] == mark:
             return True
         if board[0][i] == board[1][i] == board[2][i] == mark:
             return True
    # to check the win for diagonals in the board
     if board[0][0] == board[1][1] == board[2][2] == mark:
         return True
     if board[0][2] == board[1][1] == board[2][0] == mark:
       return True
    # return True if it is , False otherwise
     return False


def check_for_draw(board):
    """This function cheks if the all the cells are occupied in the board
    If it is then it return true otherwise false"""
    # develop cope to check if all cells are occupied
    # return True if it is, False otherwise
    for i in range(3):
        for j in range(3):
            if board[i][j] == ' ':
                return False
    # return True if it is, False otherwise
    return True


def play_game(board):
    """This function is the main function of this programm
    it connects all the functions and runs the game"""
    # calling initialise_ board function to Initialize the board
    initialise_board(board)

    # calling welcome function to Welcome the user
    welcome(board)

    # Start the game loop
    while True:
     # Get the player's move
        row, col = get_player_move(board)

     # Update the players move in the board
        board[row][col] = 'X'

     # Draw the board
        draw_board(board)

     # Check if the player has won the game 
        if check_for_win(board, 'X'):
            print("Player has won!")
            return 1
     # Check if the game is a draw
        if check_for_draw(board):
          print("Game is a draw.")
          return 0

     # Get the computer's move
        row, col = choose_computer_move(board)

     # Update the computer move in the board
        board[row][col] = 'O'

             # Draw the board
        draw_board(board)

     # Check if the computer has won the game
        if check_for_win(board, 'O'):
            print("Computer has won!")
            return -1

     # Check if the game is a draw
        if check_for_draw(board):
            print("Game is a draw.")
            return 0
                    
                
def menu():
    """This function display a menu for user to choose an option"""
    # get user input of either '1', '2', '3' or 'q'
    print("1 - Play the game")
    print("2 - Save score in leaderboard")
    print("3 - Load and display the scores from leaderboard")
    print("q - End the program")
    #prompt the user for choice
    choice= input("Enter your choice: ")
    return choice


def load_scores():
    """This function loads the score from a file stored in json foemat to a dictionary
    and checks if the file is valid or not and if it is empty or not
    If the file is not empty and is valid ,the data will be loaded to a dictionary and return"""
    # develop code to load the leaderboard scores
    try:
        # open the file in read mode
        with open("leaderboard.txt", "r") as file:
            leaderboard = json.load(file)
    except:
        # if the file doesn't exist, create a new dictionary
        leaderboard = {}
    # return the dictionary in leaders
    return leaderboard


def save_score(score):
    """This function takes a score as an argument and
    ask the user for their name and adds it with the score in the file in json format"""
    # develop code to ask the player for their name
    gamers_name=input("Please enter your name:")
    # and then save the current score to the file 'leaderboard.txt'
    try:
        with open("leaderboard.txt", "r") as file:
            data = json.load(file)
    except:
        data = {}
    data[gamers_name] = score
    with open("leaderboard.txt", "w") as file:
        json.dump(data, file)
    return


def display_leaderboard(leaders):
    """This function display the leaderboard if there is one"""
    # develop code to display the leaderboard scores
    # passed in the Python dictionary parameter leader
    print("Name: Score")
    for name, score in leaders.items():
        print(f"{name}: {score}")

