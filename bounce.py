import pygame
import random
pygame.init()
blue=pygame.Color("blue")
red=pygame.Color("red")
black=pygame.Color("black")
white=pygame.Color("white")
purple=pygame.Color("purple")
orange=pygame.Color("orange")
spritecolorchangeevent=pygame.USEREVENT+1
blackgroundchangingevent=pygame.USEREVENT+2
class sprite(pygame.sprite.Sprite):
    def __init__(self,color,width,height):
        super().__init__()
        self.image=pygame.Surface([width,height])
        self.image.fill(color)
        self.rect=self.image.get_rect()
        self.velocity=[random.choice([-1,1]),random.choice([-1,1])]
    def update(self):
        self.rect.move_ip(self.velocity)
        boundaryhit=False
        if self.rect.left==0 or self.rect.right==500:
            self.velocity[0]=-self.velocity[0]
            boundaryhit=True
        if self.rect.top==0 or self.rect.bottom==400:
            self.velocity[1]=-self.velocity[1]
            boundaryhit=True
        if boundaryhit:
            pygame.event.post(pygame.event.Event(spritecolorchangeevent))
            pygame.event.post(pygame.event.Event(blackgroundchangingevent))
    def changecolor(self):
        self.image.fill(random.choice([red,blue,purple]))
def changebackgroundcolor():
    global bgcolor
    bgcolor=random.choice([orange,white,black])
spritegroup=pygame.sprite.Group()
s1=sprite(purple,40,50)
s1.rect.x=random.randint(0,460)
s1.rect.y=random.randint(0,350)
spritegroup.add(s1)
screen=pygame.display.set_mode((500,400))
clock=pygame.time.Clock()
bgcolor=red
screen.fill(bgcolor)
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
        elif event.type==spritecolorchangeevent:
            s1.changecolor()
        elif event.type==blackgroundchangingevent:
            changebackgroundcolor()
    spritegroup.update()

    screen.fill(bgcolor)
    spritegroup.draw(screen)
    pygame.display.flip()
    clock.tick(300)
