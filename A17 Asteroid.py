#Lorenzo Clarke
#203245@gscs.ca
#Assignment 17 - Asteroid

import ctypes

AsteroidX = 0
AsteroidY = 0
AWidth = 0

def setup():
    size(700,700) #Sets the canvas size to 700x700
    background(0) #Sets the background to black
    play_mp3("BGmusic.mp3") #Plays the music
   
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
    
    circle(AsteroidX,AsteroidY,AWidth)
    AWidth = AWidth + 1
    
def AsteroidNew():
    global AWidth,AsteroidX,AsteroidY
    
    background(0)
    AWidth = 0
    AsteroidX = random(50, 700)
    AsteroidY = random(50, 700)
    
def mouse_pressed():
    a = mouse_x - AsteroidX
    b = mouse_y - AsteroidY
    if (a ** 2) + (b ** 2) <= ((AWidth / 2) ** 2): #pythagorine theorum
        AsteroidNew()
    
def EndGame():
    return
    