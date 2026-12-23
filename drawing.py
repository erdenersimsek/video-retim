"""Local coordinates, affine joints and cubic ink paths."""
from math import cos, sin, pi
from functools import lru_cache
from PIL import ImageDraw, ImageFont

INK = '#191d39'
CREAM = '#fff1c9'

def clamp(v):
    return max(0, min(1, v))

def ease(t, a, b):
    u = clamp((t-a)/(b-a))
    return u*u*(3-2*u)

def pulse(t,a,b,c,d):
    return ease(t,a,b)-ease(t,c,d)

def mix(a,b,u):
    return tuple(i+(j-i)*u for i,j in zip(a,b))

@lru_cache(None)
def font(n):
    for path in ['/usr/share/fonts/truetype/open-sans/OpenSans-ExtraBold.ttf',
                 '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf','DejaVuSans-Bold.ttf']:
        try:
            return ImageFont.truetype(path,n)
        except OSError:
            pass
    raise RuntimeError('Open Sans ExtraBold veya DejaVu Sans Bold gerekli')

class Pen:
    def __init__(self, img, z, x=0, y=0, a=0, flip=1):
        self.img,self.z,self.x,self.y,self.a,self.flip=img,z,x,y,a,flip
        self.d=ImageDraw.Draw(img)
        self.c,self.s=cos(a)*z,sin(a)*z

    def xy(self,x,y):
        return (self.x+x*self.c*self.flip-y*self.s,self.y+y*self.c+x*self.s*self.flip)

    def at(self,x,y,a=0,k=1,flip=1):
        return Pen(self.img,self.z*k,*self.xy(x,y),self.a+a*self.flip,self.flip*flip)

    def pts(self,points):
        return [(round(x),round(y)) for x,y in (self.xy(*p) for p in points)]

    def line(self,color,w,*points):
        pts=self.pts(points)
        width=max(1,round(w*self.z))
        self.d.line(pts,color,width,joint='curve')
        r=(width-1)/2
        for x,y in pts[0],pts[-1]:
            self.d.ellipse((x-r,y-r,x+r,y+r),color)

    def path(self,fill,w,*parts,edge=INK):
        pts=[]
        for p in parts:
            if len(p)==2:
                pts.append(p)
            else:
                x,y=pts[-1]
                a,b,c,d,e,f=p
                for u,v in CUBIC:
                    pts.append((v**3*x+3*v*v*u*a+3*v*u*u*c+u**3*e,
                                v**3*y+3*v*v*u*b+3*v*u*u*d+u**3*f))
        if fill:
            self.d.polygon(self.pts(pts),fill)
            pts.append(pts[0])
        if w:
            self.line(edge,w,*pts)

    def oval(self,x,y,rx,ry,col,w=0,edge=INK):
        if abs(self.a)<.001 or rx==ry:
            x,y=self.xy(x,y)
            a,b=rx*self.z,ry*self.z
            self.d.ellipse((x-a,y-b,x+a,y+b),col,edge if w else None,round(self.z*w))
        else:
            self.path(col,0,*[(x+rx*a,y+ry*b) for a,b in CIRCLE])
            if w:
                self.line(edge,w,*[(x+(rx-w/2)*a,y+(ry-w/2)*b) for a,b in CIRCLE])

    def box(self,x,y,r,b,col,rad=0,w=0,edge=INK):
        if not self.a:
            (x,y),(r,b)=self.pts([(x,y),(r,b)])
            self.d.rounded_rectangle((min(x,r),y,max(x,r),b),round(rad*self.z),col,edge if w else None,round(w*self.z))
        else:
            corners=[]
            for i,(xx,yy) in enumerate([(r-rad,b-rad),(x+rad,b-rad),(x+rad,y+rad),(r-rad,y+rad)]):
                for j in range(6):
                    a=(i+j/5)*pi/2
                    corners.append((xx+rad*cos(a),yy+rad*sin(a)))
            self.path(col,w,*corners,edge=edge)

    def text(self,x,y,s,n,col,stroke=0,anchor='mm'):
        self.d.text(self.xy(x,y),s,col,font=font(round(n*self.z)),anchor=anchor,
                    stroke_width=round(stroke*self.z),stroke_fill=INK)
CUBIC=[(i/14,1-i/14) for i in range(1,15)]
CIRCLE=[(cos(i*pi/24),sin(i*pi/24)) for i in range(49)]
