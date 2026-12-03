from p5f import *
from decimal import Decimal
def _pad(a,b_):
    ia=max(len(x.split('.')[0]) for x in (a,b_)); fa=max(len(x.split('.')[1]) if '.' in x else 0 for x in (a,b_)); return ia,fa
def _fix(x,ia,fa):
    i,_,f=x.partition('.'); real=i.rjust(ia)+('.'+f if f else ('.' if fa else '')); return i.rjust(ia),f.ljust(fa,'#')
def v_dcol(a,op,b_,y0=330,gap=105,reveal=False,pitch=96,fs=90,at0=0.8,step=1.0,marks=None):
    ra=Decimal(a)+Decimal(b_) if op=='+' else Decimal(a)-Decimal(b_)
    ia,fa=_pad(a,b_); rs=str(ra)
    ri=len(rs.split('.')[0]); ia=max(ia,ri); 
    ncol=ia+fa; x0=W/2-pitch*ncol/2-pitch*0.3
    def digits(x):
        i,_,f=x.partition('.'); i=i.rjust(ia); f=f.ljust(fa,'#'); return list(i),list(f)
    def draw(d,x,y,ch,col=INK):
        if ch==' ': return
        if ch=='#': d.text((x,y),'0',font=F(B,fs),fill=(170,180,200),anchor='mm')
        else: d.text((x,y),ch,font=F(B,fs),fill=col,anchor='mm')
    def row(d,x_i,y,x,col=INK):
        i,f=digits(x)
        for k,ch in enumerate(i): draw(d,x0+pitch*(k+0.5),y,ch,col)
        for k,ch in enumerate(f): draw(d,x0+pitch*(ia+k+0.5),y,ch,col)
        if fa: d.text((x0+pitch*ia,y+fs*0.2),'.',font=F(B,fs),fill=col,anchor='mm')
    def fn(d,t,c):
        a0=((c.get('ta') or at0)+0.3) if reveal else at0
        row(d,0,y0,a); row(d,0,y0+gap,b_)
        d.text((x0-pitch*0.7,y0+gap),op,font=F(B,fs),fill=b.BLUE,anchor='mm')
        d.line([x0-pitch*0.3,y0+gap+gap*0.5,x0+pitch*(ncol+0.5),y0+gap+gap*0.5],fill=INK,width=7)
        if t>=(min(fn.rt) if fn.rt else a0):
            cols=[(k,'i') for k in range(ia)]+[(k,'f') for k in range(fa)]
            i,f=digits(rs); allr=list(i)+list(f)
            n=len(allr)
            for idx in range(n-1,-1,-1):
                k=n-1-idx
                if t>=(fn.rt[k] if fn.rt else a0+step*k):
                    ch=allr[idx]; x=x0+pitch*(idx+0.5)+ (pitch*0.5 if idx>=ia else 0)*0
                    xx=x0+pitch*(idx+0.5)
                    if ch not in ' #': d.text((xx,y0+2*gap+10),ch,font=F(B,fs),fill=GREEN,anchor='mm')
            sh={}
            for (cc,txt,kk) in (marks or []):
                if t>=(fn.rt[min(kk,len(fn.rt)-1)] if fn.rt else a0+step*kk) and ia-1-cc>=0:
                    if cc not in sh or kk>=sh[cc][1]: sh[cc]=(txt,kk)
            for cc,(txt,kk) in sh.items():
                d.text((x0+pitch*(ia-1-cc+0.5),y0-fs*0.78),txt,font=F(B,int(fs*0.55)),fill=b.RED,anchor='mm')
            if t>=((fn.rt[min(fa,len(fn.rt)-1)]) if fn.rt else a0+step*n) and fa: d.text((x0+pitch*ia,y0+2*gap+10+fs*0.2),'.',font=F(B,fs),fill=GREEN,anchor='mm')
    fn.fa=fa; fn.rt=None; fn.ndig=len(digits(rs)[0])+len(digits(rs)[1])
    return fn
def v_dshift(s,k,mult=True,at0=1.2,dur=1.4,cap=True):
    ip,_,fp=s.partition('.'); exps=[(ch,len(ip)-1-i) for i,ch in enumerate(ip)]+[(ch,-(i+1)) for i,ch in enumerate(fp)]
    sh=k if mult else -k
    hi=max(max(e for _,e in exps),max(e+sh for _,e in exps),0); lo=min(min(e for _,e in exps),min(e+sh for _,e in exps),-1)
    ncol=hi-lo+1; pitch=min(150,1500//ncol); x0=W/2-pitch*ncol/2
    names={3:'1000',2:'100',1:'10',0:'1',-1:'0.1',-2:'0.01',-3:'0.001',-4:'0.0001'}
    def X(e): return x0+pitch*(hi-e+0.5)+(pitch*0.5 if e<0 else 0)*0
    def fn(d,t,c):
        for e in range(hi,lo-1,-1):
            x=X(e); d.rectangle([x-pitch/2,340,x+pitch/2,700],outline=(180,196,230),width=3)
            d.text((x,370),names.get(e,''),font=F(B,34),fill=MUT,anchor='mm')
        px=X(0)-pitch/2; d.ellipse([px-9,560,px+9,578],fill=b.RED) if False else None
        for ch,e in exps:
            p=ap(t,at0,dur); x=X(e)+(X(e+sh)-X(e))*p; y=450+(600-450)*p
            d.text((x,y),ch,font=F(B,110),fill=INK if p<0.99 else GREEN,anchor='mm')
        # decimal point marker between ones and tenths columns
        xp=X(0)-pitch/2; d.text((xp,452),'.' ,font=F(B,110),fill=INK,anchor='mm') if lo<0 and False else None
        d.line([X(0)-pitch/2,340,X(0)-pitch/2,700],fill=b.RED,width=6)
        if t>=at0+dur:
            es={e+sh for _,e in exps}
            for e in range(max(es),min(es+{0}) if False else lo-1,-1):
                pass
            # fill zeros in columns between 0 and the digits
            used=es
            top=max(max(es),0); bot=min(min(es),0 if True else 0)
            for e in range(top,bot-1,-1):
                if e not in used and (e>=0 or e>=min(es)): d.text((X(e),600),'0',font=F(B,110),fill=b.RED,anchor='mm')
            if cap: center(d,('× %s'%names[k] if mult else '÷ %s'%names[k])+': digits move %d place%s %s'%(k,'' if k==1 else 's','left' if mult else 'right'),760,52,fill=GREEN)
    return fn
def v_hund(n,reveal=False,cell=44,cy=470,at0=0.6,lab=True):
    def fn(d,t,c):
        a0=((c.get('ta') or at0)+0.3) if reveal else at0
        grid100(d,t,0,0,0) if False else None
        x0=W/2-cell*5; y0=cy-cell*5
        for k in range(100):
            col_,r_=divmod(k,10); on=k<n and t>=a0+0.04*k*(1 if n>10 else 0.6)
            d.rectangle([x0+col_*cell,y0+r_*cell,x0+(col_+1)*cell-3,y0+(r_+1)*cell-3],fill=GOLD if on else WHITE,outline=(90,110,160),width=2)
        if lab and t>=a0+0.04*n+0.6: center(d,f'{n} out of 100 = {n}%',cy+cell*5+55,56,fill=GREEN)
    return fn
