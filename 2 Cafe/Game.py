import pygame, random

pygame.init()
pygame.font.init()

def checkQuit(events):
    for event in events:
        if event.type == pygame.QUIT:
            return True
    return False

def displayRect(dimensions, colour, center=False):
    location = dimensions[:]
    if center == True:
        location[0] -= location[2] // 2
        location[1] -= location[3] // 2
    return pygame.draw.rect(dis, colour, location)

def displayMessage(msg, loc, colour="black", size=25, center=False):
    comicSans = pygame.freetype.SysFont('Consolas', size)
    text_surface, rect = comicSans.render(msg, colour)

    if center:
        text_rect = text_surface.get_rect(center=loc)
        return dis.blit(text_surface, text_rect)
    else:
        text_rect = text_surface.get_rect(topleft=loc)
        return dis.blit(text_surface, text_rect)

def loadImage(imageSrc):
    return pygame.image.load("./images/" + imageSrc)

def displayImage(imageObj, loc, scale=1, center=False):
    size = imageObj.get_size()
    width = size[0] * scale
    height = size[1] * scale
    imp = pygame.transform.scale(imageObj, (width, height))
    coord = loc[:]
    if center == True:
        coord[0] -= width // 2
        coord[1] -= height // 2
    return dis.blit(imp, coord)

SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 520
dis = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Van Gogh's Cafe")
clock = pygame.time.Clock()

# Game code

backgroundB = loadImage("Background-Back.png")
backgroundF = loadImage("Background-Front.png")
customer = loadImage("customer.png")
lettuce = loadImage("Lettuce.png")
onion = loadImage("Onion.png")
tomato = loadImage("Tomato.png")
crateL = loadImage("lettuceCrate.png")
crateO = loadImage("OnionCrate.png")
crateT = loadImage("TomatoCrate.png")
waiter = loadImage("waiter.png")
end = loadImage("end.png")

# Waiter Variables

WX = 493
carry = ""

# Movement Variables

carryC = [WX, 300]  
frames = 0

# customer variables

foods = [lettuce,tomato,onion]
C1 = []
C2 = []
C3 = []
order = random.randint(1,3)
want1 = False
want2 = False
want3 = False
order1 = ""
order2 = ""
order3 = ""
wait1 = 0
wait2 = 0
wait3 = 0

game_over = False
score = 0

space_was_pressed = False

while not game_over:
    events = pygame.event.get()
    held_down = pygame.key.get_pressed()
    mouse_x, mouse_y = pygame.mouse.get_pos()
    game_over = checkQuit(events)
    dis.fill("white")
    frames += 1

    # detect space press once
    space_pressed = held_down[pygame.K_SPACE]
    space_just_pressed = space_pressed and not space_was_pressed
    space_was_pressed = space_pressed

    # calculate time
    time = 30 - (frames//30)

    # while game
    if time > 0:
        D_backgroundB = displayImage(backgroundB, [30, 0])
        D_W = displayImage(waiter, [WX, 221])
        D_backgroundF = displayImage(backgroundF, [0, 0])
        D_CL = displayImage(crateL, [54, 261])
        D_CO = displayImage(crateO, [232, 259])
        D_CT = displayImage(crateT, [143, 255])
        D_C = displayImage(customer, [377,343])
        D_C = displayImage(customer, [440,343])
        D_C = displayImage(customer, [503,343])
        displayMessage("time: " ,[680,100], "red" , size=30)
        displayMessage(str(time), [680,140], "red", size=30)
        displayMessage("score: " ,[795,110], "blue" , size=25)
        displayMessage(str(score), [795,140], "blue", size=30)

    if game_over == False:

        # randomly generate customer orders

        a = random.randint(1,45)
        if a == 1 and not want1:
            C1.append(foods[random.randint(0,2)])
            want1 = True
        b = random.randint(1,45)
        if b == 2 and not want2:
            C2.append(foods[random.randint(0,2)])
            want2 = True
        c = random.randint(1,45)
        if c == 3 and not want3:
            C3.append(foods[random.randint(0,2)])
            want3 = True

        if want1 == True:
            order1 = str(C1[0])
            displayImage(C1[0], [377,275])
        if want2 == True:
            order2 = str(C2[0])
            displayImage(C2[0], [440,275])
        if want3 == True:
            order3 = str(C3[0])
            displayImage(C3[0], [503,275])

        # displays food above waiter

        if carry == "lettuce":
            D_L = displayImage(lettuce, carryC)
        elif carry == "tomato":
            D_L = displayImage(tomato, carryC)
        elif carry == "onion":
            D_L = displayImage(onion, carryC)

        # End screen

        if time <= 0:
            carry = ""
            D_E = displayImage(end,[0,-80], scale=3)
            displayMessage("score: " ,[450,340], "red" , size=40)
            displayMessage(str(score), [450,370], "red", size=40)

        # Movement

        if held_down[pygame.K_LEFT] == True and (WX - 15) > 50:
            WX -= 5
            WX -= 5
        if held_down[pygame.K_RIGHT] == True and (WX + 15) < 500:
            WX += 5
            WX += 5

        # Allows waiter to carry food

        if space_just_pressed:
            if 50 < WX < 120:
                carry = "lettuce"
            elif 120 < WX < 190:
                carry = "tomato"
            elif 190 < WX < 260:
                carry = "onion"

        # Fulfil order

        c1_min, c1_max = 360, 410
        c2_min, c2_max = 425, 465
        c3_min, c3_max = 485, 525

        if space_just_pressed:

            # Customer 1

            if c1_min < WX < c1_max and want1 and len(C1) > 0:
                needed = C1[0]
                if (needed == lettuce and carry == "lettuce") or \
                   (needed == tomato  and carry == "tomato") or \
                   (needed == onion   and carry == "onion"):
                    carry = ""
                    C1.clear()
                    want1 = False
                    score += 1

            # Customer 2

            if c2_min < WX < c2_max and want2 and len(C2) > 0:
                needed = C2[0]
                if (needed == lettuce and carry == "lettuce") or \
                   (needed == tomato  and carry == "tomato") or \
                   (needed == onion   and carry == "onion"):
                    carry = ""
                    C2.clear()
                    want2 = False
                    score += 1

            # Customer 3

            if c3_min < WX < c3_max and want3 and len(C3) > 0:
                needed = C3[0]
                if (needed == lettuce and carry == "lettuce") or \
                   (needed == tomato  and carry == "tomato") or \
                   (needed == onion   and carry == "onion"):
                    carry = ""
                    C3.clear()
                    want3 = False
                    score += 1

    carryC = [WX, 221 - 40]

    clock.tick(30)
    pygame.display.update()

pygame.quit()