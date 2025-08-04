from pygame import *
from random import *
font.init()
init()
width,height=1000,600
screen=display.set_mode((width,height))
RED=(255,0,0)
GREY=(127,127,127)
BLACK=(0,0,0)
BLUE=(0,0,255)
GREEN=(0,255,0)
YELLOW=(255,255,0)

display.set_caption("A Day at the Carnival")#sets window name


soundGun=mixer.Sound('gun.mp3')
soundClick=mixer.Sound('select.mp3')#clicking sound effect

background=image.load("Images\\titlescreen.jpg")#background for title screen
titleBack=image.load("Images\\title back.png")#background for title
button=image.load("Images\\button.png")#image for buttons

running=True

fontC40=font.SysFont("Comicsansms",40)#comicssansms font variable
play=fontC40.render("PLAY",True,BLACK)#variable for word PLAY
info=fontC40.render("INFO",True,BLACK)#variable for word INFO
title1=fontC40.render("A DAY AT THE",True,(255,255,255))#variable for firt part of title
title2=fontC40.render("CARNIVAL",True,(255,255,255))#variable for second part of title

buttonPlay=Rect(450,280,120,60)#rect for play button
buttonInfo=Rect(450,360,120,60)#rect for info button

myclock=time.Clock()

cheer=[]#cheerinf animation list
clap=[]#clapping animtion list
for i in range(0,8):
    clap.append(image.load("clap\\tile00"+str(i)+".png"))#appending clapping sprites to list
    cheer.append(image.load("cheer\\tile00"+str(i)+".png"))#appending cheering sprites to list

def menu(action):
    mixer.music.load('West CoastI.mp3')#loading menu music
    mixer.music.play(-1,0.0)#playing menu music
    frame=0#frame for clapping and cheering animation
    while action=="menu":
        for evnt in event.get():
            if evnt.type==QUIT:
                action="end"
        screen.blit(background,(0,0))#blit menu background
        mx,my=mouse.get_pos()
        mb=mouse.get_pressed()
        screen.blit(button,buttonPlay)#blitting play button pic
        screen.blit(button,buttonInfo)#blitting info button pic
        screen.blit(fontC40.render("PLAY",True,(255,255,255)),(455,280))#blitting play word on button
        screen.blit(fontC40.render("INFO",True,(255,255,255)),(455,360))#blitting info word on button
        screen.blit(titleBack,(250,50))#blits background for title
        screen.blit(title1,(340,125))#blits first part of title
        screen.blit(title2,(390,170))#blits second part of title
        screen.blit(clap[int(frame)],(160,100))#blits clapping animation
        screen.blit(cheer[int(frame)],(720,100))#blits cheering animation
        frame+=0.1#frame for animations goes up by 0.1
        if frame>7:#if the frame gets to end of animation lists it will restart
            frame=0#frames will restart
        if buttonPlay.collidepoint(mx,my):#if the mouse hovers over play button it will outline yellow
            draw.rect(screen,YELLOW,buttonPlay,3)
           
        if buttonInfo.collidepoint(mx,my):#if the mouse hovers over info button it will outline yellow
            draw.rect(screen,YELLOW,buttonInfo,3)
            
        if mb[0]==1:
            if buttonPlay.collidepoint(mx,my):#if they click on play
                soundClick.play()#plays clicking sound effect
                mixer.music.stop()#stops menu music
                action=play("play")#will do play function
            if buttonInfo.collidepoint(mx,my):#if they click on info
                soundClick.play()#clicking sound effect will play
                mixer.music.stop()#menu music stops
                actio=info("info")#will do info function
        myclock.tick(60)
        display.flip()
                
def play(action):
    mixer.music.load('music.mp3')#will load game music
    mixer.music.play(-1,0.0)#willplay game music
    pics=[image.load("Images/duck right.png"),image.load("Images/duck left.png"),image.load("Images//Daco.png"),image.load("Images//gun.png"),image.load("Images//background.png.jpg")]
    #pics is a list of images 
    gx=300#guns begining x coord
    x=0#ducks beggining x coord
    timer=1800#timer for each level
    duckRect=Rect(x,100,96,96)#Rect for duck
    duckSpeed=5#ducks beggining speed
    powerUps=[image.load("Images//clock.png"),image.load("Images//gun2.png")]#list of power up images
    vB=60#velocity for bullet(timer for shots)
    gunRect=Rect(gx,500,100,100)#Rect for bullet
    pT=randint(300,1440)#powerup timer
    bullets=[]#empty list for bullets
    pL=randint(100,850)#power up location
    myclock=time.Clock()
    aim=250#number of points to pass level
    level=1#level number
    power=randint(0,1)#power up picker
    score=0#score
    hits=[]#list for if bullet hits duck
    dg=0#double gun timer
    dAttack=[]#list for duck attacks
    fontC=font.SysFont("Comicsansms",50)#font variable
    sT=0#score timer(to display +50)
    
    win=fontC.render("LEVEL COMPLETED",True,GREEN)#word win with fontC
    fail=fontC.render("LEVEL FAILED",True,RED)#word fail witn fontC

    gun2Rect=Rect(0,0,0,0)#rect for second gun(all zeroes unless dg>0
    
    while action=="play":
        for evnt in event.get():
            if evnt.type==QUIT:
                mixer.music.stop()#will stop game music if they click the x button
                mixer.music.load('West CoastI.mp3')#will load menu music
                mixer.music.play(-1,0.0)#will play menu music
                mouse.set_visible(True)#maeks mouse visible
                return "menu"#will return menu as the action

        
        
        scoreWord=fontC.render(str(score),True,RED)#will change word wiht score
        levelWord=fontC.render(str(level),True,RED)#will change word with level
        timerWord=fontC.render(str(round(timer/60,1)),True,RED)#will change word with time
        aimWord=fontC.render(str(aim),True,RED)#will change word aim with time(per level)
    
        mx,my=mouse.get_pos()
        mb=mouse.get_pressed()
    
        def duckMove(duck,speed):
            duck.left+=speed#duck movement is only left and right
            
        def drawScene(duck,speed,gun,pic,bull,v,t):
            screen.blit(pic[4],(0,0))#draws background
            draw.rect(screen,(150,150,150),(150,550,700,10))#draws rect which gun can move along
            screen.blit(pic[0],duck)#will blit image of duck facing right   
            screen.blit(pic[3],gun)#will blit image of gun in gunRect
            for b in bull:
                brect=Rect(b[0],b[1],25,25)#will make a rect for each bullet
                screen.blit(pic[2],brect)#will blit each bullet
            draw.rect(screen,BLACK,(10,10,150,50),3)#score box
            screen.blit(scoreWord,(15,-1))#will blit scoreWord in score box
            draw.rect(screen,BLACK,(160,10,110,50),3)#timer box
            screen.blit(timerWord,(160,-1))#blits timerWord in timer box
            draw.rect(screen,BLACK,(270,10,100,50),3)#level box
            screen.blit(levelWord,(270,-1))#blits levelWord in level box
            draw.rect(screen,BLACK,(370,10,150,50),3)#aim(goal) box
            screen.blit(aimWord,(370,-1))#blits aimWord in aim box
            if powerUp(t,pT)==True:#if there is a power up
                    screen.blit(powerUps[power],(pL,100))#it will blit corresponding power up
            if dg>0:#if double gun time is greater than zero
                screen.blit(pics[3],gun2Rect)#will blit second gun
            for d in dAttack:#for duck attacks
                draw.circle(screen,(84,43,13),(d[0]+d[2]/2,d[1]+d[3]/2),10)
                #will draw brown circle where attack goes
            if sT>timer>sT-60:
                screen.blit(fontC.render("+50",True,RED),(700,10))#will blit +50 for 1 second
         
        def gunMoveShoot(gun,bull,v):
            keys=key.get_pressed()#will get if keys are pressed and which one they are
            if keys[K_a] and gun.left>100:#if user clicks a and the gun's x coord is after 100
                gun.right-=10#it wll move left
            if keys[K_d] and gun.right<900:#if user clicks d and the guns right x coord is beofre 900
                gun.right+=10#the gun will move right
            if mb[0]==1 and v==60:#if the user clicks and bullet timer is 60
                if level==1 and timer>1740:#so bullet does not shoot when you click play
                    bullets=[]
                else:
                    soundGun.play()#plays gun firing sound effect
                    bull.append([gun[0]+30,480,0,6])#will append a bullet to bullet list
                    return True#returns true
            
        def bulletMove(bull):
            for b in bull:#for each bullet
                b[1]-=b[3]#bullet will move up by the number in bullet position 3
                if b[1]<50:#if the bullet goes up to below 50 y coord
                    bull.remove(b)#the bullet will be deleted
                
        def checkHit(bull,duck,hit):
            for b in bull:#for each bullet
                brect=Rect(b[0],b[1],25,25)#a rect will be made for each bullet
                if brect.colliderect(duck):#if the bullet rect collides with the ducks rect
                    bull.remove(b)#the bullet will be removed
                    hit.append("hit")#hit will be appended to hit list
                    if len(bull)>0:#if the bullet lsit still has a bullet
                        bull.remove(bull[0])#delete the bullet
                        #if there is double gun will get rid of other gun

                        
        def winLose(t,points,goal):  
            if t<=0 and aim>points:#if they run out of time and dont have required amount of points
        
                return False#it will return false
            
            elif points>=aim:#if they have required number points
                screen.fill(BLACK)#fills background black
                screen.blit(win,(250,300))#blits level completed
                display.update()#will update display to see message
                time.wait(1000)#will show for few seconds
                return True#returns true

        
        def powerUp(t,p):
            if p>t>p-420:#if timer is less than power up timer and bigger than power up timer -300(5 sec)
                return True#returns true
            
        def block(lvl,bull):
            s=1000//lvl#space variable 
            blocks=[]#list for blocks
            if lvl>1:#if level is bigger than one
                for i in range(1,lvl):#will go from one to level-1
                    blocks.append(Rect(s*i-50,200,s//4,20))#will append a block for each loop
                for block in blocks:#for each block
                    draw.rect(screen,RED,block)#will draw the rect
                    for b in bull:#for each bullet
                        brect=Rect(b[0],b[1],25,25)#will make a bullet rect
                        if brect.colliderect(block):#if the bullet collides with the block
                            bull.remove(b)#bullet will be rmoved
                    for d in dAttack:#for each duck attack
                        if d.colliderect(block):#if the bullet collides with the block
                            dAttack.remove(d)#the duck attack will be removed
                            
        def powerUpCheck(l,bull):
            if powerUp(timer,pT)==True:#if the power up time is true(if there currently is a powerup to be picked up
                pRect=Rect(l,100,50,50)#a hit box will be made for the power up
                for b in bull:#for each bullet
                    brect=Rect(b[0],b[1],25,25)#a hit box will be made
                    if brect.colliderect(pRect):#if the bullet collides with the power up
                        bull.remove(b)#bullet will be removed
                        if len(bull)>0:#same as above extra bullet will be removed
                            bull.remove(bull[0])
                        return True#will eturn true

        def duckAttack(t,d,lvl):
            if lvl>6:#if the level is above 6
                if t%90==0:#if the timer is a multiple of 90
                    d.append(Rect(duckRect[0]+30,150,6,3))#it will append a rect to duckAttack
            for a in d:#for each duck attack
                a[1]+=a[3]#it will move downwards
                if len(d)>1:
                    d.remove(d[1])#removes extra circle
                if a[1]>550:#if the attack gets to 550 y coord it will be removed
                    d.remove(a)
                elif a.colliderect(gunRect):#if it collides with the gun
                    d.remove(a)#it will be removed
                    return False#the funciton returns false
                elif dg>0:#if the double gun power up is in effect
                    if a.colliderect(gun2Rect):#if it collides with the second gun
                        d.remove(a)#the attack will be removed
                        return False#the function returns false

#this section i chose not to include but I wanted you to see that I'm able to do it:
#the following code makes the mouse cursor dissapear once the game begins and if they want to see it they hold s
#to use following code also make the call function at the bottom uncommented                   
##        def mouseShow():
##            keys=key.get_pressed()
##            if keys[K_s]:
##                mouse.set_visible(True)#makes mouse visible
##            else:
##                mouse.set_visible(False)#makes mouse invisible
                    
            
        if powerUpCheck(pL,bullets)==True:#if bullet hits power up
            pT=0#power up timer is equal to 0(so it does not display power up anymore)
            if power==0:#if its first power up
                if level>6:#if they are in a higher level
                    timer+=600#added 10 seconds
                else:
                    timer+=300#5 seconds are added to time
            if power==1:#if its second power up
                dg=timer#double gun timer starts
 
              
        
        if winLose(timer,score,aim)==True:#if they win the level
            level+=1#level goes up
            if level>4 and level<7:#if level is beiiger than 4
                duckSpeed=duckSpeed+2#duck speed will start going up
            drawScene(duckRect,duckSpeed,gunRect,pics,bullets,vB,timer)#redraw scene
            timer=1800#timer resets
            duckRect[0]=0#duck starts from 0
            aim+=250#goal of level goes up
            pT=randint(300,1680)#power up timer repicks
            pL=randint(100,900)#power up location repicks
            power=randint(0,1)#power up chooser repicks
            dg=0#double gun timer resets to 0
            sT=0#resets score show timer to zero
            #check if dg needs to be reset to 0
            
        if winLose(timer,score,aim)==False or duckAttack(timer,dAttack,level)==False:
            #if they fail level or get hit by duck attack
            timer=0#timer goes to 0
            mouse.set_visible(True)
            screen.fill(BLACK)#screen background is black
            screen.blit(fail,(350,250))#will blit level fail
            mixer.music.stop()#stops music
            exitRect=Rect(450,500,120,60)#rect for menu button
            screen.blit(button,exitRect)#blits button picture
            screen.blit(fontC40.render("Menu",True,(255,255,255)),(460,500))#blits menu word on button
            display.update()#updates display
            if exitRect.collidepoint(mx,my):#if they hover over menu button
                draw.rect(screen,YELLOW,exitRect,3)#shows outline
                if mb[0]==1:#if they click while over it
                    soundClick.play()#plays clicking sound effect
                    mixer.music.load('West CoastI.mp3')#loads menu music
                    mixer.music.play(-1,0.0)#plays menu music
                    return "menu"#returns to menu
           
            
        if len(hits)>0:#if the duck is hit
            duckRect[0]=randint(-1000,-100)#randomly picks x coord for duck(so it doesnt always start from same spot)
            hits=[]#hits goes back to none
            score+=50#score goes up
            sT=timer#set score word timer to the same as game timer
        
        if len(hits)==0 and timer<sT-60:#when it should not display anything
            sT=0#sT goes bakc to 0(so it does not mess anything up)
            
        if vB<60:#if bullet timer is less than 60
            vB+=1#it will go up by one

        if duckRect.left>width:#if duck gets to end of screen
            duckRect[0]=randint(-1000,-100)#it will appear somewhere on left side behind screen

        
        if gunMoveShoot(gunRect,bullets,vB)==True:#if the gun shoots
            vB=0#vB goes to zero

        if timer==1800:#if the timer is 30s
            lvl=fontC.render("LEVEL  "+str(level),True,BLUE)#lvl word
            screen.fill(BLACK)#fills screen
            screen.blit(lvl,(400,250))#it will blit lvl
            display.update()#it will updat screen
            time.wait(1000)#it will wait 


        
        if dg>0:#if double gun power up in effect
            dg-=1#dg will go down by one
            gun2Rect=Rect(gunRect[0]+50,500,100,100)#rect for second gun
            if len(bullets)>0 and vB==0:#if the first gun shoots
                bullets.append([gunRect[0]+80,480,0,6])#the second will also shoot
                #the reason for this is when first gun shoots vB goes to 0 and so function for shooting will not work for second gun
              
        
        
        timer-=1#timer goes down by one

         
        if timer>0:#if the level is running it calls above functions
            duckAttack(timer,dAttack,level)
            powerUpCheck(pL,bullets)
            powerUp(timer,pT)
            winLose(timer,score,aim)
            duckMove(duckRect,duckSpeed)
            gunMoveShoot(gunRect,bullets,vB)
            bulletMove(bullets)
            checkHit(bullets,duckRect,hits)
            drawScene(duckRect,duckSpeed,gunRect,pics,bullets,vB,timer)
            block(level,bullets)
##            mouseShow()
        
        myclock.tick(60)
        display.flip()        
            
    
        
def info(action):
    mixer.music.load('Fight Theme.mp3')#loads info music
    mixer.music.play(-1,0.0)#plays info music
    while action=="info":
        for evnt in event.get():
            if evnt.type==QUIT:
                mixer.music.stop()#stops info music
                mixer.music.load('West CoastI.mp3')#loads menu music
                mixer.music.play(-1,0.0)#plays menu music
                return "menu"#returns to menu

        mx,my=mouse.get_pos()
        mb=mouse.get_pressed()
        
        info=image.load("Images\\info.jpg.png")#loads picture of info
        screen.blit(info,(0,0))#blits picture of info
        menuRect=Rect(690,40,120,60)#rect for menu button
        screen.blit(button,menuRect)#blits button picture
        screen.blit(fontC40.render("Menu",True,(255,255,255)),(700,40))#blits menu word on button
        if menuRect.collidepoint((mx,my)):#if mouse over button
            draw.rect(screen,YELLOW,menuRect,3)#shows yellow rect around the button
            if mb[0]==1:#if they click
                mixer.music.stop()#stops info music
                mixer.music.load('West CoastI.mp3')#loads menu music
                mixer.music.play(-1,0.0)#plays menu music
                return "menu"#returns to menu
        myclock.tick(60)
        display.flip()

#main game loop
menu("menu")#calls menu function
                       
mx,my=mouse.get_pos()
mb=mouse.get_pressed()

    
    
            
quit()

