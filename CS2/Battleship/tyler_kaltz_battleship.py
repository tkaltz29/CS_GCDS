#*******************************************************************
#  Program:     Dot Wars (2 Player)
#  Description: A simplified game of Battleship for two players.
#               Each player gets a 5 x 5 board with 4 dots, placed
#               by the player or at random. Players take turns
#               firing at each other's board. The screen clears
#               between turns so nobody can see the other board.
#*******************************************************************

#*******************************************************************
#  Bonuses: 
#
# 
#    #5 Sound effects  - explosion sound plays on a hit
#                        (needs explosion_x.wav in the same folder)
#      
# 
#    - Players can place their own dots, or have them placed
#      randomly
#  
# Extra features:
#    - 2 player mode: players take turns firing at each other
#    - Screen clears between turns so nobody can cheat
#    - Input checking: rejects letters, off-board cells, and
#      cells already shot
#*******************************************************************

import random
import os
import winsound     # Windows module for playing .wav sound files

#------------------------- Declarations ----------------------------
SIZE = 5            # board is SIZE x SIZE
NUM_DOTS = 4        # number of hidden dots per player
MAX_TURNS = 10      # shots each player gets

EMPTY = "."         # unknown / untouched cell
DOT = "D"           # hidden dot (not yet hit)
HIT = "X"           # a dot was hit here
MISS = "O"          # shot here and missed

# full path to the sound file, so it's found no matter where the game is run from
PROGRAM_FOLDER = os.path.dirname(os.path.abspath(__file__))    # folder this .py file is in
SOUND_FILE = os.path.join(PROGRAM_FOLDER, "explosion_x.wav")


#*******************************************************************
#  Description: Fills every cell of the board with EMPTY.
#  Parameters:  board - an empty list that becomes the 2D board
#  Returns:     nothing (board is changed in place)
#*******************************************************************
def initBoard(board):
    for r in range(SIZE):
        row = []                    # start a new empty row
        for c in range(SIZE):
            row.append(EMPTY)       # fill the row with empty cells
        board.append(row)           # add the finished row to the board


#*******************************************************************
#  Description: Places dots at random cells, re-rolling if a cell
#               already has a dot.
#  Parameters:  board   - the game board
#               numDots - how many dots to place
#  Returns:     nothing (board is changed in place)
#*******************************************************************
def placeDots(board, numDots):
    placed = 0                              # dots placed so far
    while placed < numDots:
        r = random.randint(0, SIZE - 1)     # random row
        c = random.randint(0, SIZE - 1)     # random column
        if board[r][c] != DOT:              # only place if the cell is free
            board[r][c] = DOT
            placed = placed + 1


#*******************************************************************
#  Description: Checks whether a row/column is on the board.
#  Parameters:  row, col - the coordinates to check
#               size     - the width/height of the board
#  Returns:     True if the cell is on the board, otherwise False
#*******************************************************************
def isValidCell(row, col, size):
    if row >= 0 and row < size and col >= 0 and col < size:
        return True
    return False


#*******************************************************************
#  Description: Clears the terminal so the next player can't see
#               the last player's board.
#  Parameters:  none
#  Returns:     nothing
#*******************************************************************
def clearScreen():
    print("\n" * 50)                # pushes old text off the screen (for IDLE)
    os.system("cls")                # Windows command that clears the terminal


#*******************************************************************
#  Description: Clears the screen and waits until the next player
#               is sitting at the computer.
#  Parameters:  player - the player number whose turn is next (1 or 2)
#  Returns:     nothing
#*******************************************************************
def passTurn(player):
    clearScreen()
    input("Pass to Player " + str(player) + ". Press Enter when ready")
    clearScreen()


#*******************************************************************
#  Description: Prints the board with row and column numbers.
#               X = hit, O = miss, . = unknown.
#               Dots are hidden unless revealDots is True.
#  Parameters:  board      - the game board
#               revealDots - True to show where the dots are
#  Returns:     nothing
#*******************************************************************
def printBoard(board, revealDots):
    print()
    header = "  "                           # space for the row numbers
    for c in range(SIZE):
        header = header + str(c) + " "      # column numbers across the top
    print(header)

    for r in range(SIZE):
        line = str(r) + " "                 # row number on the left
        for c in range(SIZE):
            if board[r][c] == DOT and revealDots == False:
                line = line + EMPTY + " "   # hide the dot
            else:
                line = line + board[r][c] + " "
        print(line)
    print()


#*******************************************************************
#  Description: Shows how many turns the current player has left and
#               how many enemy dots are still hidden.
#  Parameters:  turnsLeft - shots the player has remaining
#               dotsLeft  - enemy dots that have not been hit yet
#  Returns:     nothing
#*******************************************************************
def printStatus(turnsLeft, dotsLeft):
    print("Turns left:", turnsLeft, "  Enemy dots left:", dotsLeft)


#*******************************************************************
#  Description: Asks for a row and column and keeps asking until
#               the player types two numbers that are on the board.
#  Parameters:  none
#  Returns:     row, col - coordinates that are on the board
#*******************************************************************
def getCell():
    while True:                             # repeat until we get a cell on the board
        rowText = input("Enter row (0-" + str(SIZE - 1) + "): ")
        colText = input("Enter column (0-" + str(SIZE - 1) + "): ")

        if not rowText.isdigit() or not colText.isdigit():     # stops letters from crashing int()
            print("Please enter whole numbers only. Try again.")
        else:
            row = int(rowText)
            col = int(colText)
            if isValidCell(row, col, SIZE):
                return row, col
            print("That cell is off the board. Try again.")


#*******************************************************************
#  Description: Lets a player choose where each of their dots goes.
#               The board is shown after each dot so they can see
#               what they've placed so far.
#  Parameters:  board   - the player's own board
#               numDots - how many dots to place
#  Returns:     nothing (board is changed in place)
#*******************************************************************
def setDots(board, numDots):
    placed = 0                              # dots placed so far
    while placed < numDots:
        printBoard(board, True)             # show your dots while placing
        print("Place dot", placed + 1, "of", numDots)
        row, col = getCell()
        if board[row][col] == DOT:          # can't stack two dots
            print("You already put a dot there. Try again.")
        else:
            board[row][col] = DOT
            placed = placed + 1
    printBoard(board, True)                 # show the finished board


#*******************************************************************
#  Description: Asks the player for a cell to shoot and keeps asking
#               until they pick one they haven't already shot. The
#               board is only passed in so we can check for repeat
#               shots; it is not changed here.
#  Parameters:  board - the board being fired at
#  Returns:     row, col - the coordinates of the shot
#*******************************************************************
def getShot(board):
    while True:                             # repeat until we get a new cell
        row, col = getCell()
        if board[row][col] == HIT or board[row][col] == MISS:   # already shot here
            print("You already shot there. Try again.")
        else:
            return row, col                 # valid shot, send it back to main


#*******************************************************************
#  Description: Marks the shot on the board as a hit or a miss.
#  Parameters:  board    - the board being fired at
#               row, col - the coordinates of the shot
#  Returns:     "hit" or "miss"
#*******************************************************************
def fireShot(board, row, col):
    if board[row][col] == DOT:      # there was a dot here
        board[row][col] = HIT
        return "hit"
    else:
        board[row][col] = MISS
        return "miss"


#*******************************************************************
#  Description: Plays the explosion sound. The game waits until
#               the sound finishes before moving on.
#  Parameters:  none
#  Returns:     nothing
#*******************************************************************
def playExplosion():
    winsound.PlaySound(SOUND_FILE, winsound.SND_FILENAME)


#*******************************************************************
#  Description: Tells the player whether their shot hit or missed,
#               and plays the explosion sound on a hit.
#  Parameters:  result - "hit" or "miss" (from fireShot)
#  Returns:     nothing
#*******************************************************************
def reportResult(result):
    if result == "hit":
        playExplosion()
        print("*** HIT! You found a dot! ***")
    else:
        print("Miss. Nothing there.")


#*******************************************************************
#  Description: Counts the dots that have not been hit yet.
#  Parameters:  board - the game board
#  Returns:     the number of DOT cells left on the board
#*******************************************************************
def countDotsLeft(board):
    count = 0
    for r in range(SIZE):
        for c in range(SIZE):
            if board[r][c] == DOT:  # dot still hidden
                count = count + 1
    return count


#*******************************************************************
#  Description: Checks whether the game should end.
#  Parameters:  turnsLeft - list of turns left for each player
#               dotsLeft  - list of dots left on each player's board
#  Returns:     True when a player has lost all their dots, or both
#               players are out of turns
#*******************************************************************
def isGameOver(turnsLeft, dotsLeft):
    if dotsLeft[0] == 0 or dotsLeft[1] == 0:
        return True
    if turnsLeft[0] == 0 and turnsLeft[1] == 0:
        return True
    return False


#*******************************************************************
#  Description: Each player sets up their board (by hand or at
#               random) in private, then players take turns. Each
#               turn: clear the screen, show the player's own board
#               and the enemy board, take a shot, report it. At the
#               end both boards are revealed and a winner is named.
#  Parameters:  none
#  Returns:     nothing
#*******************************************************************
def main():
    boards = [[], []]                   # boards[0] = Player 1, boards[1] = Player 2
    turnsLeft = [MAX_TURNS, MAX_TURNS]  # turns left for each player
    dotsLeft = [NUM_DOTS, NUM_DOTS]     # dots left on each player's board
    current = 0                         # 0 = Player 1's turn, 1 = Player 2's turn

    clearScreen()
    print("=== DOT WARS ===")
    if not os.path.exists(SOUND_FILE):          # warn if the sound file can't be found
        print("Warning: sound file not found at", SOUND_FILE)
    input("Press Enter to start")

    for p in range(2):                  # each player sets up their board in private
        initBoard(boards[p])
        passTurn(p + 1)
        print("=== PLAYER", p + 1, "SETUP ===")
        choice = input("Place your own dots? (y/n): ")
        while choice != "y" and choice != "n":     # a stray Enter won't skip setup
            choice = input("Please type y or n: ")
        if choice == "y":
            setDots(boards[p], NUM_DOTS)
        else:
            placeDots(boards[p], NUM_DOTS)      # random placement
            print("Your dots were placed randomly:")
            printBoard(boards[p], True)
        input("Press Enter to hide your board")

    while not isGameOver(turnsLeft, dotsLeft):
        if current == 0:                        # figure out who the other player is
            enemy = 1
        else:
            enemy = 0

        passTurn(current + 1)
        print("=== PLAYER", current + 1, "===")
        print("Your board:")
        printBoard(boards[current], True)       # you can see your own dots
        print("Enemy board:")
        printBoard(boards[enemy], False)        # enemy dots stay hidden
        printStatus(turnsLeft[current], dotsLeft[enemy])

        row, col = getShot(boards[enemy])
        result = fireShot(boards[enemy], row, col)
        reportResult(result)

        turnsLeft[current] = turnsLeft[current] - 1     # every shot uses a turn
        dotsLeft[enemy] = countDotsLeft(boards[enemy])
        input("Press Enter to end your turn")

        current = enemy                         # switch players

    clearScreen()
    print("=== GAME OVER ===")
    print("Player 1's board:")
    printBoard(boards[0], True)
    print("Player 2's board:")
    printBoard(boards[1], True)

    if dotsLeft[1] < dotsLeft[0]:               # fewer dots left = got hit more
        print("Player 1 wins!")
    elif dotsLeft[0] < dotsLeft[1]:
        print("Player 2 wins!")
    else:
        print("It's a tie!")


main()