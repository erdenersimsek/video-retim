from math import sin, cos, atan2, hypot, sqrt, pi
from drawing import INK, CREAM, pulse, ease, mix

SKIN='#ffb46f'
SHADE='#d96948'
LIGHT='#ffdc90'
HAIR='#402337'
HAIR2='#713341'
GREY='#a49aa1'
WHITE='#ffefd2'
TEAL='#11bea9'
DTEAL='#14647a'
ORANGE='#fa6528'

def mouth(p,pose,smile):
    if pose=='rest':
        p.path(None,3.6,(-11,1),(-7,-2+7*smile,5,-2+7*smile,11,1-4*smile))
        return
    w,h={'a':(15,11),'e':(17,7),'i':(14,5),'o':(9,11),'u':(7,7),'f':(11,4)}[pose]
    q=p.at(0,0,k=w/15)
    h=h*15/w
    q.path('#541c34',3.6,(-15,-1),(-15,-h*1.32,13,-h*1.32,15,-2),
           (16,h*1.42,-13,h*1.47,-15,-1))
    if pose in 'aeif':
        q.path(WHITE,0,(-13,-1),(-11,-h*1.08,12,-h*1.07,13,-1),(7,2,-9,2,-13,-1))
    if pose in 'aou':
        q.path('#fa7263',0,(-10,h*.57),(-6,h*.17,6,h*.13,11,h*.54),
               (7,h*1.14,-6,h*1.14,-10,h*.57))

def eyes(p,old,blink,gaze,brow,shock):
    for i,x in enumerate([0,42]):
        y=-14 if old else -10
        ry=(24 if old else 28)+shock*3
        rx=23 if i==0 else 21
        if blink<.81:
            h=ry*(1-.88*blink)
            p.oval(x,y,rx,h,'#fff9df',3.4)
            u,v=gaze[:2]
            if old:
                u,v=mix((u,v),((-7 if i else 10),10),gaze[2])
            if i:
                u=min(u,7)
            r=(10-2.7*shock)*(1-.68*blink)
            px=x+u
            py=y+v*(1-blink)
            p.oval(px,py,r,r*1.25,INK)
            p.oval(px-2,py-4,r*.32,r*.34,'white')
            if blink>.12:
                p.line(INK,3,(x-rx*.6,y-h*.7),(x+rx*.6,y-h*.7))
        else:
            p.path(None,4,(x-17,y),(x-6,y+5,x+10,y+4,x+17,y-1))
        d=(17*brow if not i else 2*brow)+shock*8
        q=p.at(x,y-ry-5-d,(-1 if i else 1)*(.18-.48*brow if old else -.29+brow*.43))
        q.path('#625264' if old else HAIR,3,(-18,1),(-14,-9,3,-12,16,-6),
               (20,-4,18,3,14,3),(1,0,-9,-1,-18,4))

def usta_head(p,pose,blink,gaze,brow,shock,drop):
    # Silver pompadour, temples and sideburns
    p.path(GREY,5,(-63,24),(-95,-7,-84,-58,-55,-72),(-72,-79,-68,-92,-63,-100),
           (-37,-81,-16,-118,18,-98),(43,-111,83,-80,61,-54),(71,-40,61,-23,55,-12))
    p.path(WHITE,0,(-69,-46),(-62,-74,-22,-72,-6,-94),(-5,-82,-15,-79,-25,-74),
           (13,-84,38,-108,58,-76),(40,-78,7,-52,-34,-58))
    p.path(SKIN,5,(-51,-24),(-40,-87,46,-78,56,-44),(65,-30,60,-3,69,14),
           (87,52,52,81,16,77),(-28,79,-56,56,-55,21))
    p.path(SHADE,0,(-52,17),(-41,17),(-31,59,10,76,55,59),(26,88,-49,73,-52,17))
    p.path(GREY,4,(-71,-32),(-65,-52,-44,-60,-21,-58),(-44,-43,-31,-28,-40,10),(-59,16))
    p.path(None,3,(-71,-29),(-69,-40,-60,-46,-52,-48),edge=WHITE)
    ear(p)
    for x,y in [(-25,46),(-15,51),(-7,55),(0,63),(10,65),(22,66),(34,65),(46,61),(56,55)]:
        p.line('#974e41',1.7,(x,y),(x+2,y-3))
    eyes(p,True,blink,gaze,brow,shock)
    mouth(p.at(28,47),pose,0)
    # Two curled halves leave a clear lip area
    for x,k in [(29,-1),(30,1)]:
        q=p.at(x,12,k=1 if k<0 else .81,flip=k)
        q.path('#c5b7b4',3.5,(0,3),(34,-11,34,19,55,10),(52,31,27,34,4,22),(-3,17,-3,10,0,3))
        q.path(WHITE,0,(1,6),(25,-7,35,20,50,14),(36,27,23,14,10,18),(6,15))
    p.oval(34,9,24,16,'#ed7852',3.6)
    p.oval(32,5,16,8,'#ff9c63')
    p.oval(25,3,5,2.4,LIGHT)
    if drop:
        q=p.at(42,-3,k=drop)
        q.path('#732332',2,(0,-9),(-6,-8,-13,1,-7,10),(-5,16,3,14,3,10),(5,3,13,8,10,0),(7,-7,4,-10,0,-9))
        q.oval(-3,-4,3,2,'#ffb25c')

def ear(p):
    p.oval(-56,8,20,22,SKIN,4)
    p.path(None,4,(-64,10),(-65,-1,-50,-2,-50,12),(-56,13),edge=SHADE)

def efe_head(p,pose,blink,gaze,brow,smile):
    p.oval(-10,-25,70,77,HAIR,5)
    p.path(SKIN,5,(-53,-28),(-47,-80,49,-76,57,-43),(64,-24,58,-6,65,19),
           (75,57,42,76,6,74),(-37,70,-48,49,-52,10))
    p.path(SHADE,0,(-50,16),(-35,14),(-28,51,9,77,50,56),(12,91,-44,59,-50,16))
    pencil=p.at(-60,-13,-.29)
    pencil.box(-4,-35,4,32,'#ffca3d',2,2)
    pencil.box(-4,-36,4,-26,'#ff7250',2,2)
    ear(p)
    # Distinct curls, with a copper rim light
    for x,y,r in [(-64,-35,23),(-63,-62,27),(-43,-83,28),(-10,-93,30),(24,-90,28),(53,-73,26),(68,-55,16),(-30,-59,20),(4,-68,19)]:
        p.oval(x,y,r,r,HAIR,4)
        p.path(None,4,(x-r*.66,y-r*.27),(x-r*.5,y-r*.83,x+r*.36,y-r*.91,x+r*.59,y-r*.38),edge=HAIR2)
    p.path(None,3,(-30,-103),(-24,-116,-6,-118,2,-111),edge='#b95843')
    p.path(None,3,(48,-93),(61,-95,74,-84,74,-74),edge='#b95843')
    eyes(p,False,blink,gaze,brow,0)
    p.oval(33,14,13,9,'#f7814a',3)
    p.oval(36,11,4,2,LIGHT)
    for x,y in [(-19,22),(-9,20),(-14,27),(52,23),(58,19),(57,28)]:
        p.oval(x,y,2,2,'#b55336')
    mouth(p.at(23,40,-.06,1.21),pose,smile)
    p.path(None,2,(17,56),(22,59,24,59,29,56),edge=SHADE)

def body(p,old,dy):
    shirt,shade=('#38486a','#272944') if old else ('#ffbb39','#df632d')
    cloth,fold=(ORANGE,'#bb3c28') if old else (TEAL,DTEAL)
    for sign in (-1,1):
        q=p.at(0,0,flip=sign)
        q.path('#34405d' if old else DTEAL,5,(0,552),(53,550),(64,693),(10,693))
        q.path('#495576' if old else '#1c9f9b',0,(30,565),(50,565),(57,684),(36,684))
        q.box(7,672,67,693,shade,5,4)
        q.path('#743947',5,(9,692),(58,692),(78,689,85,707,79,717),(10,717))
        q.box(6,711,84,722,INK,5)
        q.line('#d67847',4,(52,698),(66,699))
    y=(445 if old else 384)+dy
    p.box(-19,y-67,24,y+24,SHADE,14,5)
    p.path(shirt,5,(-60,y+48),(-67,y-12,-35,y,-23,y-5),(-12,y+12,12,y+12,24,y-5),
           (62,y-1,68,y+21,62,y+67),(60,562),(-58,562))
    p.path(cloth,5,(-51,y+47),(-37,y-1),(-22,y+1),(-26,y+44),(28,y+44),(25,y+2),
           (40,y-1),(52,y+46),(69,538),(68,606 if old else 562),
           (35,620 if old else 569,-41,618 if old else 573,-68,604 if old else 560),(-63,535))
    p.path(fold,0,(-48,y+49),(-33,y+49),(-58,565,-25,560,-17,608 if old else 565),
           (-65,601 if old else 558),(-60,536))
    p.box(-23,y+63,28,y+97,fold,6,2)
    p.line('#ffdc74',2,(-17,y+69),(22,y+69))
    for x in (-37,40):
        p.oval(x,y+45,6,6,'#ffdc74',2.5)
    return y

def arm(p,shoulder,wrist,old,side,mode='fist',rot=0,elbow=None):
    # Two-link IK. Bend the elbow outward, allow a little cartoon stretch.
    x,y=shoulder
    dx,dy=wrist[0]-x,wrist[1]-y
    length=max(1,hypot(dx,dy))
    bend=min(48,sqrt(max(0,(62 if old else 78)**2-(length*.5)**2)))
    ex,ey=x+dx*.5+side*dy/length*bend,y+dy*.5-side*dx/length*bend
    if elbow is not None:
        ex,ey=elbow
    shirt,shade=('#39486a','#262945') if old else ('#ffb536','#de622c')
    for a,b in [((x,y),(ex,ey)),((ex,ey),wrist)]:
        L=hypot(b[0]-a[0],b[1]-a[1])
        q=p.at(*a,atan2(b[1]-a[1],b[0]-a[0]))
        upper=a==(x,y)
        r=20 if upper else 15
        q.line(INK,2*r+8,(0,0),(L,0))
        q.line(shirt if upper else SKIN,2*r,(0,0),(L,0))
        q.line(shade if upper else SHADE,7,(1,r-5),(L,r-5))
        if upper:
            q.box(L-17,-21,L-2,21,shade,4,3)
    hand(p.at(*wrist,rot),mode)

def hand(q,mode):
    if mode=='hide':
        return
    if mode=='press':
        q.path(SKIN,4,(-16,1),(-16,-23,11,-22,22,-12),(33,-8,37,9,30,13),
               (24,16),(1,16),(-12,12,-14,9,-16,1))
        for x in (12,22):
            q.line('#923e3c',2.4,(x,6),(x+1,14))
    elif mode=='open':
        q.path(SKIN,4,(-14,4),(-31,1,-34,-18,-22,-16),(-11,-10),
               (-9,-23,-2,-25,4,-17),(10,-25,17,-21,17,-16),(29,-17,26,-4,17,5),
               (9,17,-9,17,-14,4))
        q.line(SHADE,2,(4,-16),(3,-10))
        q.line(SHADE,2,(17,-15),(14,-9))
    else:
        q.oval(0,0,20,21,SKIN,4)
        for y in (0,8):
            q.line('#a74c3b',2,(6,y),(15,y-1))
        q.path(SKIN,3,(-11,-4),(-12,-19,1,-23,12,-14),(19,-7,11,-1,3,-5),(-3,0))

def caliper(p):
    p.box(-6,-80,6,48,'#c5e0da',2,3)
    for y in range(-73,44,6):
        p.line('#49657a',1,(-3,y),(1,y))
    p.path('#9eb9cc',3,(5,-80),(-34,-80),(-43,-72),(-6,-68),(-6,-61),(7,-61))
    p.path('#9eb9cc',3,(9,-48),(-10,-48),(-41,-50),(-34,-39),(-10,-36),(-10,-24),(9,-24))
    p.box(-10,-46,10,-28,'#387587',2,3)
    p.oval(0,-37,4,4,CREAM)
