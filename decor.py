"""Workshop, display stand, articulated table and enamel cup."""
from PIL import Image
from math import sin, cos, pi, atan
from drawing import Pen, INK, CREAM, mix, clamp
import random

def gradient(p,x,y,w,h,colors):
    layer=Image.new('RGB',(1,len(colors)))
    layer.putdata(colors)
    p.img.paste(layer.resize((round(w*p.z),round(h*p.z)),Image.Resampling.BILINEAR),p.pts([(x,y)])[0])

def workshop(cam, size, episode):
    _,zoom,cx,cy=cam
    img=Image.new('RGB',(540*size,960*size))
    p=Pen(img,size).at(270-zoom*cx,480-zoom*cy,k=zoom)
    rng=random.Random(episode['seed'])
    gradient(p,-40,-10,620,980,[(72,56,81),(178,103,91),(255,181,110),(136,83,87)])
    dark='#694355'
    metal='#85545a'
    light='#ffc17e'
    for x in range(-20,580,94):
        p.box(x,0,x+6,510,'#98585a')
    # Steel roof and trusses
    for x in range(-180,620,220):
        p.line(dark,14,(x,0),(x+130,135),(x+249,0))
        p.line('#a0625d',3,(x,0),(x+130,135),(x+249,0))
    for y in [42,61]:
        p.line('#604054',12,(-20,y),(565,y))
        p.line('#ac695f',3,(-20,y-3),(565,y-3))
        for x in [89,380,497]:
            p.box(x,y-9,x+12,y+9,dark,2)
    p.box(-10,119,570,146,dark)
    p.box(-10,141,570,148,'#f59761')
    for x in range(20,560,95):
        p.oval(x,130,4,4,'#98615d')
    p.box(-47,173,211,480,dark,9)
    gradient(p,-40,183,241,284,[(246,135,93),(255,201,106),(255,239,147),(255,184,101)])
    p.oval(74,281,49,49,'#fff7b2')
    for x,y,w in [(34,222,45),(148,266,50),(112,279,19),(0,305,69),(145,318,32)]:
        p.line('#fff0a4',5,(x-w,y),(x+w,y))
    for y,col in [(352,'#f6aa69'),(383,'#dd8162')]:
        for x in range(-40,200,48):
            h=rng.randrange(10,46)
            p.path(col,0,(x,y),(x+48,y-h),(x+48,466),(x,466))
    for x in (16,127,142):
        p.box(x,311,x+10,436,'#d58365')
        p.box(x-1,307,x+11,313,'#c47762')
    for x in [30,118]:
        p.box(x,182,x+9,469,metal)
        p.box(x+8,182,x+10,469,light)
    p.box(-40,290,201,299,metal)
    p.box(-40,463,223,482,dark,3)
    p.box(-40,463,223,467,light)
    # Pegboard, drawn tools and name plate
    p.box(226,171,559,451,dark,9)
    p.box(233,178,554,444,'#a36056',5,3,'#e89460')
    for x in range(244,550,16):
        for y in range(190,440,16):
            p.oval(x,y,2,2,'#784752')
    for x,y,k in [(256,210,1),(290,215,.82),(319,214,.64),(485,300,1.2)]:
        q=p.at(x,y,.08,k)
        q.line(dark,17,(2,9),(2,79))
        q.line('#d19876',12,(0,6),(0,76))
        q.oval(0,76,4,4,dark)
        q.path('#e7b58a',2,(-5,13),(-17,6,-14,-6,-7,-10),(-6,2),(5,2),(6,-10),
               (16,-4,17,8,5,14),edge=metal)
    for x in (259,289,320,351):
        p.line('#e3a77c',5,(x,336),(x,407))
        p.box(x-8,323,x+8,363,'#674856',5)
        p.box(x-6,325,x+6,351,'#ed9759',4)
    p.box(44,80,181,116,dark,5,2,light)
    p.text(113,97,episode['place'],20,light)
    for x in (53,173):
        p.oval(x,98,2,2,light)
    # Tubular stock on a wall rack
    for y in [375,420,465]:
        for j in [0,1]:
            yy=y+18*j
            x=389+17*j+(y%7)*3
            p.box(x,yy-9,570,yy+9,'#745062')
            p.box(x,yy-7,570,yy-2,'#cb8b70')
            p.oval(x,yy,11,10,dark,3,'#edac76')
        p.box(374,y+27,568,y+34,dark,2)
    p.box(-20,503,570,651,'#865360')
    p.box(-40,499,570,517,dark)
    p.box(-40,495,570,502,'#ffb568')
    for x in range(-15,566,100):
        for y in (526,586):
            p.box(x,y,x+94,y+55,'#aa625a',4,3,dark)
            p.box(x+25,y+8,x+69,y+15,dark,3)
    gradient(p,-40,646,620,340,[(237,146,91),(171,100,84),(91,61,79)])
    for x in range(-720,1340,136):
        p.line('#aa655b',2,(270+(x-270)*.23,647),(x,960))
    for y in (673,725,806,935):
        p.line('#b66e60',3,(-40,y),(570,y))
    # Warm translucent shafts of light
    layer=Image.new('RGBA',img.size)
    q=Pen(layer,p.z,p.x,p.y)
    q.path((255,222,127,43),0,(-20,200),(195,184),(570,617),(570,832),(-20,332))
    q.path((255,239,141,37),0,(-20,331),(570,852),(570,910),(-20,359))
    q.path((255,215,119,40),0,(213,149),(306,149),(486,701),(25,701))
    img.paste(layer,mask=layer.getchannel('A'))
    for i in range(86):
        x,y=rng.uniform(0,540),rng.uniform(168,613)
        p.oval(x,y,1,1,'#ffd892')
    p.line('#453449',6,(260,-10),(260,96))
    p.box(245,88,275,114,'#503950',5)
    p.oval(260,144,23,23,'#fff6b5')
    p.path('#50384e',4,(196,144),(203,122,230,101,249,100),(271,100),
           (295,100,318,123,324,144),edge='#453449')
    p.path('#99515a',0,(210,136),(222,114,231,111,249,106),(233,136))
    p.box(192,137,328,152,'#553751',6,3,'#49324a')
    p.box(198,146,322,153,'#ffdb79',4)
    for x in [109,427]:
        p.oval(x,720,113,21,'#955454')
        p.oval(x,719,82,13,'#653b50')
    return img

def bench(p):
    p.oval(259,778,174,23,'#834c51')
    for x in (151,327):
        p.box(x,654,x+39,779,'#505069',5,5)
        p.box(x+6,667,x+14,769,'#898095')
        p.box(x-6,766,x+45,781,INK,4)
    p.box(174,680,345,715,'#484560',4,4)
    p.box(123,640,397,679,'#ad5037',6,5)
    p.box(127,641,393,652,'#fca74e',3)
    p.line('#ffe180',3,(132,643),(387,643))
    for x in [143,167,353,377]:
        p.oval(x,664,6,6,'#cea171',2)
    p.oval(264,639,114,3,'#60394a')

def table(p,rock,t):
    angle=atan(11/164)*rock
    q=p.at(178,640,angle).at(82,-130)
    gap=11*(1-rock)
    if gap>1:
        p.oval(342,640,12+gap,1+gap*.19,'#ffb42c')
        p.oval(342,640-gap*.5,13,gap*.53,'#fffbd6')
    if gap>5:
        for i in [-1,0,1]:
            p.line('#fff7ae',2,(360,635+5*i),(362+gap*.91,635+11*i))
    q.box(-85,60,85,75,'#394161',2,4)
    q.line('#728ba0',2,(-77,64),(80,64))
    for x,y in [(-82,130),(82,119)]:
        q.box(x-11,16,x+11,y-3,'#344361',3,4)
        q.box(x-7,31,x-2,y-10,'#779bb1',1)
        q.box(x-10,27,x+10,38,'#242641')
        q.box(x-12,y-11,x+12,y,'#444362',3,3)
        q.line('#a1a8b0',1.5,(x-8,y-7),(x+1,y-7))
        for u in [x-7,x+7]:
            q.oval(u,32,1.5,1.5,'#d99c63')
    q.box(-106,0,106,27,'#ad4a32',6,4)
    q.box(-102,3,102,13,'#ffac4e',3)
    q.line('#ffdf86',2,(-98,5),(99,5))
    for x,l in [(-90,23),(-54,12),(-16,46),(70,22)]:
        q.line('#77343b',1.6,(x,19),(x+l,19))
    return q

def cup(p,wave):
    p.oval(-31,-28,19,17,'#ffeed1',3.4)
    p.oval(-31,-28,11,10,'#8c4841',3)
    p.box(-19,-8,19,0,'#f8d399',3,3)
    p.path('#ffefd4',3.6,(-30,-48),(-30,-19,-22,-5,0,-5),(24,-5,30,-21,30,-48))
    p.path('#efb280',0,(10,-7),(23,-13,27,-23,28,-46),(16,-44),(18,-26,14,-14,4,-7))
    p.path(None,3,(-25,-30),(-15,-25,16,-25,25,-30),edge='#15969b')
    p.oval(-7,-17,5,6,'#15969b')
    p.line(CREAM,2,(-9,-14),(-5,-20))
    p.oval(0,-48,32,10,'#ffeec3',3)
    p.oval(0,-47,27,6,'#632338')
    p.path('#833225',1.7,(-25,-47),(-13,-48-21*wave,9,-47+21*wave,25,-47),
           (17,-42,-16,-42,-25,-47),edge='#541f2b')
    p.path(None,1.8,(-18,-48-wave*3),(-12,-49-wave*7,-7,-48-wave*4,-4,-48-wave*2),edge='#ffac58')
    if abs(wave)>.49:
        m=p.at(0,-47,flip=1 if wave<0 else -1)
        m.oval(15,-10*abs(wave),2.8,3.5,'#6a2934')
    p.line('#ffffff',3,(-20,-37),(-19,-34))
