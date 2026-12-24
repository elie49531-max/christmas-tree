import math, random, pygame

# Winter Glow: colorful Christmas tree with snow, ornaments and lights.
# Install: python -m pip install pygame
# Run: python christmas.py

pygame.init()
W, H = 900, 700
screen = pygame.display.set_mode((W, H))
pygame.display.set_caption("Merry Christmas - Winter Glow")
clock = pygame.time.Clock()
SNOW = [[random.randrange(W), random.randrange(H), random.uniform(1, 2.5)] for _ in range(160)]
PALETTE = [(255, 53, 93), (255, 211, 78), (82, 216, 255), (255, 124, 232), (255, 243, 196)]

def glow(x, y, radius, color):
    layer = pygame.Surface((radius*4, radius*4), pygame.SRCALPHA)
    center = radius*2
    for r in range(radius*2, 0, -4):
        alpha = int(65 * (1-r/(radius*2)))
        pygame.draw.circle(layer, (*color, alpha), (center, center), r)
    screen.blit(layer, (int(x-center), int(y-center)), special_flags=pygame.BLEND_RGBA_ADD)

def draw_star(x, y):
    pts=[]
    for i in range(10):
        a=-math.pi/2+i*math.pi/5
        r=26 if i%2==0 else 11
        pts.append((x+math.cos(a)*r, y+math.sin(a)*r))
    pygame.draw.polygon(screen, (255, 210, 95), pts)
    pygame.draw.polygon(screen, (255, 247, 198), pts, 2)

def main():
    cx, top, bottom, half = W//2, 112, 565, 185
    ornaments=[]
    for i in range(62):
        p=random.uniform(.15,.94)
        y=top+30+p*(bottom-top-35)
        x=random.uniform(cx-half*p*.88, cx+half*p*.88)
        col=random.choice([(190,25,55),(235,177,55),(25,105,190),(205,75,155)])
        ornaments.append((x,y,col,random.randint(3,6),random.random()*6.28))
    running=True
    start=pygame.time.get_ticks()
    while running:
        clock.tick(60)
        elapsed=(pygame.time.get_ticks()-start)/1000
        for e in pygame.event.get():
            if e.type==pygame.QUIT or (e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE):
                running=False
        screen.fill((3,7,19))
        # Night sky
        for i in range(90):
            x=(i*157)%W; y=(i*83)%440
            v=int(100+100*abs(math.sin(elapsed+i)))
            pygame.draw.circle(screen,(v,v,v),(x,y),1)
        # Tree layers, shaped like overlapping pine boughs
        for tier in range(9):
            y0=top+tier*(bottom-top)/9
            y1=top+(tier+1)*(bottom-top)/9+18
            width=half*(y1-top)/(bottom-top)
            points=[(cx,y0),(cx-width,y1),(cx+width,y1)]
            shade=75+tier*5
            pygame.draw.polygon(screen,(5,shade,37),points)
            pygame.draw.lines(screen,(35,165,78),True,points,2)
            # fine pine-needle strokes
            for _ in range(110):
                yy=random.uniform(y0+5,y1)
                spread=width*(yy-y0)/max(1,y1-y0)
                side=random.choice((-1,1))
                xx=cx+side*random.uniform(0,spread)
                col=random.choice([(45,150,70),(55,180,85),(5,65,35)])
                pygame.draw.line(screen,col,(xx,yy),(xx+side*5,yy-3),1)
        # Warm winding light strand
        for i in range(190):
            p=i/189
            y=top+28+p*(bottom-top-35)
            x=cx+math.sin(p*math.pi*13+elapsed*.3)*half*p*.86
            pygame.draw.circle(screen,(255,224,150),(int(x),int(y)),2)
        # Glossy ornaments and twinkling lights
        for x,y,col,r,phase in ornaments:
            pulse=.6+.4*math.sin(elapsed*3+phase)
            glow(x,y,10,col)
            pygame.draw.circle(screen,col,(int(x),int(y)),r)
            pygame.draw.circle(screen,(255,255,235),(int(x-1),int(y-1)),max(1,r//3))
        # Trunk
        pygame.draw.rect(screen,(105,65,39),(cx-13,bottom-2,26,40))
        glow(cx,top-17,42,(255,200,75))
        draw_star(cx,top-17)
        # Glowing snow-covered ground and reflection
        glow(cx,bottom+22,210,(40,180,130))
        glow(cx-90,bottom+18,50,(255,205,90))
        glow(cx+90,bottom+18,50,(255,190,65))
        pygame.draw.ellipse(screen,(35,80,75),(cx-245,bottom+8,490,38))
        for i in range(38):
            yy=bottom+40+i*2
            ww=random.randint(8,90)
            xx=random.randint(cx-ww,cx+ww)
            pygame.draw.line(screen,(65,145,115),(xx,yy),(xx+random.randint(-15,15),yy),1)
        # Falling snow
        for flake in SNOW:
            x,y,r=flake
            pygame.draw.circle(screen,(240,246,255),(int(x),int(y)),max(1,int(r)))
            flake[1]+=r
            flake[0]+=math.sin(elapsed+x)*.3
            if flake[1]>H:
                flake[1]=-4; flake[0]=random.randrange(W)
        # Bottom greeting
        title=pygame.font.SysFont("georgia",19).render(
            "May your days be filled with love, joy, and endless blessings.",
            True,(255,231,190))
        sub=pygame.font.SysFont("arial",12).render(
            "WISHING YOU A MAGICAL CHRISTMAS",True,(224,225,225))
        screen.blit(title,(cx-title.get_width()//2,635))
        screen.blit(sub,(cx-sub.get_width()//2,660))
        pygame.display.flip()
    pygame.quit()

if __name__=="__main__":
    main()
