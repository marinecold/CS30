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
    background(0)
    cost = 0
    for i in range(len(order)):
        fill(255)
        
        
        
        if order[i] == "Hand":
            cost += price[0]
            
        elif order[i] == "Foot":
            cost += price[1]

        elif order[i] == "Ear":
            cost += price[2]
            
        elif order[i] == "Button":
            cost += price[3]
            
        text(cost,100,100)
        text(order[i],200, 20 + (i * 20))
            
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
        if len(order) > 0:
            del order[-1]
        
        