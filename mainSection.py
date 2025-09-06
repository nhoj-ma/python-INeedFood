from re import L
import pygame, sys, random, loadImages

from pygame.display import update

from pygame import mouse
import time as timeSys
from pygame.locals import *
from datetime import *

pygame.init()

#===========================
#Colors
BACKGROUND = (255,255,255)
RED = (255,0,0)
GREEN = (0,255,0)
BLUE = (0,0,255)
#===========================
#game setup
FPS = 144
fpsClock = pygame.time.Clock()
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
Window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
characterWidth = 100
characterHeight = 150
topLeftCorner = (0,0)
#========================================
#update the screen
def updateScreen():
    pygame.display.update()
    fpsClock.tick(FPS)
    return True
#========================================

#========================================
#function that drive the loading screen
def loadingProgress(progress, loadingScreen):
    Window.blit(loadingScreen[progress],(0,0))
    updateScreen()
    return True
#========================================

#load loading screen images
loadingScreenss = loadImages.loadLoadingScreen()
loadingProgress(1, loadingScreenss)
#load walking character images
walkingForward = loadImages.loadWalkingForwardImages() ###size = size of one image * image numbers
#walkingForward = resizeImage(walkingForward, characterWidth, characterHeight)
loadingProgress(2, loadingScreenss)
walkingLeft = loadImages.loadWalkingLeftImages()
#walkingLeft = resizeImage(walkingLeft, characterWidth, characterHeight)
loadingProgress(3, loadingScreenss)
walkingRight = loadImages.loadWalkingRightImages()
#walkingRight = resizeImage(walkingRight, characterWidth, characterHeight)
loadingProgress(4, loadingScreenss)
walkingBackward = loadImages.loadWalkingBackwardtImages()
#walkingBackward = resizeImage(walkingBackward, characterWidth, characterHeight)
loadingProgress(5, loadingScreenss)
#restart button
restartButton = pygame.image.load(r'assets/buttons/restartButton.png')
loadingProgress(7, loadingScreenss)
##set caption of the game window
pygame.display.set_caption('I Need Food!')
loadingProgress(9, loadingScreenss)
##load title screen image
titleScreen = pygame.image.load(r'assets/ts.png')
loadingProgress(10, loadingScreenss)
#load multiplayer button
multiplayerButton = pygame.image.load(r'assets/buttons/nomultiplayerbutton1.png')
#game over screen
gameOverScreen = pygame.image.load(r'assets/gameOverScreen3.png')
loadingProgress(12, loadingScreenss)
#load single player button
singlePlayerButton = pygame.image.load(r'assets/buttons/sp2.png')
loadingProgress(13, loadingScreenss)
#load controls button
controls1 = pygame.image.load(r'assets/buttons/controls1.png')
loadingProgress(14, loadingScreenss)
#load quit button image
quitButton = pygame.image.load(r'assets/buttons/qb.png')
loadingProgress(15, loadingScreenss)
#load and resize food images
food1 = pygame.transform.scale(pygame.image.load(r'assets/foods/food1.png'), (50, 39))
loadingProgress(16, loadingScreenss)
food2 = pygame.transform.scale(pygame.image.load(r'assets/foods/food2.png'), (100, 58))
loadingProgress(17, loadingScreenss)
food3 = pygame.transform.scale(pygame.image.load(r'assets/foods/food3.png'), (40, 28))
loadingProgress(18, loadingScreenss)
#load and resize trashes images
trash1 = pygame.transform.scale(pygame.image.load(r'assets/trashes/trash2.png'), (40, 35))
trash2 = pygame.transform.scale(pygame.image.load(r'assets/trashes/trash1.png'), (30, 25))
loadingProgress(20, loadingScreenss)
#lifes images
hearts3 = pygame.transform.scale(pygame.image.load(r'assets/hearts/3.png'), (100, 56))
hearts2 = pygame.transform.scale(pygame.image.load(r'assets/hearts/2.png'), (100, 56))
loadingProgress(21, loadingScreenss)
hearts1 = pygame.transform.scale(pygame.image.load(r'assets/hearts/1.png'), (100, 56))
#load curtain animations
curtainss = loadImages.loadCurtain()
#smashing keyboard animations load
smashingKeyboard = loadImages.loadSmashingKeyboard()
loadingProgress(21, loadingScreenss)
#load controls page image
showControls = pygame.image.load('assets/controls/controlPage.png')
#load main menu button
mainMenuButton = pygame.image.load(r'assets/buttons/mm1.png')
loadingProgress(21, loadingScreenss)
#load im game image
inGameBG = pygame.image.load(r'assets/inGameBG.png')
#generate items array
items = []
items.append(trash1) 
items.append(trash2)
items.append(food1)
items.append(food2)
items.append(food3)
#load idle character
idleCharacter = pygame.image.load(r'assets/spritSheet/tile135.png')

#no multiplayer text
font = pygame.font.Font('font1.ttf', 55)
fontSmall = pygame.font.Font('font1.ttf', 25)
text1 = font.render("There is no multiplayer!!!" , True, RED, None)
#==============================
#quit
def determineQuit():
    for event in pygame.event.get() :
            if event.type == QUIT :
                pygame.quit()
                sys.exit()
    return None
#==============================


#========================================
#write high score to file
def writeScoreInFile (score) :
    file = open("highScore.txt", 'a')
    dateAndTime = datetime.now()
    dateAndTime = dateAndTime.strftime("%d/%m/%Y %H:%M:%S")
    file.write(f'/n{score},{dateAndTime}')
    file.close()

#determine high score
def highScoreDetermine(newScore, scores):
    
    count = scores.index(max(scores))

    if int(newScore) > int(max(scores)) :
        return True, count

    return False, count

#game over screen and showing high scores
def gameOver (score):
    scores = open("highScore.txt")
    line = scores.readline().strip()
    previousScores = []
    previousScoresDate = []

    while line != '' :
        scoreAndDate = line.split(",")
        #print(f'debug: {scoreAndDate[0]} is made in {scoreAndDate[1]}')
        line = scores.readline().strip()
        previousScores.append(int(scoreAndDate[0]))
        previousScoresDate.append(scoreAndDate[1])
        
    highScore, theHighScore = highScoreDetermine(score, previousScores)
    writeScoreInFile(score)
    while 1 == 1 :
        for event in pygame.event.get() :
            if event.type == QUIT :
                pygame.quit()
                sys.exit()
        mousex, mousey = pygame.mouse.get_pos()
        mouseClick = pygame.mouse.get_pressed()
        
        if highScore == True :
            Window.blit(gameOverScreen ,(0,0))
            Window.blit(font.render(f"Score: {score} High Score: {score}" , True, (255,255,255), None), (320,550))
            
        else:
            Window.blit(gameOverScreen ,(0,0))
            Window.blit(font.render(f"Score: {score} High Score: {previousScores[theHighScore]}" , True, (255,255,255), None), (320,550))
            
        # if mousex > 14 and mousex < 327 and mousey > 640 and mousey < 703 :
            
        #     Window.blit(restartButton, (10, 637))

        #     if mouseClick[0] == 1 :
        #         transitionToMainGame()

        if mousex > 952 and mousex < 1265 and mousey > 641 and mousey < 702 :

            Window.blit(mainMenuButton ,(948,637))
            
            if mouseClick[0] == 1 :
                whenMainMenuButtonPressed()
            
        pygame.display.update()
        
    writeScoreInFile(score)
#========================================


#=================================================================================
#collision detection
def detectCollision (object1X, object1Y, object1W, object1H, object2X, object2Y, object2W, object2H) :
    #print("debug: detect collision")
    # is object 1 above object 2?
    if (object1Y + object1H < object2Y) :
        return False
    # is object 1 below object 2?
    if (object1Y > object2Y + object2H) :
        return False
    # is object 1 to the right of object 2?
    if (object1X + object1W < object2X) :
        return False
    # is object 1 to the left of object 2?
    if (object1X > object2X + object2W):
        return False
    
    return True
#=================================================================================


#==============================
#show controls
def showingControls() : 
    while 1 == 1 :
        mouseX, mouseY = pygame.mouse.get_pos()

        determineQuit()
        Window.blit(showControls,(topLeftCorner))
        if mouseX > 32 and mouseX < 343 and mouseY > 635 and mouseY < 696 :
            Window.blit(mainMenuButton, (27,632))
            mouseClick = pygame.mouse.get_pressed()
            if mouseClick[0] == 1:
                whenMainMenuButtonPressed()
        updateScreen()

#==============================

#==============================
#when main menu button is pressed
def whenMainMenuButtonPressed():
    imagePosition = titleScreen.get_rect()
    imagePosition = imagePosition.move(1280,0)

    while imagePosition > (0,0,1280,720) :

        imagePosition = imagePosition.move(-20,0) #move the image to the appropriate position
        Window.blit(titleScreen,(imagePosition))
        updateScreen()

    return mainMenu() #return back to main menu
#==============================

#==============================
#when controls button is pressed
def whenControlsButtonPressed() :
    imagePosition = showControls.get_rect()
    imagePosition = imagePosition.move(-1280, 0)

    while imagePosition != (0,0,1280,720) :
        imagePosition = imagePosition.move(20,0)
        Window.blit(showControls, (imagePosition))
        updateScreen()

    showingControls()
#==============================


#==============================
#transition to main game
def transitionToMainGame(player) :
    number = 63
    while number >= 1 :
        Window.blit(curtainss[number],(topLeftCorner))
        updateScreen()
        number -= 1

    updateScreen()
    while number < 64 :
        Window.blit(inGameBG,(topLeftCorner))
        Window.blit(curtainss[number], (topLeftCorner))
        updateScreen()
        number += 1
    if player == 1 :
        return singlePlayerGame()
    if player == 2 :
        return True#multiplayerGame()
#==============================


#=================================================================================
class fallingItems: 
    def __init__(self, xcoord, ycoord, itemType):
        self.Y = ycoord
        self.X = xcoord
        self.type = itemType
        self.fallingSpeed = random.randrange(1,8)
        if itemType == food1 :
            self.W = 50
            self.H = 39
            self.score = 2
        elif itemType == food2 :
            self.W = 100
            self.H = 58
            self.score = 3
        elif itemType == food3 :
            self.W = 20
            self.H = 14
            self.score = 1
        elif itemType == trash1 :
            self.W = 60
            self.H = 49
            self.score = 0
        elif itemType == trash2 :
            self.W = 30
            self.H = 25
            self.score = 0
    def increaseYCoord(self, ycoord, distance):
        return ycoord + distance
    
#=================================================================================


#=================================================================================
class character:
    
    def __init__(self, xcoord, ycoord):
        self.X = xcoord
        self.Y = ycoord
        self.W = characterWidth
        self.H = characterHeight

    def moveCharacter(self, xcoord, ycoord, direction, distance):
        if direction == "Right" :
            return (xcoord + distance), (ycoord)
        if direction == "Left" :
            return (xcoord - distance), (ycoord)
        if direction == "Up" :
            return (xcoord, (ycoord - distance))
        if direction == "Down" :
            return (xcoord, (ycoord + distance))
        return xcoord, ycoord
        
#=================================================================================


#==============================
def singlePlayerKeyboardInputs() :
    pressed = pygame.key.get_pressed()
    direction = "none"
    sprinting = False
    jump = False

    if pressed[K_d] :
        direction = "Right"

    if pressed[K_LSHIFT] :
        sprinting = True

    if pressed[K_a] :
        direction = "Left"

    if pressed[K_SPACE] :
        jump = True
    

    return direction, sprinting, jump
#==============================


#==============================
def singlePlayerGame() :

    character1 = character(0,560)

    screenItems = []
    time = 0

    while character1.X < 470:

        for walkings in walkingRight :
            Window.blit(inGameBG,(topLeftCorner))
            Window.blit(walkings, (character1.X, character1.Y))
            updateScreen()
            pygame.time.delay(30)
            character1.X , character1.Y = character1.moveCharacter(character1.X, character1.Y, "Right", 5)
    
    character1.moveCharacter(character1.X, character1.Y, "Left", 10)
    time = 151
    walkingSpeedCount = 0
    walkingSpeed = 8
    timeLimit = 100
    life = 3
    score = 0
    sprintingPower = 150

    walkCounter = 0
    walkingCounterCounter = 0
    enableSprinting = True
    enableJumping = True
    isJumping = False
    while 1 == 1 :
        if character1.Y < 560 :
            character1.X, character1.Y = character1.moveCharacter(character1.X, character1.Y, "Down", 4)
        if character1.Y == 560 :
            enableJumping = True
        if character1.Y > 560 :
            character1.Y = 560

        characterWidth = 200
        characterHeight = 156
        sprinting = False

        walkingCounterCounter += 1
        if walkingCounterCounter >= 3 :
            walkingCounterCounter = 0
            walkCounter += 1
            if walkCounter >= 8 :
                walkCounter = 0

        if time > timeLimit :
            screenItems.append(fallingItems(random.randrange(0,1128), -720, random.choice(items)))
            time = 0
            if timeLimit > 30 :
                timeLimit -= 5
        
        if walkingSpeedCount > 350 :
            if walkingSpeed < 8 :
                walkingSpeed += 1
            walkingSpeedCount = 0
        
        count = 0
        direction, sprinting, isJumping = singlePlayerKeyboardInputs()

        if isJumping == True and enableJumping == True and character1.Y > 410 :
            character1.X, character1.Y = character1.moveCharacter(character1.X, character1.Y, "Up", 30)
        elif character1.Y <= 410 :
            enableJumping = False

        if sprinting == True and sprintingPower > 0 and enableSprinting == True and direction != "none" :
            character1.X, character1.Y = character1.moveCharacter (character1.X, character1.Y, direction, (walkingSpeed*3))
            sprintingPower -= 5
        else:
            character1.X, character1.Y = character1.moveCharacter(character1.X, character1.Y, direction, walkingSpeed)
        
        Window.blit(inGameBG, (topLeftCorner))
        pygame.draw.rect(Window, GREEN, pygame.Rect(1070, 90, 170, 50))
        pygame.draw.rect(Window, RED, pygame.Rect(1080, 100, sprintingPower, 30))

        for i in screenItems :
            Window.blit(i.type, (i.X, i.Y))

        if life == 3 :
            Window.blit(hearts3, (10, -5))
        elif life == 2 :
            Window.blit(hearts2, (10,-5))
        elif life == 1 :
            Window.blit(hearts1, (10,-5))
        elif life == 0 :
            gameOver(score)

        Window.blit(fontSmall.render(f"Score: {str(score)}", True, (0,0,0), None), (1130, 22))

        if direction == "Left" :
            Window.blit(walkingLeft[walkCounter], (character1.X, character1.Y))
        elif direction == "Right" :
            Window.blit(walkingRight[walkCounter], (character1.X, character1.Y))
        else:
            Window.blit(idleCharacter, (character1.X, character1.Y))

        for item in screenItems :
            item.Y = item.increaseYCoord(item.Y, item.fallingSpeed)
        count = 0
        for item in screenItems :
            if item.Y > 750 :
                del screenItems[count]
            count += 1
        count = 0
        for item in screenItems :
            if detectCollision(character1.X, character1.Y, character1.W, character1.H, item.X, item.Y, item.W, item.H) == True :
                newScore = score + item.score
                del screenItems[count]
                if newScore == score :
                    life -= 1
                score = newScore
            count += 1

        time += 1
        count = 0

        determineQuit()

        if character1.X < -130 :
            character1.X = 1320
        if character1.X > 1320 :
            character1.X = -130

        updateScreen()

        walkingSpeedCount += 1
        if sprintingPower < 150 :
            sprintingPower += 0.5
        if sprintingPower <= 5 :
            enableSprinting = False
        elif sprintingPower >= 150 :
            enableSprinting = True
    

#==============================

#==============================
#main menu
def mainMenu():
    while 1==1 :
        mouseX, mouseY = pygame.mouse.get_pos() #define the x and y coord of the cursor
        determineQuit()

        mouseClick = pygame.mouse.get_pressed()
        Window.blit(titleScreen, topLeftCorner)
        if mouseX > 483 and mouseX < 796 and mouseY > 361 and mouseY < 423 :
            Window.blit(singlePlayerButton, (480, 357))
            if mouseClick[0] == 1:
                transitionToMainGame(1)
        
        if mouseX > 483 and mouseX < 796 and mouseY > 458 and mouseY < 519 :
            Window.blit(multiplayerButton, (480,455))
            if mouseClick[0] == 1 :
                transitionToMainGame(2)
        
        if mouseX > 483 and mouseX < 796 and mouseY > 567 and mouseY < 629 :
            Window.blit(controls1, (479,551))
            if mouseClick[0] == 1 :
                whenControlsButtonPressed()

        if mouseX > 1059 and mouseX < 1271 and mouseY > 668 and mouseY < 709 :
            Window.blit(quitButton, (1055,664))
            #quit
            if mouseClick[0] == 1 :
                pygame.quit()
                sys.exit()
        
        updateScreen()

#==============================

#==============================
def main():
    mainMenu()

    return None
#==============================

mainMenu()