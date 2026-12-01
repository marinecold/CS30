#Lorenzo Clarke
#203245@gscs.ca
#Assignment 17 - Asteroid

import ctypes

AsteroidX = 0
AsteroidY = 0
AWidth = 0
Score = 0

def setup():
    size(700,700) #Sets the canvas size to 700x700
    background(0) #Sets the background to black
    play_mp3("BGmusic.mp3") #Plays the music
    AsteroidNew()
   
def play_mp3(file_path): #This is the function to actually play music. Only works on Windows
    # Sends a direct command to Windows Media Control Interface to play the MP3
    stop_mp3()
    ctypes.windll.winmm.mciSendStringW(f"open {file_path} type mpegvideo alias mp3audio", None, 0, 0)
    ctypes.windll.winmm.mciSendStringW("play mp3audio", None, 0, 0)
   
def stop_mp3(): #This function stops the audio
    ctypes.windll.winmm.mciSendStringW("stop mp3audio", None, 0, 0)
    ctypes.windll.winmm.mciSendStringW("close mp3audio", None, 0, 0)
    
def draw():
    global AWidth
    
    if AWidth < 100:
        fill(255) #Sets the shape infill colour to white
        circle(AsteroidX,AsteroidY,AWidth)
        AWidth = AWidth + 1
    else:
        EndGame()
    
def AsteroidNew():
    global AWidth,AsteroidX,AsteroidY,Score
    
    background(0)
    fill(255)
    AWidth = 0
    AsteroidX = random(50, 700)
    AsteroidY = random(50, 700)
    Score = Score + 1
    text("Score = ", 50, 50)
    text(Score,90,50)
    
def mouse_pressed():
    a = mouse_x - AsteroidX
    b = mouse_y - AsteroidY
    if (a ** 2) + (b ** 2) <= ((AWidth / 2) ** 2): #pythagorine theorum
        AsteroidNew()
    
def EndGame():
    global Score
    
    fill(255,0,0)
    circle(AsteroidX,AsteroidY,AWidth)
    stop_mp3()
    text("Game Over",325,350)
    Score = 0
    
def key_pressed():
    global Score
    
    if key == 'r':
        Score = 0
        AsteroidNew()
        play_mp3("BGmusic.mp3")
    