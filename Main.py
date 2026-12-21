import pygame as p

p.init()

screenWidth = 729
screenHeight = screenWidth

white = (255, 255, 255)
black = (0, 0, 0)
red = (255, 0, 0)
blue = (0, 0, 255)

screen = p.display.set_mode((screenWidth, screenHeight))
p.display.set_caption("Mega Tic Tac Toe")
screen.fill(white)

minSquares = 27
medSquares = 9
megaSquares = 3

def screenSetup():
    for q in range(3):
        if q == 0:
            squareWidth = screenWidth // megaSquares
            drawWidth = 10

        if q == 1:
            squareWidth = screenWidth // medSquares
            drawWidth = 5

        if q == 2:
            squareWidth = screenWidth // minSquares
            drawWidth = 1

        for x in range(screenWidth // squareWidth):
            for y in range(screenWidth // squareWidth):
                p.draw.rect(screen, black, (x * squareWidth, y * squareWidth, squareWidth, squareWidth), drawWidth)

screenSetup()
p.display.flip()      

running = True
counter = 0
col = white

squareSize = screenWidth // minSquares

while running:
    for event in p.event.get():
        if event.type == p.MOUSEBUTTONDOWN:
            clickPos = event.pos
            counter +=1
            if counter % 2 == 0:
                col = blue
                p.draw.circle(screen, col,((clickPos[0]//27)*squareSize + squareSize//2 , (clickPos[1]//27)*squareSize + squareSize//2), squareSize//2 ,width = 6)
            elif counter % 2 != 0:
                col = red
                p.draw.line(screen, col,((clickPos[0]//27 )*squareSize, (clickPos[1]//27 )*squareSize),((clickPos[0]//27 +1)*squareSize, (clickPos[1]//27 +1)*squareSize), width = 6)
                p.draw.line(screen, col,((clickPos[0]//27 +1)*squareSize, (clickPos[1]//27 )*squareSize),((clickPos[0]//27)*squareSize, (clickPos[1]//27 +1)*squareSize), width = 6)
        screenSetup()
        p.display.flip()
