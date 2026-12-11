#Lorenzo Clarke
#203245@gscs.ca
#A20 Coloured Squares


square_blue = [] #define square colours and positions
square_green = []
square_red = []
square_y = []
square_x = []

def setup(): # set canvas size
    size(500,500)
    
def draw(): #draw squares
    
    for i in range(len(square_x)): #for each square
        fill(square_red[i],square_green[i],square_blue[i]) #fill its colour
        rect(square_x[i]-5,square_y[i]-5, 10,10) #draw it at is position

def mouse_pressed(): #add a new square
    
    square_x.append(mouse_x) #give the square the position of the moouse
    square_y.append(mouse_y)
    square_red.append(random(0)) #colours the square black
    square_green.append(random(0))
    square_blue.append(random(0))
    
def key_pressed(): #change colour of all squares
    global square_red,square_green,square_blue
    
    if key == 'c':
        
        for i in range(len(square_red)): #for every square
            square_red[i] = random(0,256) #set its colour to a random value
            square_green[i] = random(0,256)
            square_blue[i] = random(0,256)