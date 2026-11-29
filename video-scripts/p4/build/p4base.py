from PIL import Image, ImageDraw, ImageFont
import os
W,H=1920,1080; FPS=30
OUT='/tmp/claude-0/-home-claude/5b2cf499-68dc-5612-a68c-621fe7f22388/scratchpad/p4t1'
B='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
R='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
_fc={}
def F(p,s):
    k=(p,s)
    if k not in _fc: _fc[k]=ImageFont.truetype(p,s)
    return _fc[k]
BG=(238,244,255); INK=(20,33,61); BLUE=(37,99,235); RED=(37,99,235); GREEN=(22,163,74); GOLD=(252,211,77); MUT=(81,96,122); WHITE=(255,255,255); NAVY=(20,33,61)
def ease(t):
    t=max(0.0,min(1.0,t)); return 1-(1-t)**3
def ap(t,start,dur=0.4):
    return ease((t-start)/dur)
def fit(text,maxw,size,path=B):
    s=size
    while s>18 and F(path,s).getlength(text)>maxw: s-=2
    return F(path,s)
SEC={'title':((37,99,235),(238,244,255),None),
     'learn':((37,99,235),(238,244,255),"Let's learn"),
     'ex':((15,118,110),(230,247,244),'Example'),
     'turn':((194,65,12),(255,243,230),'Your turn'),
     'real':((126,34,206),(245,237,255),'Real life'),
     'mis':((146,90,5),(255,247,222),'Common mistake'),
     'sum':((67,56,202),(238,240,255),'Summary')}
def setsec(k):
    global RED,BLUE,CUR
    CUR=k; RED=SEC[k][0]; BLUE=SEC[k][0]
CUR='title'
def canvas():
    col,bg,lab=SEC[CUR]
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    if lab:
        d.rectangle([0,0,W,66],fill=col)
        d.text((W/2,34),lab,font=F(B,42),fill=WHITE,anchor='mm')
    return im,d
def center(d,text,y,size,fill=INK,path=B,maxw=1700):
    f=fit(text,maxw,size,path); d.text((W/2,y),text,font=f,fill=fill,anchor='mm')
def logo(d,cx,cy,s):
    fnt=F(B,int(s*0.62))
    tw=d.textlength('MathsStudio',font=fnt)
    total=s*1.2+tw
    x0=cx-total/2; y0=cy-s/2
    d.rounded_rectangle([x0,y0,x0+s,y0+s],radius=s*0.22,fill=BLUE)
    d.text((x0+s/2,y0+s/2),'M',font=F(B,int(s*0.62)),fill=WHITE,anchor='mm')
    tx=x0+s*1.2
    d.text((tx,cy),'Maths',font=fnt,fill=INK,anchor='lm')
    w=d.textlength('Maths',font=fnt)
    d.text((tx+w,cy),'Studio',font=fnt,fill=BLUE,anchor='lm')
def centerx(d,text,x,y,size,fill=INK,path=B,maxw=600):
    f=fit(text,maxw,size,path); d.text((x,y),text,font=f,fill=fill,anchor='mm')
ICON=Image.open('/tmp/claude-0/-home-claude/5b2cf499-68dc-5612-a68c-621fe7f22388/scratchpad/icon.png').convert('RGBA')
def logo_left(d,x,y,s):
    fnt=F(B,int(s*0.62))
    ic=ICON.resize((int(s),int(s)),Image.LANCZOS)
    d._image.paste(ic,(int(x),int(y)),ic)
    tx=x+s*1.2; cy=y+s/2
    d.text((tx,cy),'Maths',font=fnt,fill=INK,anchor='lm')
    w=d.textlength('Maths',font=fnt)
    d.text((tx+w,cy),'Studio',font=fnt,fill=BLUE,anchor='lm')
def wrap(text,font,maxw):
    words=text.split(); lines=[]; cur=''
    for w in words:
        t=(cur+' '+w).strip()
        if font.getlength(t)<=maxw: cur=t
        else: lines.append(cur); cur=w
    lines.append(cur); return lines
def question_bar(d,text,a=1.0):
    d.rounded_rectangle([120,88,W-120,188],radius=24,fill=WHITE,outline=RED,width=5)
    center(d,text,138,54,fill=RED,maxw=W-300)
