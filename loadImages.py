import pygame, sys, random
from pygame.locals import *

def loadCurtain():
    

    curtains = []
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain00.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain01.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain02.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain03.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain04.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain05.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain06.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain07.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain08.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain09.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain10.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain11.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain12.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain13.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain14.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain15.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain16.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain17.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain18.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain19.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain20.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain21.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain22.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain23.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain24.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain25.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain26.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain27.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain28.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain29.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain30.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain31.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain32.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain33.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain34.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain35.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain36.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain37.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain38.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain39.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain40.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain41.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain42.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain43.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain44.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain45.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain46.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain47.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain48.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain49.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain50.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain51.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain52.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain53.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain54.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain55.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain56.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain57.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain58.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain59.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain60.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain61.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain62.png"), (1280,720)))
    curtains.append(pygame.transform.scale(pygame.image.load(r"assets/curtain/curtain63.png"), (1280,720)))

    return curtains 
                                                                                
def loadLoadingScreen():

    loadingScreen = []

    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (3).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (4).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (5).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (6).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (7).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (8).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (9).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (10).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (11).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (12).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (13).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (14).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (15).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (16).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (17).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (18).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (19).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (20).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (21).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (22).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (23).gif"), (1280,720)))
    loadingScreen.append(pygame.transform.scale(pygame.image.load(r"assets/loadingScreen/loading (24).gif"), (1280,720)))

    return loadingScreen




def loadSmashingKeyboard() :

    keyboard = []

    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (1).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (2).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (3).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (4).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (5).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (6).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (7).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (8).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (9).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (10).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (11).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (12).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (13).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (14).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (15).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (16).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (17).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (18).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (19).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (20).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (21).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (22).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (23).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (24).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (25).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (26).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (27).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (28).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (29).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (30).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (31).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (32).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (33).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (34).gif"), (1280,720)))
    keyboard.append(pygame.transform.scale(pygame.image.load(r"assets/smashingKeyboard/sk (35).gif"), (1280,720)))

    return keyboard


def loadWalkingForwardImages() :

    walkingForward = []

    walkingForward.append(pygame.image.load(r"assets/spritSheet/tile104.png"))
    walkingForward.append(pygame.image.load(r"assets/spritSheet/tile105.png"))
    walkingForward.append(pygame.image.load(r"assets/spritSheet/tile106.png"))
    walkingForward.append(pygame.image.load(r"assets/spritSheet/tile107.png"))
    walkingForward.append(pygame.image.load(r"assets/spritSheet/tile108.png"))
    walkingForward.append(pygame.image.load(r"assets/spritSheet/tile109.png"))
    walkingForward.append(pygame.image.load(r"assets/spritSheet/tile110.png"))
    walkingForward.append(pygame.image.load(r"assets/spritSheet/tile111.png"))
    walkingForward.append(pygame.image.load(r"assets/spritSheet/tile112.png"))

    return walkingForward

def loadWalkingLeftImages() :

    walkingLeft = []

    walkingLeft.append(pygame.image.load(r"assets/spritSheet/tile117.png"))
    walkingLeft.append(pygame.image.load(r"assets/spritSheet/tile118.png"))
    walkingLeft.append(pygame.image.load(r"assets/spritSheet/tile119.png"))
    walkingLeft.append(pygame.image.load(r"assets/spritSheet/tile120.png"))
    walkingLeft.append(pygame.image.load(r"assets/spritSheet/tile121.png"))
    walkingLeft.append(pygame.image.load(r"assets/spritSheet/tile122.png"))
    walkingLeft.append(pygame.image.load(r"assets/spritSheet/tile123.png"))
    walkingLeft.append(pygame.image.load(r"assets/spritSheet/tile124.png"))
    walkingLeft.append(pygame.image.load(r"assets/spritSheet/tile125.png"))

    return walkingLeft

def loadWalkingBackwardtImages() :

    walkingBackward = []

    walkingBackward.append(pygame.image.load(r"assets/spritSheet/tile130.png"))
    walkingBackward.append(pygame.image.load(r"assets/spritSheet/tile131.png"))
    walkingBackward.append(pygame.image.load(r"assets/spritSheet/tile132.png"))
    walkingBackward.append(pygame.image.load(r"assets/spritSheet/tile133.png"))
    walkingBackward.append(pygame.image.load(r"assets/spritSheet/tile134.png"))
    walkingBackward.append(pygame.image.load(r"assets/spritSheet/tile135.png"))
    walkingBackward.append(pygame.image.load(r"assets/spritSheet/tile136.png"))
    walkingBackward.append(pygame.image.load(r"assets/spritSheet/tile137.png"))
    walkingBackward.append(pygame.image.load(r"assets/spritSheet/tile138.png"))

    return walkingBackward


def loadWalkingRightImages() :

    walkingRight = []

    walkingRight.append(pygame.image.load(r"assets/spritSheet/tile143.png"))
    walkingRight.append(pygame.image.load(r"assets/spritSheet/tile144.png"))
    walkingRight.append(pygame.image.load(r"assets/spritSheet/tile145.png"))
    walkingRight.append(pygame.image.load(r"assets/spritSheet/tile146.png"))
    walkingRight.append(pygame.image.load(r"assets/spritSheet/tile147.png"))
    walkingRight.append(pygame.image.load(r"assets/spritSheet/tile148.png"))
    walkingRight.append(pygame.image.load(r"assets/spritSheet/tile149.png"))
    walkingRight.append(pygame.image.load(r"assets/spritSheet/tile150.png"))
    walkingRight.append(pygame.image.load(r"assets/spritSheet/tile151.png"))

    return walkingRight
