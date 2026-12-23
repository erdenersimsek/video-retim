from math import sin,cos,pi,atan,atan2
from functools import lru_cache
from drawing import Pen,INK,ease,pulse,clamp,mix,font
from characters import body, arm, hand, usta_head, efe_head, caliper
from decor import workshop, bench, table, cup

def rocking(t,keys):
    for (a,x),(b,y) in zip(keys,keys[1:]):
        if a<=t<b:
            u=clamp((t-a)/(b-a))
            return x+(y-x)*u*u
    return 0

def blinking(t,events):
    return max(pulse(t,a,a+.064,a+.095,a+.175) for a in events)

def speaking(t,ep,levels):
    for i,line in enumerate(ep['lines']):
        times=line['times']
        for j,(a,b) in enumerate(zip(times,times[1:])):
            if a<=t<b:
                word=line['words'].split()[j].lower()
                vowels=[c for c in word if c in 'aeıioöuü'] or ['e']
                u=(t-a)/(b-a)*len(vowels)
                v=vowels[int(u)]
                phase=u%1
                vol=levels[round(t*ep['fps'])] if i in levels['recordings'] else 1
                pose='rest'
                if vol>.04 and .09<phase<.9:
                    pose='aeiioouu'['aeıioöuü'.index(v)]
                    if phase<.23 or phase>.73 or vol<.21:
                        pose='f' if 'f' in word or 'v' in word else 'i'
                return line['speaker'],pose,i,j
    return '', 'rest',-1,-1

@lru_cache(None)
def layout(words,split,z):
    rows=[words[:split],words[split:]] if split<len(words) else [words]
    n=32*z
    while max(font(n).getlength(' '.join(row)) for row in rows)>400*z:
        n-=1
    return n,rows

def caption(p,line,active):
    n,rows=layout(tuple(line['words'].split()),line['break'],p.z)
    f=font(n)
    j=0
    for i,row in enumerate(rows):
        y=(737-(len(rows)-1-i)*41)*p.z
        x=252*p.z-f.getlength(' '.join(row))/2
        for w in row:
            p.d.text((x,y),w,'#ffda36' if j==active else '#fffefa',font=f,
                     anchor='lm',stroke_width=round(3.4*p.z),stroke_fill=INK)
            x+=f.getlength(w+' ')
            j+=1

def apprentice(p,t,A,pose,speaking):
    a,b,c=A['hide']
    hide=ease(t,b,c)
    shrug=pulse(t,*A['shrug'])
    smile=pulse(t,*A['smile'])
    breath=2*sin(4*t+1)
    dy=breath-16*shrug
    x=420+4*sin(t*3)+4*hide
    # Tool moves behind the bib.
    wx=335-3*pulse(t,a,b,b,c)+86*hide
    wy=414-14*pulse(t,a,b,b,c)+121*hide
    wrist=(wx,wy)
    elbow=(x-50-15*hide,478+dy+14*hide)
    if hide>.25:
        caliper(p.at(wx,wy,-.22+hide*.46))
        arm(p,(x-46,417+dy),wrist,False,-1,elbow=elbow)
    body(p.at(x,0),False,dy)
    if hide<=.25:
        arm(p,(x-46,417+dy),wrist,False,-1,'hide',elbow=elbow)
        caliper(p.at(wx,wy,-.22+hide*.46))
        hand(p.at(wx,wy),'fist')
    arm(p,(x+44,418+dy),(x+55+19*shrug,548-161*shrug+breath),False,1,
        'open' if shrug>.47 else 'fist',-.21,elbow=(x+84-26*shrug,472+dy))
    nod=3*sin(16*t) if speaking else 0
    q=p.at(x-3,299+breath-6*shrug+nod,.06+.11*shrug-.15*smile+.035*sin(t*4),flip=-1)
    u=pulse(t,a,b,c,A['shrug'][1])
    efe_head(q,pose,blinking(t,A['blinks']['efe']),(7-u*4,5+u*6-3*smile),shrug+.4*smile,smile)

def drop_in_air(p,u):
    q=p.at(0,0,atan2(710-1208*u,130-188*cos(pi*u)))
    q.oval(-1,0,12,10,'#ffdd80')
    q.path('#762334',2.5,(-10,0),(-11,-10,1,-10,17,0),(3,10,-10,10,-10,0))
    q.oval(-4,-3,3,1.8,'#ffb05a')
    q.oval(22,0,3,2,'#85343b',1)
    q.oval(31,1,1.8,1.5,'#562236')

def maker(p,t,A,pose,speaking):
    brow=pulse(t,*A['brow'])
    up=sum(pulse(t,*A['lookUp'][i:i+4]) for i in (0,4))
    a,b=A['flight']
    shock=ease(t,a,b)
    cross=pulse(t,*A['cross'])
    glance=ease(t,*A['cross'][2:])
    hit=pulse(t,b,b+.09,b+.12,b+.37)
    breath=2.2*sin(t*3.5)*(1-shock)+.6*sin(3*t)
    x=106+breath
    body(p.at(x,0),True,breath)
    arm(p,(x-47,476+breath),(x-50,571+breath),True,-1,elbow=(x-76,523+breath))
    nod=sin(t*16)*2.7 if speaking else 0
    tilt=.11-.19*up-.11*shock-.11*hit+.035*sin(t*4)+glance*.05
    hx=x+8*(1-up)-6*hit+6*glance
    hy=366+breath+nod-5*brow-6*shock-5*hit
    q=p.at(hx,hy,tilt)
    gx=7-7*shock+8*glance
    gy=8-14*up-13*shock+5*glance
    if a<t<b:
        u=(t-a)/(b-a)
        gx=8-8*u
        gy=6-16*sin(pi*u)-10*u
    usta_head(q,pose,blinking(t,A['blinks']['usta']),(gx,gy,cross),brow,
              shock*(1-glance),0 if t<b else 1+.38*hit)
    return (x+46,477+breath), (hx+42*cos(tilt)+3*sin(tilt),hy+42*sin(tilt)-3*cos(tilt))

def render(ep,levels,frame,z,cache):
    t=frame/ep['fps']
    cam=next(s[1:] for s in reversed(ep['shots']) if s[0]<=t)
    name,zoom,cx,cy=cam
    if name not in cache:
        cache[name]=workshop(cam,z,ep)
    img=cache[name].copy()
    screen=Pen(img,z)
    p=screen.at(270-zoom*cx,480-zoom*cy,k=zoom)
    A=ep['action']
    speaker,pose,i,j=speaking(t,ep,levels)
    for n in range(13):
        x=(n*183.4+7*sin(t+n))%540
        y=180+(79*n-10*t)%380
        p.oval(x,y,1.4,1.4,'#ffe994')
    if name!='detail':
        if name not in ('usta','splash'):
            apprentice(p,t,A,pose if speaker=='efe' else 'rest',speaker=='efe')
        shoulder,nose=maker(p,t,A,pose if speaker=='usta' else 'rest',speaker=='usta')
    bench(p)
    r=rocking(t,ep['rock'])
    q=table(p,r,t)
    angle=atan(11/164)*r
    # Use the table pivot in world coordinates for hand and cup contacts.
    def local(x,y):
        return 178+(82+x)*cos(angle)-(y-130)*sin(angle),640+(82+x)*sin(angle)+(y-130)*cos(angle)
    g=A['grip']
    lift=pulse(t,g[2],g[3],g[5],g[6])
    prepare=pulse(t,g[4],g[5],g[5],g[6])
    contact=local(19,0)
    base=mix(contact,(266,448-17*prepare+sin(t*5)*2),lift)
    theta=angle*(1-lift)
    coffee=p.at(*base,theta)
    if lift<.03:
        q.oval(19,-.5,29,1.8,'#75353a')
    wave=.12*sin(t*17)+sum((1 if v else -1)*sin((t-s)*31)*max(0,1-(t-s)*2.4)
                              for s,v in ep['rock'] if 0<=t-s<.42)
    cup(coffee,wave)
    if name=='detail':
        # Follow-through marks respond to the same impulse as the coffee.
        for side in (-1,1):
            mark=coffee.at(0,-47,flip=side)
            energy=abs(wave)
            if energy>.12:
                mark.path(None,2,(49,-10*energy),(54,-5,54,2,50,8*energy),edge='#fff5bb')
                mark.path(None,1.5,(56,-14*energy),(62,-4,62,3,57,12*energy),edge='#fff5bb')
    if name!='detail':
        a,b,c,d,e,f=A['press']
        press=pulse(t,a,b,f,g[1])
        reach=pulse(t,g[0],g[1],g[7],g[8])
        home=(143,572)
        palm=local(-100,-16-15*pulse(t,c,d,d,e))
        wrist=mix(home,palm,press)
        if t>=f:
            wrist=mix(palm if t<g[1] else home,
                      (base[0]-45*cos(theta)+27*sin(theta),base[1]-27*cos(theta)-45*sin(theta)),reach)
        arm(p,shoulder,wrist,True,-1,'press' if a<t<g[0]+(g[1]-g[0])*.36 else 'fist',theta if t<f else 0,
            elbow=mix((163-48*press,529), (192,526-27*lift),reach))
        start,end=A['flight']
        if start<=t<end:
            u=(t-start)/(end-start)
            def arc(v):
                x,y=mix((287,466),nose,v)
                return x+60*sin(pi*v),y-4*151*v*(1-v)
            for k in [2,1]:
                v=max(0,u-.035*k)
                p.line('#fff1a5',1.6,arc(v),arc(min(u,v+.028)))
            drop_in_air(p.at(*arc(u)),u)
        if i>=0:
            caption(screen,ep['lines'][i],j)
    return img
