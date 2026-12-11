#Lorenzo Clarke
#203245@gscs.ca
#A21 Robot's Repair Shop

menu = ["Hand", "Foot", "Ear", "Button"]
price = [20, 15, 10, 5]
order = []

def setup():
    size(500,500)
    background(0)
    
def draw():
    for i in range(len(order)):
        background(0)
        text(order[i],200, 20 + (i * 10))

def key_pressed():
    global order
    
    if key == 'h':
        order.append("Hand")
        
        
    if key == 'f':
        order.append("Foot")
        
            
    if key == 'e':
        order.append("Ear")
        
        
    if key == 'b':
        order.append("Button")
        
        
    if key == 'u':
        del order[len(order)-1]
        
        