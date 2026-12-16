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
    
    
def draw(): #draws the text on the screen and calculates the cost of the order
    background(0)
    cost = 0
    
    for i in range(len(order)):
        
        text(order[i],300, 100 + (i * 20)) #display each item in the
        
        for j in range(len(menu)): #find the price for each item in the order and add it to the cost
        
            if order[i] == menu[j]:
                cost += price[j]
    
    
    text_size(25) #draws the headers for the menu and the order
    text("Menu",75,50)
    text("Your Order",300,50)
    
    text_size(15) #draws all of the menu items with pricing under the menu header + the cost of all items on the order together
    text("Hand: " + str(price[0]), 75, 100)
    text("Foot: " + str(price[1]), 75, 120)
    text("Ear: " + str(price[2]), 75, 140)
    text("Button: " + str(price[3]), 75, 160)
    text("Cost: $" + str(cost),400,450)
    
    
def key_pressed(): #adds a body part based on what key you press, deletes the last body part from your order if you press 'u'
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
        
        