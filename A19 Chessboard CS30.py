#Lorenzo Clarke
#203245@gscs.ca
#A19 Chessboard

rows = 6 #define global variable for the numbver of rows(& columns)

def setup(): #when the program begins the window size is set to 300x300 pixels with a light gray background, shape outlines are also removed
    
    size(300,300)
    background(125)
    no_stroke()

def draw(): #every frame the chessboard is redrawn to the acurate size
    
    background(125) #reset the last frame
    
    fill(255)
    rect(0,0,rows * 20, rows * 20) #creates a white background for the chessboard where each square = 20x20px
    
    fill(0)
    
    for i in range(0, rows, 1): #runs for every row/column that there is
        
        outer_coordinate = i * 20 #outer_coordinate = the outer most pixel coordinate for any given square in the x or y plane
        
        for j in range(0, rows, 2):#runs for every other row/column there is(because it only draws black squares)
        
            rect((i - j) * 20, outer_coordinate, 20, 20) #draws a black rectangle along the y grid boundary (bottom side)
            rect( outer_coordinate,  (i - j) * 20,   20, 20) #draws a black rectangle along the x grid boundary (rigth side)

def key_pressed(): #if the user presses '-' or '+' it adds or subtracts from the number of rows if between 2-15
    global rows
    
    if key == '-':
        if rows > 2:
            rows = rows - 1
        
    if key == '+':
        if rows < 15:
            rows = rows + 1