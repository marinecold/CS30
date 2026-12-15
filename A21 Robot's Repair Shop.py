#Lorenzo Clarke
#203245@gscs.ca
#A21 Robot's Repair Shop

menu = ["Hand", "Foot", "Ear", "Button"]
price = [20, 15, 10, 5]
order = []

def setup():
    size(500,500)
    background(0)
    fill(255)
    
    
def draw():
    background(0)
    cost = 0
    
    for i in range(len(order)):
        
        text(order[i],300, 100 + (i * 20))
        
        if order[i] == "Hand":
            cost += price[0]
            
        elif order[i] == "Foot":
            cost += price[1]

        elif order[i] == "Ear":
            cost += price[2]
            
        elif order[i] == "Button":
            cost += price[3]
            
    
    
    text_size(25)
    text("Menu",75,50)
    text("Your Order",300,50)
    
    text_size(15)
    text("Hand: " + str(price[0]), 75, 100)
    text("Foot: " + str(price[1]), 75, 120)
    text("Ear: " + str(price[2]), 75, 140)
    text("Button: " + str(price[3]), 75, 160)
    text("Cost: $" + str(cost),400,450)
    
    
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
        
        