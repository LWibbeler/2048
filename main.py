#Landon Wibbeler
#CSCI 128 - Section L
#Create Project - 2048

import random
import pygame
import pygame.freetype

colors = {
    "background": "#f9f8f0",
    "grid": "#b7ada2",
    "textD": "#776e66",
    "textL": "#f9f8f0",
    0: "#c9c1b6",
    1: "#ebe4dc", 
    2: "#eae0ce",  
    3: "#e3b483",
    4: "#e19a6e",
    5: "#de8267",
    6: "#db6a49",
    7: "#ebd07d",
    8: "#e4cd73",
    9: "#e3ca66",
    10: "#e1c65b",
    11: "#e0c251",
    12: "#3c3a33"
}

def initialize():
    global displaySize, displayX, displayY, screen, running, wins, highScore
    wins = 0
    highScore = 0
    pygame.init()
    displaySize = pygame.display.get_desktop_sizes()[0]
    displayX = displaySize[0] // 2
    displayY = displaySize[1] // 2
    screen = pygame.display.set_mode((displayX, displayY), pygame.RESIZABLE)
    running = True
    newGame()

def newGame():
    global gameBoard, score, wonGame
    gameBoard = [
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0],
    [0, 0, 0, 0]]
    score = 0
    wonGame = False
    gameBoard = newTile(gameBoard)
    gameBoard = newTile(gameBoard)

def newTile(board):
    openList = []
    for i in range(4):
        for j in range(4):
            if board[i][j] == 0:
                openList.append([i, j])
    randomIndex = random.randint(0, len(openList) - 1)
    percentage = random.randint(1,10)
    if percentage == 1:
        randomNumber  = 2
    else:
        randomNumber = 1
    board[openList[randomIndex][0]][openList[randomIndex][1]] = randomNumber
    return board

def updateScore(value):
    global score, highScore
    score += value
    if score > highScore:
        highScore = score

def flipBoard(board):
    flippedBoard = []
    for i in range(4):
        flippedBoard.append(board[i][::-1])
    return flippedBoard

def flipBoardXY(board):
    newBoard = []
    for i in range(4):
        row = []
        for j in range(4):
            row.append(board[j][i])
        newBoard.append(row)
    return newBoard

def shiftTiles(board):
    for i in range(4):
        while 0 in board[i]:
            board[i].remove(0)
        length = len(board[i])
        for j in range(4 - length):
            board[i].append(0)
    return board

def combineTiles(board, bool):
    for i in range(4):
        for j in range(3):
            if board[i][j] == board[i][j+1] and board[i][j] != 0:
                board[i][j] += 1
                if j <= 1:
                    board[i][j+1:] = board[i][j+2:] + [0]
                else:
                    board[i][j+1] = 0
                if bool:
                    updateScore(2**board[i][j])
    return board

def move(board, direction):
    if direction == "LEFT":
        board = shiftTiles(board)
        board = combineTiles(board, True)
    elif direction == "RIGHT":
        board = flipBoard(board)
        board = shiftTiles(board)
        board = combineTiles(board, True)
        board = flipBoard(board)
    elif direction == "UP":
        board = flipBoardXY(board)
        board = shiftTiles(board)
        board = combineTiles(board, True)
        board = flipBoardXY(board)
    elif direction == "DOWN":
        board = flipBoardXY(board)
        board = flipBoard(board)
        board = shiftTiles(board)
        board = combineTiles(board, True)
        board = flipBoard(board)
        board = flipBoardXY(board)
    board = newTile(board)
    print(board) 
    return board

def updateScreen():
    global displayX, displayY, displaySize, screen, boardLength, boardX, boardY, borderWidth, boxLength

    displayX = pygame.display.get_window_size()[0]
    displayY = pygame.display.get_window_size()[1]
    screen.fill(colors["background"])

    if (displayX * 1/0.95) < (0.8 * displayY):
        boardLength = int(displayX * 0.95)
        boardX = (displayX // 2) - (boardLength // 2)
        boardY = (displayY // 2) - int(boardLength * 0.3)
    else:
        boardLength = int(0.75 * displayY)
        boardX = (displayX // 2) - (boardLength // 2)
        boardY = (displayY // 5)
    if boardLength % 41 != 0:
        boardX += (boardLength % 41) // 2
        boardY += (boardLength % 41) // 2
        boardLength -= boardLength % 41

    borderWidth = boardLength // 41
    boxLength = borderWidth * 9
    pygame.draw.rect(screen, (colors["grid"]), pygame.Rect(boardX, boardY, boardLength, boardLength), border_radius = boardLength // 40)

    marginX = boardLength // 30
    marginY = boardLength // 35
    smallFontSize = boardLength // 30
    smallFont = pygame.freetype.SysFont("harmonyossansscbold", smallFontSize)

    titleX = boardX + borderWidth
    titleY = boardY - int(boardLength * 0.225)
    titleFontSize = int(boardLength * 0.125)
    titleFont = pygame.freetype.SysFont("harmonyossansscbold", titleFontSize)
    titleFont.render_to(screen, (titleX, titleY), "2048", colors["textD"])
    titleHeight = titleFont.get_rect("2048")[3]

    scoreWidth = smallFont.get_rect("8888888888")[2]
    scoreHeight = smallFont.get_rect("8888888888")[3]
    smallFont.render_to(screen, (titleX + boardLength - (borderWidth + scoreWidth), titleY), "High Score:", colors["textD"])
    smallFont.render_to(screen, (titleX + boardLength - (borderWidth + scoreWidth), titleY + scoreHeight + marginY), f"{highScore}", colors["textD"])
    smallFont.render_to(screen, (titleX + boardLength - (borderWidth + scoreWidth * 2 + marginX), titleY), "Score:", colors["textD"])
    smallFont.render_to(screen, (titleX + boardLength - (borderWidth + scoreWidth * 2 + marginX), titleY + scoreHeight + marginY), f"{score}", colors["textD"])
    smallFont.render_to(screen, (titleX + boardLength - (borderWidth + int(scoreWidth * 2.75) + marginX * 2), titleY), "Wins:", colors["textD"])
    smallFont.render_to(screen, (titleX + boardLength - (borderWidth + int(scoreWidth * 2.75) + marginX * 2), titleY + scoreHeight + marginY), f"{wins}", colors["textD"])
    
    line1Txt = "Use the arrow keys or WASD to play."
    line2Txt = "Press R to restart."
    line1Height = smallFont.get_rect(line1Txt)[3]
    smallFont.render_to(screen, (titleX, titleY + titleHeight + marginY), line1Txt, colors["textD"])
    smallFont.render_to(screen, (titleX, titleY + titleHeight + marginY * 2 + line1Height), line2Txt, colors["textD"])

    numFontSize1 = boxLength // 2
    numFontSize2 = int(boxLength * 0.375)
    numFontSize3 = int(boxLength * 0.3)
    numFontSize4 = int(boxLength * 0.25)
    numFont1 = pygame.freetype.SysFont("harmonyossansscbold", numFontSize1)
    numFont2 = pygame.freetype.SysFont("harmonyossansscbold", numFontSize2)
    numFont3 = pygame.freetype.SysFont("harmonyossansscbold", numFontSize3)
    numFont4 = pygame.freetype.SysFont("harmonyossansscbold", numFontSize4)

    for i in range(4):
        for j in range(4):
            boxX = boardX + (i * boxLength) + ((i + 1) * borderWidth)
            boxY = boardY + (j * boxLength) + ((j + 1) * borderWidth)
            if gameBoard[j][i] > 12:
                tileColor = colors[12]
            else:
                tileColor = colors[gameBoard[j][i]]
            pygame.draw.rect(screen, tileColor, pygame.Rect(boxX, boxY, boxLength, boxLength), border_radius = boxLength // 20)
            if gameBoard[j][i] > 0:
                text = f"{2**gameBoard[j][i]}"
                textLen = len(text)
                if textLen == 6:
                    boxFont = numFont4
                elif textLen == 5:
                    boxFont = numFont3
                elif textLen == 4:
                    boxFont = numFont2
                else:
                    boxFont = numFont1
                if gameBoard[j][i] == 1 or gameBoard[j][i] == 2:
                    boxTxtColor = colors["textD"]
                else:
                    boxTxtColor = colors["textL"]
                numberBoxWidth = boxFont.get_rect(text)[2]
                numberBoxHeight = boxFont.get_rect(text)[3]
                boxFont.render_to(screen, (boxX + (boxLength - numberBoxWidth) //2, boxY + (boxLength - numberBoxHeight) // 2), text, boxTxtColor)

    pygame.display.flip()

def checkValidMoves(board):
    moves = []
    for i in range(4):
        newBoard = board
        if i == 0:
            newBoard = flipBoard(newBoard)
            newBoard = flipBoard(newBoard)
            newBoard = shiftTiles(newBoard)
            newBoard = combineTiles(newBoard, False)
            if board != newBoard:
                moves.append('LEFT')
        if i == 1:
            newBoard = flipBoard(newBoard)
            newBoard = shiftTiles(newBoard)
            newBoard = combineTiles(newBoard, False)
            newBoard = flipBoard(newBoard)
            if board != newBoard:
                moves.append("RIGHT")
        if i == 2:
            newBoard = flipBoardXY(newBoard)
            newBoard = shiftTiles(newBoard)
            newBoard = combineTiles(newBoard, False)
            newBoard = flipBoardXY(newBoard)
            if board != newBoard:
                moves.append("UP")
        if i == 3:
            newBoard = flipBoardXY(newBoard)
            newBoard = flipBoard(newBoard)
            newBoard = shiftTiles(newBoard)
            newBoard = combineTiles(newBoard, False)
            newBoard = flipBoard(newBoard)
            newBoard = flipBoardXY(newBoard)
            if board != newBoard:
                moves.append("DOWN")
    return moves
    
def checkWinLoss():
    global gameBoard, wins, wonGame
    validMoves = checkValidMoves(gameBoard)
    for i in range(4):
        if (11 in gameBoard[i]) and (not wonGame):
            return "W"
    if validMoves == []:
        return "L"

def main():
    global displaySize, displayX, displayY, screen, running, wins, highScore, gameBoard, score, wonGame
    initialize()

    while running:
        x = True
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                validMoves = checkValidMoves(gameBoard)
                if (event.key == pygame.K_w or event.key == pygame.K_UP) and "UP" in validMoves:
                    print("UP")
                    gameBoard = move(gameBoard, "UP")
                if (event.key == pygame.K_s or event.key == pygame.K_DOWN) and "DOWN" in validMoves:
                    print("DOWN")
                    gameBoard = move(gameBoard, "DOWN")
                if (event.key == pygame.K_a or event.key == pygame.K_LEFT) and "LEFT" in validMoves:
                    print("LEFT")
                    gameBoard = move(gameBoard, "LEFT")
                if (event.key == pygame.K_d or event.key == pygame.K_RIGHT) and "RIGHT" in validMoves:
                    print("RIGHT")
                    gameBoard = move(gameBoard, "RIGHT")
                if event.key == pygame.K_r:
                    newGame()
                x = True
                winLoss = checkWinLoss()
                if winLoss == "W":
                    wins += 1
                    wonGame = True
                    runningW = True
                    while runningW:
                        displayX = pygame.display.get_window_size()[0]
                        displayY = pygame.display.get_window_size()[1]
                        screen.fill(colors["background"])

                        if (displayX * 1/0.95) < (0.8 * displayY):
                            boardLength = int(displayX * 0.95)
                            boardX = (displayX // 2) - (boardLength // 2)
                            boardY = (displayY // 2) - int(boardLength * 0.3)
                        else:
                            boardLength = int(0.75 * displayY)
                            boardX = (displayX // 2) - (boardLength // 2)
                            boardY = (displayY // 5)
                        if boardLength % 41 != 0:
                            boardX += (boardLength % 41) // 2
                            boardY += (boardLength % 41) // 2
                            boardLength -= boardLength % 41

                        marginX = boardLength // 30
                        marginY = boardLength // 35
                        smallFontSize = boardLength // 30
                        smallFont = pygame.freetype.SysFont("harmonyossansscbold", smallFontSize)

                        titleFontSize = int(boardLength * 0.125)
                        titleFont = pygame.freetype.SysFont("harmonyossansscbold", titleFontSize)

                        line1 = "YOU WIN!"
                        line2 = f"Score: {score}"
                        line3 = "Press C to keep playing."
                        line4 = "Press R to restart."
                        line1W = titleFont.get_rect(line1)[2]
                        line1H = titleFont.get_rect(line1)[3]
                        line2W = smallFont.get_rect(line2)[2]
                        line2H = smallFont.get_rect(line2)[3]
                        line3W = smallFont.get_rect(line3)[2]
                        line3H = smallFont.get_rect(line3)[3]
                        line4W = smallFont.get_rect(line4)[2]

                        titleFont.render_to(screen, (displayX // 2 - line1W // 2, boardY), line1, colors["textD"])
                        smallFont.render_to(screen, (displayX // 2 - line2W // 2, boardY + line1H + marginY), line2, colors["textD"])
                        smallFont.render_to(screen, (displayX // 2 - line3W // 2, boardY + line1H + line2H + marginY * 2), line3, colors["textD"])
                        smallFont.render_to(screen, (displayX // 2 - line4W // 2, boardY + line1H + line2H + line3H + marginY * 3), line4, colors["textD"])

                        for i in pygame.event.get():
                            if i.type == pygame.QUIT:
                                runningW = False
                                running = False
                            elif i.type == pygame.KEYDOWN:
                                if i.key == pygame.K_r:
                                    newGame()
                                    runningW = False
                                elif i.key == pygame.K_c:
                                    runningW = False

                        pygame.display.flip()
                elif winLoss == "L":
                    runningL = True
                    while runningL:
                        displayX = pygame.display.get_window_size()[0]
                        displayY = pygame.display.get_window_size()[1]
                        screen.fill(colors["background"])

                        if (displayX * 1/0.95) < (0.8 * displayY):
                            boardLength = int(displayX * 0.95)
                            boardX = (displayX // 2) - (boardLength // 2)
                            boardY = (displayY // 2) - int(boardLength * 0.3)
                        else:
                            boardLength = int(0.75 * displayY)
                            boardX = (displayX // 2) - (boardLength // 2)
                            boardY = (displayY // 5)
                        if boardLength % 41 != 0:
                            boardX += (boardLength % 41) // 2
                            boardY += (boardLength % 41) // 2
                            boardLength -= boardLength % 41

                        marginX = boardLength // 30
                        marginY = boardLength // 35
                        smallFontSize = boardLength // 30
                        smallFont = pygame.freetype.SysFont("harmonyossansscbold", smallFontSize)

                        titleFontSize = int(boardLength * 0.125)
                        titleFont = pygame.freetype.SysFont("harmonyossansscbold", titleFontSize)

                        line1 = "Game Over!"
                        line2 = f"Score: {score}"
                        line3 = "Press R to restart."
                        line1W = titleFont.get_rect(line1)[2]
                        line1H = titleFont.get_rect(line1)[3]
                        line2W = smallFont.get_rect(line2)[2]
                        line2H = smallFont.get_rect(line2)[3]
                        line3W = smallFont.get_rect(line3)[2]
                        
                        titleFont.render_to(screen, (displayX // 2 - line1W // 2, boardY), line1, colors["textD"])
                        smallFont.render_to(screen, (displayX // 2 - line2W // 2, boardY + line1H + marginY), line2, colors["textD"])
                        smallFont.render_to(screen, (displayX // 2 - line3W // 2, boardY + line1H + line2H + marginY * 2), line3, colors["textD"])

                        pygame.display.flip()

                        for i in pygame.event.get():
                            if i.type == pygame.QUIT:
                                runningL = False
                                running = False
                            elif i.type == pygame.KEYDOWN:
                                if i.key == pygame.K_r:
                                    newGame()
                                    runningL = False

                updateScreen()
        if x:
            updateScreen()
        
        pygame.time.delay(100)

    pygame.quit()

if __name__ == "__main__":
    main()