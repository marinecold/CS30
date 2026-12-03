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
    
def AsteroidNew(): #updates the random asteroid position, the score, and resets the width of the asteroid
    global AWidth,AsteroidX,AsteroidY,Score #put the global variables here so that they can be edited
    
    background(0) #sets the background to black removing the last asteroid
    fill(255) #sets the shape infill colour to white 
    AWidth = 0 #resets the width of the asteroid to 0px
    AsteroidX = random(50, 700) #sets the new random x coordinate for the center of the asteroid
    AsteroidY = random(50, 700) #sets the new random y coordinate for the center of the asteroid
    text("Score = ", 50, 50) #displays "Score =" as a label in the top left of the screen
    text(Score,90,50) #displays the score(actual number) in the top left next to the label
    
def mouse_pressed(): #whenever the mouse is pressed, if the game has not ended it figures out if the point clicked was in the circle, if so it triggers the function to make a new asteroid
    global Score,GameEnded #put the global variable here so that it can be edited
    if GameEnded == False: #asks if the game has not ended
        MouseXdistance = mouse_x - AsteroidX #subtracts the mouse location by the location of the center of the asteroid to get the distance from the center on the x axis
        MouseYdistance = mouse_y - AsteroidY #subtracts the mouse location by the location of the center of the asteroid to get the distance from the center on the y axis
        if (MouseXdistance ** 2) + (MouseYdistance ** 2) <= ((AWidth / 2) ** 2): #uses the pythagorean theorum to get the displacement of the mouse to the center point of the asteroid and compare it to the radius of the asteroid to see if it is within the asteroid
            AsteroidNew() #spawns a new asteroid
            Score = Score + 1 #adds one to the score
            
    
def EndGame(): #this function ends the game by turning the asteroid red, stoping the music and popping up a game over screen
    global GameEnded #put the global variable here so that it can be edited
    
    fill(255,0,0) #sets the shape infill colour to red
    circle(AsteroidX,AsteroidY,AWidth) #draws a final red circle on the canvas symbolising that the asteroid has hit you
    stop_mp3() #stops the music
    text("Game Over",325,350) #adds red game over text to the middle of the screen
    text("Press 'r' to restart",325,370) #adds a red restart hint to the middle of the screen 
    GameEnded = True #sets the game to ended
    
def key_pressed(): #resets the the game on key 'r' pressed
    global Score,GameEnded #put the global variables here so that they can be edited
    
    if key == 'r': #asks if the key pressed was 'r'
        Score = 0 #resets the score
        background(0) #clears the canvas by setting it to black
        text("Score = 0", 50, 50) #adds a new score counter
        AsteroidNew() #spawns a new asteroid
        play_mp3("BGmusic.mp3") #starts playing the music
        GameEnded = False #sets the game to not be ended
    