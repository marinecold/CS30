#Lorenzo Clarke
#203245@gscs.ca
#Assignment 17 - Asteroid

import ctypes #import the library we need for sound

AsteroidX = 0 #define the X point of the center of the asteroid
AsteroidY = 0 #define the Y point of the center of the asteroid
AWidth = 0 #define the width (diameter) of the asteroid
Score = -1 #define the score variable (-1 because the first asteroid adds 1 at the begining of the game making it start at 0)
GameEnded = False #define a boolean that says if the game is over or not

def setup(): #this function sets the size of the canvas to 700x700pixels, sets the background colour to black, starts the music and spawns an asteroid in at the start of the game
    size(700,700) #sets the canvas size to 700x700
    background(0) #sets the background to black
    play_mp3("BGmusic.mp3") #starts playing the music
    AsteroidNew() #spawns a new asteroid to start the game
   
def play_mp3(file_path): #This is the function to actually play music. Only works on Windows
    # Sends a direct command to Windows Media Control Interface to play the MP3
    stop_mp3()
    ctypes.windll.winmm.mciSendStringW(f"open {file_path} type mpegvideo alias mp3audio", None, 0, 0)
    ctypes.windll.winmm.mciSendStringW("play mp3audio", None, 0, 0)
   
def stop_mp3(): #This function stops the audio
    ctypes.windll.winmm.mciSendStringW("stop mp3audio", None, 0, 0)
    ctypes.windll.winmm.mciSendStringW("close mp3audio", None, 0, 0)
    
def draw():#this function grows the asteroid or ends the game if the asteroid is too big
    global AWidth #put the global variable here so that it can be edited
    
    if AWidth < 100: #check if the width is less than 100px
        fill(255) #sets the shape infill colour to white
        circle(AsteroidX,AsteroidY,AWidth) #draws a circle at the variable x and y asteroid coordinates
        AWidth = AWidth + 1 #makes the width of the asteroid 1 px wider
    else: #if width is not under 100px
        EndGame() #trigger the function to end the game
    
def AsteroidNew(): #updates the random asteroid position the score
    global AWidth,AsteroidX,AsteroidY,Score #put the global variables here so that they can be edited
    
    background(0)
    fill(255)
    AWidth = 0
    AsteroidX = random(50, 700)
    AsteroidY = random(50, 700)
    Score = Score + 1
    text("Score = ", 50, 50)
    text(Score,90,50)
    
def mouse_pressed():
    global GameEnded
    if GameEnded == False:
        a = mouse_x - AsteroidX
        b = mouse_y - AsteroidY
        if (a ** 2) + (b ** 2) <= ((AWidth / 2) ** 2): #pythagorine theorum
            AsteroidNew()
    
def EndGame():
    global Score,GameEnded
    
    fill(255,0,0)
    circle(AsteroidX,AsteroidY,AWidth)
    stop_mp3()
    text("Game Over",325,350)
    text("Press 'r' to restart",325,370)
    GameEnded = True
    
def key_pressed():
    global Score,GameEnded
    
    if key == 'r':
        Score = -1
        background(0)
        text("Score = ", 50, 50)
        text(Score,90,50)
        AsteroidNew()
        play_mp3("BGmusic.mp3")
        GameEnded = False
    