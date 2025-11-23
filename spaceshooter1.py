import pgzrun
import random
WIDTH = 1200
HEIGHT = 600

spaceship = Actor("spaceship")
spaceship.pos=(600,540)
alien = Actor("alien")
bullet1 = Actor("bullet")
bullet = []
enemies = []
for i in range(8):
    for j in range(4):
        enemies.append(Actor("alien"))
        enemies[-1].x=100+50*i
        enemies[-1].y=80+50*j
        
score = 0
direction=1
spaceship.dead=False
spaceship.countdown=90
def displayscore():
    screen.draw.text(str(score),(0,0))

def game_over():
    screen.draw.text("Game Over",(50,50))
def on_key_down(key):
    if spaceship.dead==False:
        if key==keys.SPACE:
            bullet.append(bullet1)
            bullet[-1].x = spaceship.x
            bullet[-1].y = spaceship.y-50


def update():
    global score, direction
    movedown=False
    if spaceship.dead==False:

        if keyboard.left:
            spaceship.x -= 10
            if spaceship.x<=0:
                spaceship.x=0
            
        if keyboard.right:
            spaceship.x += 10
            if spaceship.x>=WIDTH:
                spaceship.x=WIDTH
            
    for i in bullet[:]:
        if i.y<=0:
            bullet.remove(i)
        else:
            i.y-=10
    if len(enemies)==0:
        game_over()

    if len(enemies)>0 and (enemies[-1].x>WIDTH-80 or enemies[0].x<80):
        movedown = True
        direction=direction*-1
    for i in enemies:
        i.x+=5*direction
        if movedown==True:
            i.y+=100
        if i.y>HEIGHT:
            enemies.remove(i) 

        for j in bullet:
            if i.colliderect(j):
                score+=1
                sounds.eep.play() 
                bullet.remove(j)
                enemies.remove(i)
                if len(enemies)==0:
                    game_over()
        if i.colliderect(spaceship):
            spaceship.dead=True
    if spaceship.dead:
        spaceship.countdown-=1
    if spaceship.countdown==0:
        spaceship.dead=False
        spaceship.countdown=90

def draw():
    screen.clear() 
    for i in enemies:
        i.draw()
    for i in bullet:
        i.draw()
    if spaceship.dead==False:
        spaceship.draw()
    displayscore()
    if len(enemies)==0:
        game_over()
pgzrun.go()