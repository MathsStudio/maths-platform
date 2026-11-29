from p4vis import *
from p4eng import v_nline as _nl
G=GREEN
def ST(*lines,y0=300,gap=105,fs=88,step=1.5,start=0.8):
    return v_stack([l if isinstance(l,tuple) else (l,INK) for l in lines],y0=y0,gap=gap,fs=fs,step=step,start=start)
def real2(head,text,calc,ans,why): return real(head,text,calc,ans,why,[text+' Think about it.',f'The answer is {ans}. {why}.'])
def mis2(t,vis,wrong,why,right,say): return mistake(t,vis,wrong,why,right,say)
def welcome(t1,t2,what): return title(t1,t2,f"Welcome to MathsStudio. Today we are learning {what}.")
def mk_recap(topic,bul,say): return recap(topic,bul,"Let's recap. "+say)
def v_nline_(lo,hi,st,marks=(),jumps=(),le=1,**k): return _nl(lo,hi,st,marks=marks,jumps=jumps,label_every=le,**k)
def v_fline(n,marks=(),y=520,at=0.5):
    X0,X1=300,W-300
    def fn(d,t,c):
        p=ap(t,at,0.8)
        if p<=0: return
        d.line([X0-30,y,X0+(X1-X0+60)*p,y],fill=INK,width=7)
        for i in range(n+1):
            x=X0+(X1-X0)*i/n
            if x<=X0+(X1-X0+60)*p:
                d.line([x,y-18,x,y+18],fill=INK,width=5)
                lab='0' if i==0 else ('1' if i==n else f'{i}/{n}')
                d.text((x,y+60),lab,font=F(B,46),fill=MUT,anchor='mm')
        for (i,txt,mat) in marks:
            if mat=='ta': mat=c.get('ta') or 1e9
            if t>=mat:
                x=X0+(X1-X0)*i/n
                d.ellipse([x-20,y-20,x+20,y+20],fill=b.RED); d.text((x,y-70),txt,font=F(B,60),fill=b.RED,anchor='mm')
    return fn
def both(*fs):
    def fn(d,t,c):
        for f in fs: f(d,t,c)
    return fn
def two_clocks(a,b2,la,lb,at=0.5,at2=2.0):
    return both(v_clock(a[0],a[1],cx=520,cy=430,r=200,at=at,label=la,lab_at=at+0.5),v_clock(b2[0],b2[1],cx=1400,cy=430,r=200,at=at2,label=lb,lab_at=at2+0.5))
def one_clock(h,m,label=None,lab_at=2.0,at=0.5):
    return v_clock(h,m,cx=W/2,cy=430,r=210,at=at,label=label,lab_at=lab_at)
