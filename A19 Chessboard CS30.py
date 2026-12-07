#Lorenzo Clarke
#203245@gscs.ca
#A19 Chessboard

rows = 6

def setup():
    size(300,300)
    background(125)
    no_stroke()

def draw():
    
    background(125)
    fill(255)
    rect(0,0,rows * 20, rows * 20)
    fill(0)
    
    for i in range(0, rows, 1):
        
        y = i * 20
        
        for j in range(0, 16, 2):
        
            rect((i - j) * 20, y, 20, 20)
            rect( y,  (i - j) * 20,   20, 20)

def key_pressed():
    global rows
    
    if key == '-':
        if rows > 2:
            rows = rows - 1
        
    if key == '+':
        if rows < 15:
            rows = rows + 1