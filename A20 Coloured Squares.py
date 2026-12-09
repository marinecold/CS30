#Lorenzo Clarke
#203245@gscs.ca
#A20 Coloured Squares


square_blue = []
square_green = []
square_red = []
square_y = []
square_x = []

def setup():
    size(500,500)
    
def draw():
    
    for i in range(len(square_x)):
        fill(square_red[i],square_green[i],square_blue[i])
        rect(square_x[i]-5,square_y[i]-5, 10,10)

def mouse_pressed():
    
    square_x.append(mouse_x)
    square_y.append(mouse_y)
    square_red.append(random(255))
    square_green.append(random(255))
    square_blue.append(random(255))
    
def key_pressed():
    global square_red,square_green,square_blue
    
    if key == 'c':
        
        for i in range(len(square_red)):
            square_red[i] = random(255)
            square_green[i] = random(255)
            square_blue[i] = random(255)