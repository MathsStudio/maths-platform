"""P6 picture library + per-slide overrides for the 'Let's remember' and 'Let's learn' slides.
OV[(topic, lesson)] = {'R1': vis | (vis,narr), 'L1': (vis, line|None) | (vis,line,narr)}"""
import math
from p5q import *
from p5g import _poly,_reg,_tick,_rt
from p5s import v_bars, v_tally, v_venn, v_pie, v_prob, v_two
from p5a import v_seqrow,v_machine,v_bal,v_tab,v_pat
from p5b import v_bm as v_bmr, v_flow
from p5d import v_dcol,v_dshift,v_hund
from p5e import v_nl,v_round,v_est
from p5f import v_fbars,v_fparts,v_fmix,v_dots
from p5h import v_steps,v_shift,v_gridm,v_bus
from p5m import v_clock,v_clocks,v_coins,v_ruler,v_rect,v_layers,v_cal,v_conv
from p5n import v_rainbow,v_array,v_ngrid,v_sqs
def BOTH_(*fs):
    def fn(d,t,c):
        for f in fs: f(d,t,c)
    fn.parts=fs
    return fn
BL=b.BLUE; GR=GREEN; RD=RC; OR=(235,160,30); PU=(150,80,200)
FILL=(255,247,222); FILL2=(190,225,250)

def _vis_end(*a): pass

# ------------------------------------------------------------------ small helpers
def note(text,x,y,at=0.6,fs=52,col=None,anchor='mm'):
    def fn(d,t,c):
        if t>=at: d.text((x,y),text,font=F(B,fs),fill=col or INK,anchor=anchor)
    return fn
def cap(text,at=1.0,y=860,fs=56,col=None):
    return note(text,W/2,y,at,fs,col)
def _arrow_head(d,p,q,col,size=18,w=7):
    d.line([p,q],fill=col,width=w)
    a=math.atan2(q[1]-p[1],q[0]-p[0])
    d.polygon([q,(q[0]-size*1.6*math.cos(a)+size*math.sin(a),q[1]-size*1.6*math.sin(a)-size*math.cos(a)),(q[0]-size*1.6*math.cos(a)-size*math.sin(a),q[1]-size*1.6*math.sin(a)+size*math.cos(a))],fill=col)
def _chev(d,p,q,col=None):
    """parallel-side arrow marker at the middle of side p-q"""
    mx,my=(p[0]+q[0])/2,(p[1]+q[1])/2; dx,dy=q[0]-p[0],q[1]-p[1]; L=math.hypot(dx,dy) or 1; ux,uy=dx/L,dy/L; nx,ny=-uy,ux
    d.polygon([(mx-ux*14+nx*16,my-uy*14+ny*16),(mx+ux*14,my+uy*14),(mx-ux*14-nx*16,my-uy*14-ny*16)],fill=col or RD)
def _arc(d,c_,r,a1,a2,col,w=8):
    """arc between math directions a1<a2 (degrees counter-clockwise from +x, y up)"""
    d.arc([c_[0]-r,c_[1]-r,c_[0]+r,c_[1]+r],-a2,-a1,fill=col,width=w)
def _lab(d,c_,r,a,text,col,fs=48):
    d.text((c_[0]+r*math.cos(math.radians(a)),c_[1]-r*math.sin(math.radians(a))),text,font=F(B,fs),fill=col,anchor='mm')
def _pt(c_,r,a): return (c_[0]+r*math.cos(math.radians(a)),c_[1]-r*math.sin(math.radians(a)))
def _label_under(d,x,y,text,col=None,fs=50): d.text((x,y),text,font=F(B,fs),fill=col or GR,anchor='mm')

# ------------------------------------------------------------------ polygons and quadrilaterals
def _qpts(kind,cx,cy,s):
    P={'square':[(-130,-130),(130,-130),(130,130),(-130,130)],
       'rectangle':[(-210,-110),(210,-110),(210,110),(-210,110)],
       'parallelogram':[(-130,-110),(260,-110),(130,110),(-260,110)],
       'rhombus':[(0,-150),(190,0),(0,150),(-190,0)],
       'trapezium':[(-110,-110),(110,-110),(250,110),(-250,110)],
       'kite':[(0,-170),(150,-30),(0,170),(-150,-30)]}[kind]
    return [(cx+x*s,cy+y*s) for x,y in P]
def draw_quad(d,kind,cx,cy,s=0.7,ticks=True,par=True,right=True):
    pts=_qpts(kind,cx,cy,s); _poly(d,pts)
    tk={'square':[1,1,1,1],'rectangle':[1,2,1,2],'parallelogram':[1,2,1,2],'rhombus':[1,1,1,1],'trapezium':[0,0,0,0],'kite':[1,2,2,1]}[kind]
    if ticks:
        for i in range(4):
            if tk[i]: _tick(d,pts[i],pts[(i+1)%4],tk[i])
    if right and kind in ('square','rectangle'):
        for i in range(4): _rt(d,pts[i],pts[(i-1)%4],pts[(i+1)%4],int(26*s/0.7))
    if par:
        if kind in ('parallelogram','rectangle','square','rhombus'):
            for i in (0,2): _chev(d,pts[i],pts[(i+1)%4],BL)
            if kind in ('parallelogram','rhombus'):
                for i in (1,3):
                    _chev(d,pts[i],pts[(i+1)%4],OR); _chev(d,(pts[i][0]+4,pts[i][1]),(pts[(i+1)%4][0]+4,pts[(i+1)%4][1]),OR)
        if kind=='trapezium': _chev(d,pts[0],pts[1],BL); _chev(d,pts[3],pts[2],BL)
    return pts
def v_quads(kinds,names=None,at0=0.6,step=1.2,cy=430,s=0.95,sub=None):
    n=len(kinds); sp=min(820,1700//n); x0=W/2-sp*(n-1)/2
    def fn(d,t,c):
        for i,k in enumerate(kinds):
            if t<at0+step*i: continue
            cx=x0+sp*i; draw_quad(d,k,cx,cy,s)
            if t>=at0+step*i+0.5: _label_under(d,cx,cy+175*s+50,(names or kinds)[i],GR,56)
            if sub and t>=at0+step*i+1.0 and sub[i]: d.text((cx,cy+175*s+112),sub[i],font=F(B,44),fill=MUT,anchor='mm')
    return fn
def _tripts(kind,cx,cy,s):
    P={'equilateral':[(0,-150),(-170,140),(170,140)],'isosceles':[(0,-170),(-120,140),(120,140)],'scalene':[(-60,-160),(-220,140),(210,140)]}[kind]
    return [(cx+x*s,cy+y*s) for x,y in P]
def v_tris3(at0=0.6,step=1.5,cy=420,s=1.1):
    ks=['isosceles','equilateral','scalene']; nm=['isosceles','equilateral','scalene']; sub=['2 equal sides','3 equal sides','no equal sides']
    def fn(d,t,c):
        for i,k in enumerate(ks):
            if t<at0+step*i: continue
            cx=W/2+(i-1)*620; pts=_tripts(k,cx,cy,s); _poly(d,pts)
            if k=='isosceles': _tick(d,pts[0],pts[1],1); _tick(d,pts[2],pts[0],1)
            if k=='equilateral':
                for j in range(3): _tick(d,pts[j],pts[(j+1)%3],1)
            if k=='scalene':
                for j in range(3): _tick(d,pts[j],pts[(j+1)%3],j+1)
            if t>=at0+step*i+0.5: _label_under(d,cx,cy+140*s+60,nm[i],GR,58); d.text((cx,cy+140*s+122),sub[i],font=F(B,44),fill=MUT,anchor='mm')
    return fn
def v_polyq(at0=0.6,step=0.9,cy=420):
    """closed straight-sided shapes (yes) versus a curved shape and an open shape (no)"""
    def fn(d,t,c):
        items=[('tri',1),('pent',1),('hex',1),('circ',0),('open',0)]; sp=360; x0=W/2-sp*2
        for i,(k,ok) in enumerate(items):
            if t<at0+step*i: continue
            cx=x0+sp*i
            if k=='tri': _poly(d,_reg(cx,cy,165,3))
            elif k=='pent': _poly(d,_reg(cx,cy,165,5))
            elif k=='hex': _poly(d,_reg(cx,cy,165,6,rot=-90))
            elif k=='circ': d.ellipse([cx-160,cy-160,cx+160,cy+160],fill=FILL,outline=BL,width=6)
            else:
                pts=[(cx-150,cy+140),(cx-150,cy-140),(cx+150,cy-140),(cx+150,cy+140)]; d.line(pts,fill=BL,width=6,joint='curve')
            if t>=at0+step*i+0.45:
                if ok: d.text((cx,cy+250),'✓',font=F(B,90),fill=GR,anchor='mm')
                else: d.text((cx,cy+250),'✗',font=F(B,90),fill=RD,anchor='mm')
    return fn
def v_regpoly(ns=((3,'triangle'),(4,'square'),(5,'pentagon'),(6,'hexagon')),at0=0.6,step=1.0,cy=430,r=150,sym=False):
    k=len(ns); sp=min(430,1700//k); x0=W/2-sp*(k-1)/2
    def fn(d,t,c):
        for i,(n,nm) in enumerate(ns):
            if t<at0+step*i: continue
            cx=x0+sp*i; pts=_reg(cx,cy,r,n,rot=-90 if n%2 else -90+180/n); _poly(d,pts)
            for j in range(n): _tick(d,pts[j],pts[(j+1)%n],1)
            if sym and t>=at0+step*i+0.5:
                for j in range(n):
                    if n%2: p=pts[j]; q=((pts[(j+(n+1)//2)%n][0]+pts[(j+n//2)%n][0])/2,(pts[(j+(n+1)//2)%n][1]+pts[(j+n//2)%n][1])/2)
                    else:
                        if j>=n//2: break
                        p=pts[j]; q=pts[j+n//2]
                    if n%2==0 or True:
                        ex=(q[0]-p[0],q[1]-p[1]); L=math.hypot(*ex) or 1; p2=(p[0]-ex[0]/L*28,p[1]-ex[1]/L*28); q2=(q[0]+ex[0]/L*28,q[1]+ex[1]/L*28)
                        nn=int(math.hypot(q2[0]-p2[0],q2[1]-p2[1])//22)
                        for m in range(0,nn,2): d.line([p2[0]+(q2[0]-p2[0])*m/nn,p2[1]+(q2[1]-p2[1])*m/nn,p2[0]+(q2[0]-p2[0])*(m+1)/nn,p2[1]+(q2[1]-p2[1])*(m+1)/nn],fill=RD,width=5)
            if t>=at0+step*i+0.4: _label_under(d,cx,cy+r+60,nm,GR,46)
            if sym and t>=at0+step*i+0.9: d.text((cx,cy+r+115),f'{n} lines',font=F(B,42),fill=RD,anchor='mm')
    return fn
def v_nosym(at0=0.6,step=1.5,cy=430):
    def fn(d,t,c):
        if t>=at0:
            pts=_qpts('parallelogram',W/2-420,cy,0.85); _poly(d,pts)
            d.text((W/2-420,cy+250),'parallelogram',font=F(B,46),fill=GR,anchor='mm')
            if t>=at0+0.8: d.text((W/2-420,cy+315),'no lines of symmetry',font=F(B,40),fill=RD,anchor='mm')
        if t>=at0+step:
            pts=_tripts('scalene',W/2+420,cy,1.05); _poly(d,pts)
            d.text((W/2+420,cy+250),'scalene triangle',font=F(B,46),fill=GR,anchor='mm')
            if t>=at0+step+0.8: d.text((W/2+420,cy+315),'no lines of symmetry',font=F(B,40),fill=RD,anchor='mm')
    return fn
def v_rotsym(at0=0.6,step=1.6,cy=430):
    shapes=[('square',4),('rectangle',2),('triangle',3)]
    def fn(d,t,c):
        for i,(k,o) in enumerate(shapes):
            if t<at0+step*i: continue
            cx=W/2+(i-1)*560
            if k=='square': pts=[(cx-110,cy-110),(cx+110,cy-110),(cx+110,cy+110),(cx-110,cy+110)]
            elif k=='rectangle': pts=[(cx-170,cy-90),(cx+170,cy-90),(cx+170,cy+90),(cx-170,cy+90)]
            else: pts=_reg(cx,cy,140,3)
            _poly(d,pts); d.ellipse([pts[0][0]-14,pts[0][1]-14,pts[0][0]+14,pts[0][1]+14],fill=RD)
            d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=INK)
            tt=min(1,max(0,(t-(at0+step*i+0.4))/1.0))
            if tt>0:
                a0=-120 if k=='triangle' else -90
                d.arc([cx-190,cy-190,cx+190,cy+190],a0-30 if False else 200,200+300*tt,fill=OR,width=7)
            if t>=at0+step*i+1.2: d.text((cx,cy+215),f'order {o}',font=F(B,56),fill=GR,anchor='mm')
            d.text((cx,cy-215),k,font=F(B,40),fill=MUT,anchor='mm')
    return fn

# ------------------------------------------------------------------ circles
def v_circ(kind,r_txt='5 cm',d_txt='10 cm',at0=0.6,cy=430):
    R_=215; cy_=cy
    def fn(d,t,c):
        cx=W/2; cy=cy_
        if kind=='same':
            d.ellipse([cx-R_,cy-R_,cx+R_,cy+R_],fill=FILL,outline=BL,width=8); d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=RD)
            for i in range(6):
                if t>=at0+0.7*i:
                    a=30+60*i; p=_pt((cx,cy),R_,a); d.line([cx,cy,p[0],p[1]],fill=GR,width=7); d.ellipse([p[0]-10,p[1]-10,p[0]+10,p[1]+10],fill=BL)
            if t>=at0+4.6: d.text((cx,cy+R_+65),'every point is the same distance from the centre',font=F(B,52),fill=GR,anchor='mm')
        elif kind=='ruler':
            cx=W/2-120
            d.ellipse([cx-R_,cy-R_,cx+R_,cy+R_],fill=FILL,outline=BL,width=8); d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=RD)
            if t>=at0: d.line([cx,cy,cx+R_,cy],fill=RD,width=9)
            ry=cy+R_+45
            if t>=at0+0.8:
                d.rectangle([cx-30,ry,cx+R_+60,ry+70],fill=(250,225,150),outline=INK,width=3)
                for k in range(0,11):
                    x=cx+k*R_/10*2 if False else cx+k*R_/5*0.5
                    x=cx+k*(R_/5)/1.0 if k<=5 else cx+k*(R_/5)
                for k in range(0,6):
                    x=cx+k*R_/5; d.line([x,ry,x,ry+34],fill=INK,width=4); d.text((x,ry+52),str(k),font=F(B,34),fill=INK,anchor='mm')
            if t>=at0+1.6: d.text((cx+R_+50,cy),'radius = '+r_txt,font=F(B,54),fill=RD,anchor='lm')
        elif kind=='dr':
            cx=W/2-170
            d.ellipse([cx-R_,cy-R_,cx+R_,cy+R_],fill=FILL,outline=BL,width=8); d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=INK)
            if t>=at0: d.line([cx,cy,cx+R_,cy],fill=RD,width=10); d.text((cx+R_+30,cy-45),'radius '+r_txt,font=F(B,54),fill=RD,anchor='lm')
            if t>=at0+1.4:
                d.line([cx-R_,cy+80,cx+R_,cy+80],fill=GR,width=10); _arrow_head(d,(cx+R_-40,cy+80),(cx+R_,cy+80),GR,14,10); _arrow_head(d,(cx-R_+40,cy+80),(cx-R_,cy+80),GR,14,10)
                d.text((cx+R_+30,cy+80),'diameter '+d_txt,font=F(B,54),fill=GR,anchor='lm')
        elif kind=='parts':
            cx=W/2-60; cy=cy+75
            d.ellipse([cx-R_,cy-R_,cx+R_,cy+R_],fill=FILL,outline=BL,width=12); d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=INK)
            if t>=at0: d.line([cx,cy,cx+R_*math.cos(math.radians(-40)),cy+R_*math.sin(math.radians(-40))],fill=RD,width=10); d.text((cx+R_*0.78+40,cy-R_*0.64-10),'radius',font=F(B,54),fill=RD,anchor='lm')
            if t>=at0+1.6: d.line([cx-R_,cy+40,cx+R_,cy+40],fill=GR,width=10); d.text((cx-R_-30,cy+40),'diameter',font=F(B,54),fill=GR,anchor='rm')
            if t>=at0+3.2: d.text((cx,cy-R_-50),'circumference: all the way round',font=F(B,54),fill=BL,anchor='mm')
        elif kind=='unroll':
            cx0=W/2-640; Rr=140; d.ellipse([cx0-Rr,cy-Rr,cx0+Rr,cy+Rr],fill=FILL,outline=BL,width=8)
            if t>=at0: d.line([cx0-Rr,cy,cx0+Rr,cy],fill=GR,width=8); d.text((cx0,cy+Rr+55),'diameter 10 cm',font=F(B,46),fill=GR,anchor='mm')
            D=270; x0=W/2-300; y=cy
            for k in range(3):
                if t>=at0+1.0+0.8*k:
                    d.rectangle([x0+k*D,y-65,x0+k*D+D-8,y+65],fill=FILL2,outline=BL,width=5); d.text((x0+k*D+D/2,y),'10 cm',font=F(B,50),fill=BL,anchor='mm')
            if t>=at0+3.6: d.rectangle([x0+3*D,y-65,x0+3*D+38,y+65],fill=(250,200,200),outline=RD,width=5)
            if t>=at0+4.2: d.text((x0+D*1.6,y+135),'3 diameters and a bit more: about 31.4 cm',font=F(B,50),fill=GR,anchor='mm')
    return fn
def v_turns(at0=0.6,cy=430):
    def fn(d,t,c):
        items=[(90,'right angle','quarter turn'),(180,'half turn','straight line'),(360,'full turn','all the way round')]
        for i,(deg,nm,sub) in enumerate(items):
            if t<at0+1.4*i: continue
            cx=W/2+(i-1)*560; r=140
            d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=WHITE,outline=INK,width=4)
            tt=min(1,max(0,(t-(at0+1.4*i))/0.9)); sw=deg*tt
            d.pieslice([cx-r,cy-r,cx+r,cy+r],-sw,0,fill=(190,235,205),outline=GR,width=5) if sw>0 else None
            d.line([cx,cy,cx+r,cy],fill=RD,width=6)
            if t>=at0+1.4*i+0.9: d.text((cx,cy+r+55),f'{deg}°',font=F(B,60),fill=GR,anchor='mm'); d.text((cx,cy+r+115),nm,font=F(B,40),fill=MUT,anchor='mm')
    return fn
def v_af(kind,at0=0.6,cy=480):
    def fn(d,t,c):
        cx=W/2
        if kind=='line':
            d.line([cx-520,cy+110,cx+520,cy+110],fill=INK,width=7); O=(cx,cy+110); p=_pt(O,330,70); d.line([O,p],fill=BL,width=7)
            if t>=at0: _arc(d,O,80,70,180,RD,9); _lab(d,O,150,125,'110°',RD)
            if t>=at0+1.4: _arc(d,O,110,0,70,GR,9); _lab(d,O,175,35,'70°',GR)
            if t>=at0+2.4: d.text((cx,cy+230),'110° + 70° = 180°',font=F(B,60),fill=GR,anchor='mm')
        elif kind=='point':
            O=(cx,cy-10); angs=[(100,'100°',BL),(130,'130°',OR),(130,'130°',GR)]; a=20
            for i,(deg,txt,col) in enumerate(angs):
                p=_pt(O,250,a)
                if t>=at0+0.4*i: d.line([O,p],fill=INK,width=6)
                if t>=at0+1.0*i: _arc(d,O,90+30*i,a,a+deg,col,9); _lab(d,O,175+30*i if False else 190,a+deg/2,txt,col,44)
                a+=deg
            if t>=at0+3.4: d.text((cx,cy+270),'100° + 130° + 130° = 360°',font=F(B,56),fill=GR,anchor='mm')
        elif kind=='tri':
            pts=[(cx-300,cy+130),(cx+300,cy+130),(cx-60,cy-170)]; _poly(d,pts)
            for i,(txt,col) in enumerate((('50°',BL),('60°',OR),('70°',GR))):
                if t>=at0+0.9*i:
                    p=pts[i]; q=pts[(i+1)%3]; r_=pts[(i-1)%3]
                    a1=math.degrees(math.atan2(-(q[1]-p[1]),q[0]-p[0])); a2=math.degrees(math.atan2(-(r_[1]-p[1]),r_[0]-p[0]))
                    lo,hi=sorted([a1,a2]);
                    if hi-lo>180: lo,hi=hi,lo+360
                    _arc(d,p,70,lo,hi,col,8); _lab(d,p,115,(lo+hi)/2,txt,col,40)
            if t>=at0+3.0: d.text((cx,cy+230),'50° + 60° + 70° = 180°',font=F(B,56),fill=GR,anchor='mm')
        elif kind=='quad':
            pts=[(cx-300,cy+120),(cx+280,cy+120),(cx+280,cy-130),(cx-180,cy-130)]; _poly(d,pts)
            vals=[('?',RD),('90°',BL),('90°',OR),('110°',GR)]; vals=[('70°',RD),('90°',BL),('90°',OR),('110°',GR)]
            for rank,i in enumerate([1,2,3,0]):
                txt,col=vals[i]
                if t>=at0+0.8*rank:
                    p=pts[i]; q=pts[(i+1)%4]; r_=pts[(i-1)%4]
                    a1=math.degrees(math.atan2(-(q[1]-p[1]),q[0]-p[0])); a2=math.degrees(math.atan2(-(r_[1]-p[1]),r_[0]-p[0]))
                    lo,hi=sorted([a1,a2])
                    if hi-lo>180: lo,hi=hi,lo+360
                    _arc(d,p,60,lo,hi,col,8); _lab(d,p,110,(lo+hi)/2,txt,col,38)
            if t>=at0+3.4: d.text((cx,cy+230),'70° + 90° + 90° + 110° = 360°',font=F(B,52),fill=GR,anchor='mm')
    return fn

# ------------------------------------------------------------------ 3D shapes
def v_parts(at0=0.6,cy=470):
    """a cube with a face, an edge and a vertex picked out"""
    def fn(d,t,c):
        cx=W/2; s=290; o=(130,-115)
        fr=[(cx-s/2-60,cy+s/2),(cx+s/2-60,cy+s/2),(cx+s/2-60,cy-s/2),(cx-s/2-60,cy-s/2)]; bk=[(x+o[0],y+o[1]) for x,y in fr]
        d.polygon(fr,fill=FILL); d.polygon([fr[1],bk[1],bk[2],fr[2]],fill=(255,230,170)); d.polygon([fr[3],fr[2],bk[2],bk[3]],fill=(255,240,190))
        for A in (fr,bk):
            for a,b_ in zip(A,A[1:]+A[:1]): d.line([a,b_],fill=BL,width=6)
        for a,b_ in zip(fr,bk): d.line([a,b_],fill=BL,width=6)
        if t>=at0: d.polygon(fr,fill=(190,235,205)); d.line(fr+[fr[0]],fill=GR,width=9); d.text((cx-60,cy),'face',font=F(B,52),fill=GR,anchor='mm')
        if t>=at0+1.4: d.line([fr[2],bk[2]],fill=RD,width=14); mx=(fr[2][0]+bk[2][0])/2; d.text((mx+95,(fr[2][1]+bk[2][1])/2-20),'edge',font=F(B,52),fill=RD,anchor='lm')
        if t>=at0+2.8: p=bk[1]; d.ellipse([p[0]-20,p[1]-20,p[0]+20,p[1]+20],fill=OR); d.text((p[0]+40,p[1]+10),'vertex',font=F(B,52),fill=OR,anchor='lm')
    return fn
def _scaled(fn,sc,src_cx,src_cy,dst_cx,dst_cy,hw=340,hh=240):
    from PIL import Image,ImageDraw
    def g(d,t,c):
        layer=Image.new('RGBA',(W,H),(0,0,0,0)); ld=ImageDraw.Draw(layer); ld._image=layer
        fn(ld,t,c)
        crop=layer.crop((int(src_cx-hw),int(src_cy-hh),int(src_cx+hw),int(src_cy+hh))).resize((int(2*hw*sc),int(2*hh*sc)),Image.LANCZOS)
        d._image.paste(crop,(int(dst_cx-hw*sc),int(dst_cy-hh*sc)),crop)
    return g
def v_solid2(kind,counts=True,check=False,at0=0.6,cy=505):
    inner=_scaled(v_solid(kind,at0=at0,cy=450,counts=False),1.5,W/2,450,W/2,cy)
    F_,E_,V_={'cube':(6,12,8),'prism':(5,9,6),'pyramid':(5,8,5)}[kind]
    def fn(d,t,c):
        inner(d,t,c)
        if counts and t>=at0 and not (check and t>=at0+3.6):
            for i,(lab_,v_) in enumerate((('faces',F_),('edges',E_),('vertices',V_))):
                if t>=at0+0.8*i+0.4: d.text((W/2-440+440*i,cy+265),f'{v_} {lab_}',font=F(B,58),fill=[BL,GR,RD][i],anchor='mm')
        if check and t>=at0+3.6: d.text((W/2,cy+265),f'{F_} + {V_} − {E_} = {F_+V_-E_}',font=F(B,66),fill=GR,anchor='mm')
    return fn
def v_nets(at0=0.6,cy=430):
    return v_net('cross',at0=at0,cy=cy,s=130,nums=True)

# ------------------------------------------------------------------ data
def v_tcount(at0=0.5,cy=385,step=0.6):
    """counting 1..10 in tallies (fifth line crosses), then groups of five up to 50"""
    def fn(d,t,c):
        sp=58; gp=4*sp+190; x0=W/2-gp/2-2*sp
        for k in range(10):
            g,j=divmod(k,5); tt=at0+step*k
            if t<tt: continue
            gx=x0+g*gp
            if j<4:
                d.line([gx+j*sp,cy-58,gx+j*sp,cy+58],fill=INK,width=12); d.text((gx+j*sp,cy+105),str(5*g+j+1),font=F(B,50),fill=BL,anchor='mm')
            else:
                d.line([gx-20,cy+40,gx+3*sp+20,cy-40],fill=RD,width=12); d.text((gx+4*sp+30,cy),str(5*g+5),font=F(B,60),fill=RD,anchor='mm')
        base=at0+step*10+0.5
        for g in range(10):
            tt=base+0.5*g
            if t<tt: continue
            gx=W/2-780+g*172; y=cy+300
            for j in range(4): d.line([gx+j*30,y-45,gx+j*30,y+45],fill=INK,width=8)
            d.line([gx-12,y+32,gx+102,y-32],fill=RD,width=8)
            d.text((gx+45,y+90),str(5*(g+1)),font=F(B,48),fill=BL,anchor='mm')
    return fn
def v_survey(at0=0.6):
    def fn(d,t,c):
        d.rounded_rectangle([W/2-640,250,W/2+640,360],radius=24,fill=WHITE,outline=BL,width=5)
        d.text((W/2,305),'How many hours of sport each week?',font=F(B,52),fill=INK,anchor='mm')
        opts=['0 to 1','2 to 3','4 or more']
        for i,o in enumerate(opts):
            if t>=at0+0.8*i:
                x=W/2+(i-1)*440; d.rounded_rectangle([x-190,430,x+190,540],radius=20,fill=(220,245,230),outline=GR,width=5); d.text((x,485),o,font=F(B,50),fill=INK,anchor='mm')
        if t>=at0+3.0:
            d.text((W/2,610),'Not clear:',font=F(B,44),fill=RD,anchor='mm')
            for i,o in enumerate(['0 to 2','2 to 4']):
                x=W/2+(i*2-1)*220; d.rounded_rectangle([x-190,650,x+190,730],radius=20,fill=(252,226,226),outline=RD,width=5); d.text((x,690),o,font=F(B,46),fill=INK,anchor='mm')
            d.text((W/2,775),'2 fits in both!',font=F(B,44),fill=RD,anchor='mm')
    return fn
def v_axes(at0=0.6):
    inner=v_bars([6,9,4,7],['Mon','Tue','Wed','Thu'],ymax=10,unit=2,base=590,h=270,at0=at0,step=0.3)
    def fn(d,t,c):
        inner(d,t,c)
        if t>=at0+1.8: d.text((W/2+30,690),'bottom axis: the groups',font=F(B,46),fill=BL,anchor='mm')
        if t>=at0+3.2: d.text((190,440),'side axis:\nthe amounts',font=F(B,44),fill=RD,anchor='mm',align='center')
    return fn
def v_scale(at0=0.6):
    inner=v_bars([6,9,4,7],['Mon','Tue','Wed','Thu'],ymax=10,unit=2,base=590,h=270,at0=at0,step=0.3)
    def fn(d,t,c):
        inner(d,t,c)
        x=1670
        if t>=at0+1.8:
            y1=590; y2=590-270*2/10; _arrow_head(d,(x,y1),(x,y2),RD,12,8)
            d.text((x+25,(y1+y2)/2),'+2',font=F(B,50),fill=RD,anchor='lm')
        if t>=at0+3.0: d.text((W/2,700),'each step goes up by 2',font=F(B,50),fill=GR,anchor='mm')
    return fn
def v_choose(at0=0.6,step=1.7,cy=430):
    def fn(d,t,c):
        # bar
        if t>=at0:
            x0=W/2-700; base=cy+130
            for i,h in enumerate((90,170,120,200)): d.rectangle([x0+i*70,base-h,x0+i*70+50,base],fill=BL)
            d.line([x0-15,base,x0+290,base],fill=INK,width=5); d.line([x0-15,base-230,x0-15,base],fill=INK,width=5)
            d.text((x0+130,base+60),'Bar chart',font=F(B,48),fill=BL,anchor='mm'); d.text((x0+130,base+112),'compare groups',font=F(B,38),fill=MUT,anchor='mm')
        if t>=at0+step:
            x0=W/2-130; base=cy+130; pts=[(x0+i*90,base-v) for i,v in enumerate((60,110,90,190,160))]
            d.line([x0-15,base,x0+390,base],fill=INK,width=5); d.line([x0-15,base-230,x0-15,base],fill=INK,width=5)
            d.line(pts,fill=RD,width=8,joint='curve')
            for p in pts: d.ellipse([p[0]-9,p[1]-9,p[0]+9,p[1]+9],fill=RD)
            d.text((x0+190,base+60),'Line graph',font=F(B,48),fill=RD,anchor='mm'); d.text((x0+190,base+112),'change over time',font=F(B,38),fill=MUT,anchor='mm')
        if t>=at0+2*step:
            cx=W/2+560; cyy=cy
            d.pieslice([cx-120,cyy-120,cx+120,cyy+120],-90,30,fill=GR); d.pieslice([cx-120,cyy-120,cx+120,cyy+120],30,150,fill=OR); d.pieslice([cx-120,cyy-120,cx+120,cyy+120],150,270,fill=PU)
            d.text((cx,cy+190),'Pie chart',font=F(B,48),fill=GR,anchor='mm'); d.text((cx,cy+242),'parts of a whole',font=F(B,38),fill=MUT,anchor='mm')
    return fn
def v_linegraph(at0=0.6):
    def fn(d,t,c):
        x0=W/2-520; y0=640; w=1040; h=330
        d.line([x0,y0,x0+w,y0],fill=INK,width=5); d.line([x0,y0-h,x0,y0],fill=INK,width=5)
        for g in range(0,21,5):
            y=y0-h*g/20; d.line([x0,y,x0+w,y],fill=(205,215,235),width=2); d.text((x0-20,y),str(g),font=F(B,34),fill=MUT,anchor='rm')
        d.text((x0-20,y0-h-34),'°C',font=F(B,34),fill=MUT,anchor='rm')
        times=['9 am','10','11','12 noon']; vals=[12,14,16,18]
        pts=[(x0+120+i*270,y0-h*v/20) for i,v in enumerate(vals)]
        for i,tx in enumerate(times): d.text((pts[i][0],y0+40),tx,font=F(B,34),fill=INK,anchor='mm')
        for i in range(4):
            if t>=at0+0.7*i:
                if i>0: d.line([pts[i-1],pts[i]],fill=RD,width=8)
                p=pts[i]; d.ellipse([p[0]-12,p[1]-12,p[0]+12,p[1]+12],fill=RD); d.text((p[0],p[1]-36),f'{vals[i]}°',font=F(B,38),fill=INK,anchor='mm')
        if t>=at0+3.2: d.text((W/2,780),'up 6 degrees: the line goes up',font=F(B,48),fill=GR,anchor='mm')
    return fn
def v_cards(nums,order=None,hi=(),hi2=(),at0=0.6,step=0.4,sort_at=None,arrow=None,y=440,fs=70,mean=None,note_=None,note_at=None,cw=140):
    n=len(nums); sp=min(cw+30,1700//n); x0=W/2-sp*(n-1)/2
    srt=sorted(nums)
    def fn(d,t,c):
        for i in range(n):
            if t<at0+step*i: continue
            v=nums[i]
            # position: sorted position after sort_at
            if sort_at is not None:
                k=sorted(range(n),key=lambda j:(nums[j],j)).index(i); tt=min(1,max(0,(t-sort_at)/1.0)); tt=1-(1-tt)**3
                x=x0+sp*(i+(k-i)*tt)
            else: x=x0+sp*i
            col=FILL
            if i in hi and (sort_at is None or t>=sort_at+1.2) : col=(190,235,205)
            if i in hi2 and (sort_at is None or t>=sort_at+1.2): col=(250,200,200)
            d.rounded_rectangle([x-cw/2,y-65,x+cw/2,y+65],radius=16,fill=col,outline=BL,width=5)
            d.text((x,y),str(v),font=F(B,fs),fill=INK,anchor='mm')
        if arrow and t>=(arrow[0]):
            d.text((W/2,y+170),arrow[1],font=F(B,54),fill=GR,anchor='mm')
        if note_ and t>=(note_at or 0): d.text((W/2,y+250),note_,font=F(B,50),fill=GR,anchor='mm')
    return fn
def v_level(vals=(4,6,8),mean=6,at0=0.6,step=0.6,base=640,unit=48,eq=None):
    n=len(vals); sp=min(260,1500//n); bw=int(sp*0.68); x0=W/2-sp*(n-1)/2
    def fn(d,t,c):
        d.line([x0-bw,base,x0+sp*(n-1)+bw,base],fill=INK,width=5)
        for i,v in enumerate(vals):
            if t<at0+step*i: continue
            x=x0+sp*i; h=v*unit; tt=min(1,max(0,(t-(at0+step*i))/0.5)); d.rectangle([x-bw/2,base-h*tt,x+bw/2,base],fill=BL)
            if tt>=1: d.text((x,base-h-30),str(v),font=F(B,46),fill=INK,anchor='mm')
        tl=at0+step*n+0.8
        if t>=tl:
            y=base-mean*unit; d.line([x0-bw,y,x0+sp*(n-1)+bw,y],fill=RD,width=7)
            d.text((x0+sp*(n-1)+bw+20,y-34),f'mean {mean}',font=F(B,46),fill=RD,anchor='lm') if x0+sp*(n-1)+bw+250<W else d.text((x0-bw,y-38),f'mean {mean}',font=F(B,46),fill=RD,anchor='lm')
        if eq and t>=tl+1.0: d.text((W/2,base+75),eq,font=F(B,58),fill=GR,anchor='mm')
    return fn
def v_bag(red=3,blue=5,hl='red',at0=0.6,step=0.3,notq=False):
    n=red+blue
    def fn(d,t,c):
        cx=W/2; cy=390
        d.rounded_rectangle([cx-480,cy-175,cx+480,cy+175],radius=70,fill=(250,240,220),outline=(180,140,90),width=8)
        pos=[(cx-360+(i%4)*240+(60 if (i//4)%2 else 0),cy-85+(i//4)*170) for i in range(n)]
        for i in range(n):
            if t<at0+step*i: continue
            col=RD if i<red else BL; x,y=pos[i]; d.ellipse([x-58,y-58,x+58,y+58],fill=col,outline=WHITE,width=4)
        tt=at0+step*n+0.4
        if t>=tt: d.text((cx,cy+222),f'{red} red out of {n} counters',font=F(B,54),fill=RD,anchor='mm')
        if t>=tt+1.2: d.text((cx,cy+282),f'probability of red = {red}/{n}',font=F(B,58),fill=GR,anchor='mm')
        if notq and t>=tt+2.6: d.text((cx,cy+340),f'not red = {blue}/{n}',font=F(B,54),fill=BL,anchor='mm')
    return fn
def v_dice(at0=0.6,step=0.4):
    def fn(d,t,c):
        for i in range(6):
            if t<at0+step*i: continue
            x=W/2+(i-2.5)*260; y=420; ev=(i+1)%2==0
            d.rounded_rectangle([x-100,y-100,x+100,y+100],radius=30,fill=(220,245,230) if ev else FILL,outline=GR if ev else BL,width=7)
            pips={1:[(0,0)],2:[(-48,-48),(48,48)],3:[(-48,-48),(0,0),(48,48)],4:[(-48,-48),(48,-48),(-48,48),(48,48)],5:[(-48,-48),(48,-48),(0,0),(-48,48),(48,48)],6:[(-48,-54),(48,-54),(-48,0),(48,0),(-48,54),(48,54)]}[i+1]
            for px,py in pips: d.ellipse([x+px-17,y+py-17,x+px+17,y+py+17],fill=INK)
        tt=at0+step*6+0.4
        if t>=tt: d.text((W/2,640),'3 even numbers out of 6 outcomes',font=F(B,56),fill=GR,anchor='mm')
        if t>=tt+1.4: d.text((W/2,730),'3/6 = 1/2',font=F(B,76),fill=GR,anchor='mm')
    return fn
def v_tw(rows,cells,hdr=('Walk','Bus','Total'),hide=None,t_ans=4.0,at0=0.6,y0=330,cw=300,rh=120,fs=60):
    nc=len(hdr); x0=W/2-cw*(nc+1)/2
    def fn(d,t,c):
        for j,hh in enumerate(hdr): d.text((x0+cw*(j+1.5),y0),hh,font=F(B,fs-8),fill=BL,anchor='mm')
        k=0
        for i,rn in enumerate(rows):
            y=y0+rh*(i+1); d.text((x0+cw/2,y),rn,font=F(B,fs-8),fill=BL,anchor='mm')
            for j in range(nc):
                x=x0+cw*(j+1.5); d.rectangle([x-cw/2,y-rh/2,x+cw/2,y+rh/2],outline=INK,width=3)
                if t>=at0+0.12*k:
                    if hide==(i,j) and t<at0+t_ans: d.text((x,y),'?',font=F(B,fs),fill=RD,anchor='mm')
                    else: d.text((x,y),str(cells[i][j]),font=F(B,fs),fill=GR if hide==(i,j) else INK,anchor='mm')
                k+=1
        d.rectangle([x0,y0-rh/2,x0+cw*(nc+1),y0+rh/2],outline=INK,width=3)
    return fn
def v_pwords(at0=0.6,step=1.0,y=520):
    items=[('impossible','a dice shows 7'),('unlikely','win a raffle'),('even chance','a coin lands heads'),('likely','rain in Scotland'),('certain','Monday comes before Tuesday')]
    def fn(d,t,c):
        x0,x1=W/2-720,W/2+720; d.line([x0,y,x1,y],fill=INK,width=8)
        for i,(l,ex) in enumerate(items):
            if t<at0+step*i: continue
            x=x0+(x1-x0)*i/4; d.line([x,y-20,x,y+20],fill=INK,width=7); d.ellipse([x-16,y-16,x+16,y+16],fill=[RD,OR,BL,GR,PU][i])
            d.text((x,y+70),l,font=F(B,48),fill=[RD,OR,BL,GR,PU][i],anchor='mm')
            if t>=at0+step*i+0.3:
                w=ex.split(); h=(len(w)+1)//2; ls=[' '.join(w[:h]),' '.join(w[h:])] if len(w)>2 else [ex]
                for k,ln in enumerate(ls): d.text((x,y-85-30*(len(ls)-1-k)),ln,font=F(B,34),fill=INK,anchor='mm')
    return fn
def v_pscale(at0=0.6,step=1.2,y=520):
    marks=[(0,'0','impossible'),(0.5,'1/2','even chance'),(1,'1','certain')]
    def fn(d,t,c):
        x0,x1=W/2-720,W/2+720; d.line([x0,y,x1,y],fill=INK,width=8)
        for i,(v,l,w) in enumerate(marks):
            if t<at0+step*i: continue
            x=x0+(x1-x0)*v; d.line([x,y-24,x,y+24],fill=INK,width=8); d.ellipse([x-18,y-18,x+18,y+18],fill=[RD,BL,GR][i])
            d.text((x,y-100),l,font=F(B,76),fill=[RD,BL,GR][i],anchor='mm'); d.text((x,y+85),w,font=F(B,46),fill=INK,anchor='mm')
        if t>=at0+3*step: d.text((W/2,y+210),'the closer to 1, the more likely',font=F(B,52),fill=GR,anchor='mm')
    return fn

# ---------------- topic 1 visuals (place value, decimals, rounding)
def _ap(t,a,d=0.4):
    k=max(0.0,min(1.0,(t-a)/d)); return 1-(1-k)**3
GRPC=[(43,95,217),(235,140,20),(22,160,96)]
def v_pvh(num,at0=0.6,step=0.5,vals=False,comma=None,words=None,hi=None,mark0=False,hv=None,y=470,bw=128):
    """place value chart: group headers (Millions/Thousands/Ones), digits drop in, commas, words under each group"""
    n=len(num); gap=16; tot=n*(bw+gap)-gap; x0=W/2-tot/2+bw/2
    grp=[(n-1-i)//3 for i in range(n)]          # 0=ones group,1=thousands,2=millions
    gname=['Ones','Thousands','Millions']; ng=max(grp)+1
    def fn(d,t,c):
        for g in range(ng):
            idx=[i for i in range(n) if grp[i]==g]; xa=x0+idx[0]*(bw+gap)-bw/2; xb=x0+idx[-1]*(bw+gap)+bw/2
            col=GRPC[(ng-1-g)%3] if ng<3 else GRPC[[2,1,0][g]]
            if _ap(t,0.2)>0:
                d.rounded_rectangle([xa,y-175,xb,y-120],radius=14,fill=mix_(col)); d.text(((xa+xb)/2,y-148),gname[g],font=F(B,31),fill=col,anchor='mm')
        for i,dg in enumerate(num):
            cx=x0+i*(bw+gap); a=at0+step*i; p=_ap(t,a,0.4)
            col=GRPC[[2,1,0][grp[i]]] if ng==3 else GRPC[[1,2][0] if False else (0 if grp[i]==ng-1 else (1 if grp[i]==ng-2 else 2))]
            if p<=0: continue
            yy=y-int(60*(1-p)); on=(hi==i)
            d.rounded_rectangle([cx-bw/2,yy-bw*0.6,cx+bw/2,yy+bw*0.6],radius=16,fill=GOLD if on or (mark0 and dg=='0') and False else WHITE,outline=col,width=6)
            if mark0 and dg=='0': d.rounded_rectangle([cx-bw/2,yy-bw*0.6,cx+bw/2,yy+bw*0.6],radius=16,fill=(255,226,226),outline=RC,width=6)
            if on: d.rounded_rectangle([cx-bw/2,yy-bw*0.6,cx+bw/2,yy+bw*0.6],radius=16,fill=GOLD,outline=col,width=6)
            d.text((cx,yy),dg,font=F(B,92),fill=INK,anchor='mm')
            if vals and int(dg)>0 and t>=a+0.35:
                v=int(dg)*10**(n-1-i); d.text((cx,y+135+(60 if i%2 else 0)),f"{v:,}",font=F(B,38 if n>6 else 42),fill=GREEN,anchor='mm')
        if comma is not None and t>=comma:
            for g in range(1,ng):
                i=[k for k in range(n) if grp[k]==g][0]; i-=0; xc=x0+(n-1-(g*3)+0.0)*0
            for g in range(ng-1):
                idx=[k for k in range(n) if grp[k]==g]; xc=x0+idx[0]*(bw+gap)-gap/2-1
                d.text((xc,y+bw*0.5),',',font=F(B,110),fill=RC,anchor='mm')
        if words:
            for g,(txt,wt) in enumerate(words):
                if t<wt: continue
                ge=ng-1-g; idx=[k for k in range(n) if grp[k]==ge]; xc=x0+(idx[0]+idx[-1])/2*(bw+gap)
                col=GRPC[[2,1,0][ge]] if ng==3 else GRPC[0 if ge==ng-1 else (1 if ge==ng-2 else 2)]
                d.text((xc,y+185),txt,font=F(B,38),fill=col,anchor='mm')
        if hv and t>=hv[1]: d.text((W/2,y+230),hv[0],font=F(B,60),fill=GREEN,anchor='mm')
    return fn
def mix_(c,k=0.18): return tuple(int(255+(c[i]-255)*k) for i in range(3))
def v_pvd(num,at0=0.6,step=0.6,vals=None,words=None,y=470):
    """decimal chart: ones . tenths hundredths thousandths"""
    wh,fr=num.split('.'); heads=(['tens','ones'] if len(wh)==2 else ['ones'])[-len(wh):]+['tenths','hundredths','thousandths'][:len(fr)]
    digs=list(wh)+list(fr); n=len(digs); bw=250; gap=10; pw=60
    tot=n*(bw+gap)-gap+pw; x0=W/2-tot/2+bw/2
    pos=[x0+i*(bw+gap)+(pw if i>=len(wh) else 0) for i in range(n)]
    def fn(d,t,c):
        for i,(dg,hd) in enumerate(zip(digs,heads)):
            a=at0+step*i; p=_ap(t,a,0.4); col=BL if i<len(wh) else [OR,GR,PU][min(i-len(wh),2)]
            if _ap(t,0.2)>0: d.text((pos[i],y-120),hd,font=F(B,38),fill=col,anchor='mm')
            if p<=0: continue
            yy=y-int(50*(1-p)); d.rounded_rectangle([pos[i]-65,yy-70,pos[i]+65,yy+70],radius=16,fill=WHITE,outline=col,width=6); d.text((pos[i],yy),dg,font=F(B,100),fill=INK,anchor='mm')
            if i==len(wh)-1: d.ellipse([pos[i]+bw/2-2,y+40,pos[i]+bw/2+22,y+64],fill=INK)
            if vals and i<len(vals) and vals[i] and t>=a+0.4: d.text((pos[i],y+125),vals[i],font=F(B,44),fill=GREEN,anchor='mm')
        if words:
            for k,(txt,wt) in enumerate(words):
                if t>=wt:
                    d.text((W/2,y+210),txt,font=F(B,54),fill=BL,anchor='mm')
    return fn
def _sq(d,cx,cy,sz,n,m,shade,col=GR):
    x0=cx-sz/2; y0=cy-sz/2; w=sz/m; h=sz/n
    for r in range(n):
        for c_ in range(m):
            if (r,c_) in shade: d.rectangle([x0+c_*w,y0+r*h,x0+(c_+1)*w,y0+(r+1)*h],fill=col)
    for r in range(n+1): d.line([x0,y0+r*h,x0+sz,y0+r*h],fill=INK,width=3)
    for c_ in range(m+1): d.line([x0+c_*w,y0,x0+c_*w,y0+sz],fill=INK,width=3)
def v_dp3(at0=0.6,step=1.6):
    def fn(d,t,c):
        spec=[('tenth',[(r,0) for r in [0]],10,1,'0.1','1/10'),('hundredth',[(0,0)],10,10,'0.01','1/100'),('thousandth',[(0,0)],10,1,'0.001','1/1,000')]
        for k,(nm,sh,n,m,dec,fr) in enumerate(spec):
            a=at0+step*k
            if t<a: continue
            cx=330+k*630; cy=450
            p=_ap(t,a,0.5)
            if k==0: _sq(d,cx,cy,380,10,1,{(0,0)})
            elif k==1: _sq(d,cx,cy,380,10,10,{(0,0)})
            else:
                _sq(d,cx,cy,380,10,1,{(4,0)})
                d.text((cx,cy-225),'one hundredth cut in 10',font=F(B,34),fill=GREY_,anchor='mm')
            d.text((cx,cy+255),dec,font=F(B,64),fill=[OR,GR,PU][k],anchor='mm'); d.text((cx,cy+325),fr,font=F(B,50),fill=INK,anchor='mm')
            d.text((cx,cy-225) if k<2 else (cx,cy-260),nm+'s' if False else '',font=F(B,30),fill=INK,anchor='mm')
    return fn
GREY_=(90,100,130)
def v_same3(at0=0.6,step=1.5):
    def fn(d,t,c):
        spec=[(10,1,{(r,0) for r in range(5)},'0.5','5 tenths'),(10,10,{(r,cc) for r in range(5) for cc in range(10)},'0.50','50 hundredths'),(10,10,{(r,cc) for r in range(5) for cc in range(10)},'0.500','500 thousandths')]
        for k,(n,m,sh,lab,sub) in enumerate(spec):
            a=at0+step*k
            if t<a: continue
            cx=330+k*630; cy=450; _sq(d,cx,cy,380,n,m,sh,[GR,OR,PU][k])
            d.text((cx,cy+255),lab,font=F(B,64),fill=[GR,OR,PU][k],anchor='mm'); d.text((cx,cy+325),sub,font=F(B,40),fill=INK,anchor='mm')
    return fn
def v_rule5(at0=0.6,step=2.2):
    def fn(d,t,c):
        bw=130; gap=16; x0=W/2-(10*(bw+gap)-gap)/2+bw/2; y=470
        for i in range(10):
            cx=x0+i*(bw+gap); up=i>=5
            on = t>=at0 if up else t>=at0+step
            col=OR if up else GR
            d.rounded_rectangle([cx-bw/2,y-bw/2,cx+bw/2,y+bw/2],radius=16,fill=mix_(col,0.35) if on else WHITE,outline=col if on else INK,width=6); d.text((cx,y),str(i),font=F(B,76),fill=INK,anchor='mm')
        if t>=at0:
            xa=x0+5*(bw+gap)-bw/2; xb=x0+9*(bw+gap)+bw/2; d.line([xa,y+105,xb,y+105],fill=OR,width=8); d.text(((xa+xb)/2,y+170),'5 or more: round up',font=F(B,54),fill=OR,anchor='mm')
        if t>=at0+step:
            xa=x0-bw/2; xb=x0+4*(bw+gap)+bw/2; d.line([xa,y+105,xb,y+105],fill=GR,width=8); d.text(((xa+xb)/2,y+170),'4 or less: stay',font=F(B,54),fill=GR,anchor='mm')
    return fn
def v_look(num,pi,ri,at0=0.6,step=1.8):
    n=len(num); bw=140; gap=16; x0=W/2-(n*(bw+gap)-gap)/2+bw/2; y=460
    def fn(d,t,c):
        for i,dg in enumerate(num):
            cx=x0+i*(bw+gap); on=(i==pi and t>=at0) or (i==ri and t>=at0+step)
            col=BL if i==pi else (OR if i==ri else INK)
            d.rounded_rectangle([cx-bw/2,y-bw/2,cx+bw/2,y+bw/2],radius=16,fill=(GOLD if on else WHITE),outline=col,width=6 if on else 4); d.text((cx,y),dg,font=F(B,88),fill=INK,anchor='mm')
        if t>=at0:
            cx=x0+pi*(bw+gap); d.text((cx,y-130),'round here',font=F(B,44),fill=BL,anchor='mm'); d.line([cx,y-100,cx,y-bw/2-6],fill=BL,width=6)
        if t>=at0+step:
            cx=x0+ri*(bw+gap); d.text((cx,y+150),'look here',font=F(B,44),fill=OR,anchor='mm'); d.line([cx,y+120,cx,y+bw/2+6],fill=OR,width=6)
    return fn

# ---------------- generic figures for topics 2-13
def v_lists(rows,common=(),hl=None,at0=0.6,step=1.4,y0=380,gap=150,fs=54):
    """rows: [(label,[numbers])]; common numbers turn gold after the rows are shown; hl: one number ringed"""
    def fn(d,t,c):
        for r,(lab,vals) in enumerate(rows):
            if t<at0+step*r: continue
            y=y0+gap*r; d.text((W/2-640,y),lab,font=F(B,46),fill=BL if r==0 else OR,anchor='mm')
            for k,v in enumerate(vals):
                x=W/2-500+k*150; on=v in common and t>=at0+step*len(rows)
                d.rounded_rectangle([x-60,y-45,x+60,y+45],radius=14,fill=GOLD if on else WHITE,outline=BL if r==0 else OR,width=5); d.text((x,y),str(v),font=F(B,fs),fill=INK,anchor='mm')
        if hl is not None and t>=at0+step*len(rows)+1.4:
            for r,(lab,vals) in enumerate(rows):
                if hl in vals:
                    x=W/2-500+vals.index(hl)*150; y=y0+gap*r; d.rounded_rectangle([x-68,y-53,x+68,y+53],radius=18,outline=GR,width=9)
    return fn
def v_rbar(parts,total=None,at0=0.6,step=0.9,unit=170,y=420):
    """ratio bar: coloured boxes (counters) for each part"""
    def fn(d,t,c):
        n=sum(p for _,p in parts); x=W/2-n*unit/2; k=0
        for j,(lab,p) in enumerate(parts):
            if t>=at0+step*j:
                col=[BL,RD,GR,OR][j%4]
                for q in range(p):
                    xx=x+(k+q)*unit; d.rounded_rectangle([xx+5,y-60,xx+unit-5,y+60],radius=14,fill=mix_(col,0.35),outline=col,width=6)
                d.text((x+(k+p/2)*unit,y+110),f'{lab}: {p}',font=F(B,48),fill=col,anchor='mm')
            k+=p
        if total and t>=at0+step*len(parts)+0.5:
            d.line([x,y-100,x+n*unit,y-100],fill=INK,width=6); d.text((W/2,y-140),total,font=F(B,52),fill=INK,anchor='mm')
    return fn
def v_triarea(bs=8,hs=5,at0=0.6,step=1.5):
    def fn(d,t,c):
        u=75; x0=W/2-bs*u/2; y1=620; y0=y1-hs*u
        d.rectangle([x0,y0,x0+bs*u,y1],outline=MUT,width=4)
        if t>=at0+step:
            d.polygon([(x0,y1),(x0+bs*u,y1),(x0,y0)],fill=mix_(GR,0.45),outline=GR)
        else: d.polygon([(x0,y1),(x0+bs*u,y1),(x0,y0)],fill=(255,247,222),outline=BL)
        d.line([x0,y1,x0+bs*u,y1],fill=BL,width=7); d.line([x0,y0,x0,y1],fill=RC,width=7)
        d.text((W/2,y1+45),f'base {bs} cm',font=F(B,40),fill=BL,anchor='mm'); d.text((x0-30,(y0+y1)/2),f'height {hs} cm',font=F(B,40),fill=RC,anchor='rm')
        d.rectangle([x0,y1-30,x0+30,y1],outline=INK,width=4)
        if t>=at0+step: d.text((x0+bs*u+40,(y0+y1)/2),'half of the rectangle',font=F(B,38),fill=GR,anchor='lm')
    return fn
def v_lshape(at0=0.6,step=1.6):
    def fn(d,t,c):
        u=72; x0=W/2-330; y0=310
        A=[x0,y0,x0+6*u,y0+4*u]; Bq=[x0,y0+4*u,x0+3*u,y0+6*u]
        d.rectangle(A,fill=mix_(BL,0.3),outline=BL,width=6); d.rectangle(Bq,fill=mix_(OR,0.35),outline=OR,width=6)
        d.text(((A[0]+A[2])/2,(A[1]+A[3])/2),'6 × 4 = 24',font=F(B,44),fill=BL,anchor='mm')
        if t>=at0+step: d.text(((Bq[0]+Bq[2])/2,(Bq[1]+Bq[3])/2),'3 × 2 = 6',font=F(B,34),fill=OR,anchor='mm')
        if t>=at0+2*step: d.text((x0+6*u+60,y0+240),'24 + 6 = 30 cm²',font=F(B,54),fill=GR,anchor='lm')
    return fn
def v_ftree(n=60,at0=0.6,step=1.0,primes=False):
    nodes=[(540,0,'60',None),(380,1,'6',0),(700,1,'10',0),(300,2,'2',1),(460,2,'3',1),(620,2,'2',2),(780,2,'5',2)]
    def fn(d,t,c):
        for k,(x,l,tx,par) in enumerate(nodes):
            if t<at0+step*[0,1,1,2,2,3,3][k]*1.0: continue
            X=W/2-540+x; Y=370+l*170
            if par is not None:
                px,pl,_,_=nodes[par]; d.line([W/2-540+px,370+pl*170+45,X,Y-45],fill=INK,width=5)
            pr=tx in ('2','3','5'); on=pr and primes and t>=at0+4.2
            d.ellipse([X-48,Y-48,X+48,Y+48],fill=GOLD if (pr and (primes or True) and t>=at0+step*3) else WHITE,outline=GR if pr else BL,width=6); d.text((X,Y),tx,font=F(B,54),fill=INK,anchor='mm')
    return fn
def v_xy(pts,rng=5,cell=56,cy=520,at0=0.6,step=1.2,mirror=None,quad=False,path=True,fs=34):
    """coordinate grid; pts [(x,y,label,col)] appear in turn with an across-then-up path; mirror 'x'|'y'"""
    def fn(d,t,c):
        x0=W/2; X=lambda v:x0+v*cell; Y=lambda v:cy-v*cell
        for i in range(-rng,rng+1):
            d.line([X(i),Y(-rng),X(i),Y(rng)],fill=(205,215,238),width=2); d.line([X(-rng),Y(i),X(rng),Y(i)],fill=(205,215,238),width=2)
        d.line([X(-rng),Y(0),X(rng),Y(0)],fill=INK,width=5); d.line([X(0),Y(-rng),X(0),Y(rng)],fill=INK,width=5)
        for i in range(-rng,rng+1):
            if i: d.text((X(i),Y(0)+22),str(i).replace('-','−'),font=F(B,24),fill=MUT,anchor='mm'); d.text((X(0)-24,Y(i)),str(i).replace('-','−'),font=F(B,24),fill=MUT,anchor='mm')
        d.text((X(rng)+30,Y(0)),'x',font=F(B,34),fill=INK,anchor='mm'); d.text((X(0),Y(rng)-28),'y',font=F(B,34),fill=INK,anchor='mm')
        if quad:
            for (qx,qy,tx) in ((2.7,2.7,'+ +'),(-2.7,2.7,'− +'),(-2.7,-2.7,'− −'),(2.7,-2.7,'+ −')): d.text((X(qx),Y(qy)),tx,font=F(B,54),fill=mix_(BL,0.5),anchor='mm')
        if mirror=='y': d.line([X(0),Y(-rng),X(0),Y(rng)],fill=RC,width=9)
        if mirror=='x': d.line([X(-rng),Y(0),X(rng),Y(0)],fill=RC,width=9)
        for i,(px,py,lab,col) in enumerate(pts):
            a=at0+step*i
            if t<a: continue
            col=col or BL
            if path:
                q=_ap(t,a,0.6); d.line([X(0),Y(0),X(0)+(X(px)-X(0))*min(1,q*2),Y(0)],fill=col,width=6)
                if q>0.5: d.line([X(px),Y(0),X(px),Y(0)+(Y(py)-Y(0))*min(1,(q-0.5)*2)],fill=col,width=6)
            if _ap(t,a+0.5)>0:
                d.ellipse([X(px)-14,Y(py)-14,X(px)+14,Y(py)+14],fill=col)
                d.text((X(px)+(24 if px>=0 else -24),Y(py)-30),lab,font=F(B,fs+6),fill=col,anchor='lm' if px>=0 else 'rm')
    return fn

# ------------------------------------------------------------------ overrides
OV={}
def _o(T,n,**k): OV[(str(T),n)]=k

# ---- topic 7 (shapes)
_o(7,1,
   R1=(BOTH_(v_polyq(),cap('a polygon: closed, straight sides',at=5.6)),),
   R2=(BOTH_(v_lines('parallel'),),),
   L1=(v_tris3(),None),
   L2=(v_quads(['rectangle','square'],['rectangle','square'],step=1.8,sub=['4 right angles','4 equal sides too']),None),
   L3=(v_quads(['parallelogram','rhombus'],['parallelogram','rhombus'],step=1.8,sub=['2 pairs parallel','4 equal sides too']),None),
   L4=(v_quads(['trapezium','kite'],['trapezium','kite'],step=1.8,sub=['1 pair parallel','2 pairs of equal sides']),None))
_o(7,2,
   R1=(v_circ('same'),),
   R2=(v_circ('ruler'),),
   L1=(v_circ('parts'),None),
   L2=(v_circ('dr','5 cm','10 cm'),None),
   L3=(v_circ('dr','6 cm','12 cm'),None),
   L4=(v_circ('unroll'),None))
_o(7,3,
   R1=(v_angle(90,name='a right angle',show_scale=False),),
   R2=(v_turns(),),
   L1=(v_af('line'),None),L2=(v_af('point'),None),L3=(v_af('tri'),None),L4=(v_af('quad'),None))
_o(7,4,
   R1=(v_sym('kite'),),
   R2=(v_regpoly(),),
   L1=(v_sym('rectangle'),None),
   L2=(v_regpoly(((3,'equilateral triangle'),(4,'square'),(5,'regular pentagon')),sym=True,r=165,step=1.8),None),
   L3=(v_nosym(),None),
   L4=(v_rotsym(),None))
_o(7,5,
   R1=(v_parts(),),
   R2=(v_net('cross',s=150,cy=470),),
   L1=(v_solid2('cube'),None),
   L2=(v_solid2('prism'),None),
   L3=(v_solid2('pyramid'),None),
   L4=(v_solid2('cube',counts=True,check=True),None))
# ---- topic 8 (data)
_o(8,1,
   R1=(v_tcount(),"Let's remember something first. A tally mark is a line for each item counted. We count 1, 2, 3, 4. The fifth line crosses the other four to make 5. Then we start a new group. 6, 7, 8, 9, 10. Counting in groups of 5 is quick: 5, 10, 15, 20, all the way up to 50."),
   R2=(v_tally([('Football',9),('Swim',6),('Tennis',4)],y0=340,gap=105),),
   L3=(v_tally([('140 to 149',4),('150 to 159',7),('160 to 169',5)],y0=340,gap=105),None),
   L4=(v_survey(),None))
_o(8,2,
   R1=(v_axes(),),
   R2=(v_scale(),),
   L3=(v_choose(),None),
   L4=(v_linegraph(),None))
_o(8,3,
   R1=(v_level((4,6,8),6,eq='4 + 6 + 8 = 18,  18 ÷ 3 = 6'),),
   R2=(v_cards([7,3,9,5,4],sort_at=3.5),),
   L1=(v_level((3,5,7,8,6,4,9),6,step=0.45,unit=44,eq='3+5+7+8+6+4+9 = 42,  42 ÷ 7 = 6'),None),
   L2=(v_cards([3,4,5,6,7,8,9],hi=[3],note_='the middle value is 6',note_at=4.0),None),
   L3=(v_cards([3,5,6,8,9,11],hi=[2,3],note_='halfway between 6 and 8 is 7',note_at=4.0),None),
   L4=(v_cards([2,3,3,5,3,7,5],hi=[1,2,4],hi2=[0,5],note_='mode 3, range 7 − 2 = 5',note_at=5.0,sort_at=None),None))
_o(8,4,
   R1=(v_pwords(),),
   R2=(v_pscale(),),
   L1=(v_prob(mark=0.5),None),
   L2=(v_bag(3,5),None),
   L3=(v_dice(),None),
   L4=(v_bag(3,5,notq=True),None))
_o(8,5,
   R1=(BOTH_(v_venn(None,None,None,'Group A','Group B'),note('some belong to both groups',W/2,780,at=2.0,fs=58,col=GR)),),
   R2=(v_tw(['Walk','Bus','Total'],[[5,8,13],[9,6,15],[14,14,28]],hdr=('Girls','Boys','Total')),),
   L2=(BOTH_(v_venn(13,7,5,'Football','Swimming',outside=5),note('football = 13 + 5 = 18',W/2,780,at=3.5,fs=62,col=GR)),None),
   L3=(v_tw(['Boys','Girls','Total'],[[8,6,14],[5,9,14],[13,15,28]]),None),
   L4=(v_tw(['Boys','Girls','Total'],[[8,6,14],[5,9,14],[13,15,28]],hide=(2,0),t_ans=3.5),None))

def apply(qid,n,R,L):
    ov=OV.get((str(qid),n))
    if not ov: return R,L
    R=list(R); L=list(L)
    for key,val in ov.items():
        if key not in ('R1','R2','L1','L2','L3','L4'): continue
        i=int(key[1])-1; v=val if isinstance(val,tuple) else (val,)
        if key[0]=='R':
            t,_,nr=R[i]; R[i]=(t,v[0],v[1] if len(v)>1 and isinstance(v[1],str) else nr)
        else:
            q,_,ln,nr=L[i]
            line=v[1] if len(v)>1 else None; nr2=v[2] if len(v)>2 else nr
            L[i]=(q,v[0],ln if line is None else [(line,INK)],nr2)
    return R,L

# ---- topic 1 (number)
_o(1,1,
   R1=(v_pvh('5718342',vals=True,step=0.7),),
   R2=(v_pvh('5718342',step=0.35,comma=2.8,words=[('5 million',4.0),('718 thousand',5.0),('342',6.0)]),),
   L1=(v_pvh('8406213',step=0.4,comma=2.2,words=[('8 million',4.0),('406 thousand',5.4),('213',6.8)]),None),
   L2=(v_pvh('3052009',step=0.5,comma=3.2,mark0=True,words=[('3 million',4.0),('052 thousand',5.0),('009',6.0)]),None),
   L3=(v_pvh('9260418',step=0.4,hi=0),None),
   L4=(v_pvh('10000000',step=0.35,hi=0,bw=104),None))
_o(1,2,
   R1=(v_pvd('3.472',step=0.7),),
   R2=(v_dp3(),),
   L1=(v_pvd('3.472',step=0.7,words=[('3 ones, 4 tenths, 7 hundredths, 2 thousandths',3.6)]),None),
   L2=(v_pvd('3.472',step=0.6,vals=['3','0.4','0.07','0.002']),None),
   L3=(v_pvd('0.805',step=0.6,vals=['zero','eight','zero','five'],words=[('zero point eight zero five',3.8)]),None),
   L4=(v_same3(),None))
_o(1,3,
   R1=(v_look('46718',1,2),),
   R2=(v_rule5(),),
   L1=(v_round(46000,47000,46718,47000,at0=0.6,step=1.5),None),
   L2=(v_round(2400000,2500000,2438500,2400000,at0=0.6,step=1.5),None),
   L3=(v_round(6.8,6.9,6.847,6.8,at0=0.6,step=1.5),None),
   L4=(v_round(3.99,4.00,3.996,4.00,fm=lambda v:'%.2f'%v,at0=0.6,step=1.5),None))
_o(1,4,
   R1=(v_est(48,'+',31,50,30,80),),
   R2=(BOTH_(note('≈',W/2,430,0.8,fs=260,col=GR),note('means about',W/2,640,2.2,fs=64),note('48 + 31 ≈ 80',W/2,780,4.0,fs=70,col=BL)),),
   L1=(v_est(4862,'+',3148,5000,3000,8000),None),
   L2=(v_est(48,'×',21,50,20,1000),None),
   L3=(v_est(594,'÷',9,540,9,60),None),
   L4=(v_nl(0,1000,100,marks=[(722,'722',0.8,RD),(800,'estimate 800',2.6,GR)]),None))
_o(1,5,
   R2=(BOTH_(v_nl(-6,4,1,marks=[(-5,'−5',0.8,None),(-2,'−2',1.8,GR),(0,'0',2.8,BL),(3,'3',3.8,OR)]),note('left = smaller        right = bigger',W/2,820,at=1.0,fs=52)),),
   L4=(BOTH_(v_nl(-5,7,1,marks=[(-4,'−4°C',0.8,None),(6,'6°C',3.6,GR)],jumps=[(-4,0,1.8,'+4'),(0,6,2.8,'+6')]),note('4 + 6 = 10 degrees',W/2,820,at=4.2,fs=62,col=GR)),None))

# ---- topic 2 (calculation)
_o(2,1,
  R1=(v_dcol('3482','+','2619',marks=[(1,'1',0),(2,'1',1),(3,'1',2)]),),
  R2=(v_dcol('7342','-','2815',marks=[(0,'12',0),(1,'3',0)]),),
  L1=(v_dcol('36479','+','25863',marks=[(1,'1',0),(2,'1',1),(3,'1',2),(4,'1',3)]),None),
  L2=(v_dcol('7342','-','2815',marks=[(0,'12',0),(1,'3',0),(2,'13',1),(3,'6',1)]),None),
  L3=(v_dcol('6004','-','2589',marks=[(0,'14',0),(1,'9',0),(2,'9',0),(3,'5',0)]),None),
  L4=(v_dcol('3415','+','2589'),None))
_o(2,2,
  R1=(v_bmr([dict(name='100',segs=[('63',6.3),('37',3.7)],total='100')],unit=110,y0=380),),
  R2=(v_machine('× 2',[(24,48),(12,24),(30,60)]),),
  L1=(v_flow(['497 → 500','500 + 38 = 538','538 − 3 = 535'],bw=440,gap=90,fs=40),None),
  L2=(v_bmr([dict(name='35 + 36',segs=[('35',3.5),('36',3.6)]),dict(name='double 35, +1',segs=[('35',3.5),('35',3.5),('+1',0.9)],total='71')],unit=100,y0=380),None),
  L3=(v_bmr([dict(name='tens',segs=[('40',4),('30',3)],total='70'),dict(name='ones',segs=[('7',0.7),('6',0.6)],total='13')],unit=120,y0=400),None),
  L4=(v_flow(['48 × 10','480','÷ 2','240'],bw=300,gap=100),None))
_o(2,3,
  R1=(v_array(7,8),),R2=(v_dshift('34',1),),
  L1=(v_bmr([dict(name='346 × 24',segs=[('× 20',10),('× 4',2.4)],total='split 24 into 20 + 4'),dict(name='',segs=[('6,920',10),('1,384',2.4)],total='add the two answers')],unit=95,y0=400,gap=190),None),
  L2=(v_dshift('692',1),None),L3=(v_dcol('6920','+','1384'),None),L4=(v_est(346,'×',24,300,20,6000),None))
_o(2,4,
  R1=(v_array(7,8),),
  R2=(v_bmr([dict(name='17',segs=[('5',5),('5',5),('5',5),('2',2)],total='17 ÷ 5 = 3 remainder 2')],unit=75,y0=420),),
  L1=(v_bus(845,5),None),L2=(v_bus(1234,4),None),L3=(v_bus(756,12),None),
  L4=(v_flow(['63','× 12','756'],bw=330,gap=100),None))
_o(2,5,
  R1=(v_flow(['3 + 4 = 7','7 × 2 = 14'],bw=470,gap=110),),
  R2=(v_flow(['4 × 2 = 8','3 + 8 = 11'],bw=470,gap=110),),
  L1=(v_flow(['Brackets','Indices','÷ and ×','+ and −'],bw=330,gap=60,fs=38),None),
  L2=(v_flow(['3² = 9','9 × 2 = 18','2 + 18 = 20'],bw=400,gap=80),None),
  L3=(v_flow(['20 − 8 = 12','12 + 3 = 15'],bw=470,gap=110),None),
  L4=(v_bmr([dict(name='3 + 4 × 2',segs=[('£3',3),('£2',2),('£2',2),('£2',2),('£2',2)],total='£3 + £8 = £11')],unit=110,y0=420),None))
# ---- topic 3 (fractions)
_o(3,1,
  R1=(v_fbars([(1,2),(2,4),(4,8)]),),
  R2=(v_lists([('12',[1,2,3,4,6,12]),('18',[1,2,3,6,9,18])],common=[1,2,3,6],hl=6),),
  L1=(v_fbars([(12,18),(2,3)],gap=200),None),L2=(v_fbars([(2,3)]),None),
  L3=(v_fbars([(3,4),(6,8),(5,8)],gap=170),None),L4=(v_fbars([(5,10),(6,10),(4,10)],gap=170),None))
_o(3,2,
  R1=(v_fbars([(2,7),(3,7),(5,7)],gap=170),),
  R2=(BOTH_(v_seqrow([3,6,9,12],jump='+3',y=380),v_seqrow([4,8,12,16],jump='+4',y=640)),),
  L1=(v_fbars([(4,12),(3,12),(7,12)],gap=170),None),L2=(v_fbars([(9,12),(2,12),(7,12)],gap=170),None),
  L3=(v_fbars([(1,6),(2,6),(3,6),(1,2)],gap=135,bh=70),None),L4=(v_fmix(11,8),None))
_o(3,3,
  R1=(v_fmix(9,4),),R2=(v_fmix(9,4),),
  L1=(v_fmix(15,4),None),L2=(v_fmix(9,2),None),L3=(v_fmix(8,3),None),L4=(v_fmix(3,2),None))
_o(3,4,
  R1=(v_dots(20,4,1),),R2=(v_seqrow([2,4,6],jump='+2'),),
  L1=(v_fbars([(3,4)]),None),L2=(v_fbars([(2,5),(2,5),(2,5),(2,5)],gap=125,bh=70),None),
  L3=(v_dots(20,4,3),None),L4=(v_fbars([(1,3),(1,6)],gap=170),None))
_o(3,5,
  R1=(v_fbars([(1,10)]),),R2=(v_flow(['3 ÷ 8','= 0.375'],bw=470,gap=110),),
  L1=(v_fbars([(7,10)]),None),L2=(v_hund(37),None),L3=(v_hund(60),None),L4=(v_flow(['3 ÷ 8','= 0.375'],bw=470,gap=110),None))
# ---- topic 4 (decimals, percentages)
_o(4,1,
  R1=(v_dcol('3.45','+','2.8'),),R2=(v_dshift('0.6',1),),
  L1=(v_dcol('4.75','+','3.6'),None),L2=(v_dcol('9.2','-','3.46'),None),
  L3=(v_bmr([dict(name='2.4 × 3',segs=[('2.4',2.4),('2.4',2.4),('2.4',2.4)],total='7.2')],unit=140,y0=420),None),
  L4=(v_bmr([dict(name='7.5 ÷ 5',segs=[('1.5',1.5)]*5,total='7.5')],unit=135,y0=420),None))
_o(4,2,
  R1=(v_hund(25),),R2=(v_fbars([(1,10)]),),
  L1=(v_bmr([dict(name='80',segs=[('8',1)]*10,total='80 ÷ 10 = 8 for each 10%')],unit=100,y0=420),None),
  L2=(v_fbars([(1,2),(1,4)],gap=170),None),L3=(v_hund(1),None),
  L4=(v_bmr([dict(name='35% of 200',segs=[('20',1),('20',1),('20',1),('10',0.5)],total='30% + 5% = 70')],unit=250,y0=420),None))
_o(4,3,
  R1=(v_hund(10),),R2=(v_flow(['£60','− £6','£54'],bw=330,gap=110),),
  L1=(v_bmr([dict(name='£80',segs=[('£16 off',1),('£64',4)],total='20% = £16')],unit=230,y0=420),None),
  L2=(v_bmr([dict(name='£200',segs=[('£200',4),('£30',0.6)],total='15% more = £30')],unit=220,y0=420),None),
  L3=(v_bmr([dict(name='£50',segs=[('£15 off',3),('£35',7)],total='30% = £15')],unit=100,y0=420),None),
  L4=(v_flow(['£80','sale price','less than £80'],bw=400,gap=100),None))
_o(4,4,
  R1=(v_flow(['1/2','0.5','50%'],bw=300,gap=130),),R2=(v_flow(['1/4','0.25','25%'],bw=300,gap=130),),
  L1=(v_flow(['3/5','60/100','60%'],bw=300,gap=130),None),L2=(v_flow(['0.35','35/100','35%'],bw=300,gap=130),None),
  L3=(v_flow(['40%','40/100','2/5'],bw=300,gap=130),None),
  L4=(v_nl(0.6,0.8,0.05,marks=[(0.65,'65%',0.8,None),(0.7,'0.7',1.8,GR),(0.75,'3/4',2.8,OR)],fmt=lambda v:'%g'%round(v,2)),None))
# ---- topic 5 (measures)
FL=lambda xs,bw=330,gap=110: v_flow(xs,bw=bw,gap=gap)
_o(5,1,
  R1=(FL(['£1.20','= 120p']),),R2=(v_conv('£1','','€1.20','','1.20'),),
  L1=(v_conv('£50','','€60','','1.20'),None),L2=(v_conv('€84','','£70','','1.20',mult=False),None),
  L3=(v_conv('£40','','$50','','1.25'),None),L4=(FL(['£1','more than €1','more euros'],bw=420),None))
_o(5,2,
  R1=(v_conv(1,'m',100,'cm','100'),),R2=(v_conv(1,'ft',12,'in','12'),),
  L1=(v_conv(10,'in',25,'cm','2.5'),None),L2=(v_conv(50,'mi',80,'km','1.6'),None),
  L3=(v_conv(5,'kg',11,'lb','2.2'),None),L4=(v_conv(2,'l','3.5','pints','1.75'),None))
_o(5,3,
  R1=(v_rect(3,2,mode='area'),),R2=(v_rect(6,4,mode='area',cell=80),),
  L1=(v_rect(8,5,mode='area',cell=80),None),L2=(v_triarea(8,5),None),L3=(v_triarea(8,5),None),L4=(v_lshape(),None))
_o(5,4,
  R1=(v_conv(1,'l','1,000','ml','1,000'),),R2=(v_layers(10,10,10,lab=False,cell=34),),
  L1=(v_layers(5,4,3),None),L2=(v_conv('2.5','l','2,500','ml','1,000'),None),
  L3=(v_conv('3,400','ml','3.4','l','1,000',mult=False,fs=68),None),L4=(v_layers(5,4,3,lab=False),None))
_o(5,5,
  R1=(v_clock(3,0,dig=True),),R2=(FL(['3:45 pm','+ 12','15:45']),),
  L1=(FL(['09:15','bus','10:05']),None),L2=(FL(['09:15','10:00','10:05'],bw=330,gap=150),None),
  L3=(FL(['14:40','15:40','16:15'],bw=330,gap=150),None),L4=(FL(['2.5 hours','= 2 h + ½ h','2 h 30 min'],bw=480,gap=90),None))
_o(5,6,
  R1=(v_cal(30,2,hl=[]),),R2=(v_cal(29,5,hl=[29],hlcol=GOLD),),
  L1=(v_cal(31,4,hl=[12,25]),None),L2=(FL(['20 June','30 June','5 July'],bw=330,gap=150),None),
  L3=(FL(['12:00 London','+ 1 h','13:00 Paris'],bw=400,gap=110),None),L4=(FL(['15:00 London','− 5 h','10:00 New York'],bw=420,gap=100),None))
# ---- topic 6 (algebra)
_o(6,1,
  R1=(v_seqrow([3,6,9,12],jump='+3'),),R2=(v_seqrow([3,6,9,12,15],jump='+3'),),
  L1=(v_seqrow([4,9,14,19,24],jump='+5'),None),L2=(v_seqrow([50,44,38,32],jump='−6'),None),
  L3=(v_seqrow([2,6,18,54,162],jump='×3'),None),L4=(v_seqrow([7,13,19,25],jump='+6'),None))
_o(6,2,
  R1=(v_bal('5 + ?','12'),),R2=(FL(['+  −','×  ÷','undo']),),
  L1=(v_bal('x + 7','15'),None),L2=(v_bal('3x','21'),None),L3=(v_bal('x ÷ 4','6'),None),L4=(v_bal('2x + 3','11'),None))
_o(6,3,
  R1=(v_bmr([dict(name='n + 4',segs=[('n',1),('4',1)],total='4 more than n')],unit=240,y0=420),),
  R2=(v_bmr([dict(name='3n',segs=[('n',1)]*3,total='3 × n')],unit=240,y0=420),),
  L1=(v_bmr([dict(name='n + 5',segs=[('n',1),('5',1)],total='5 more than n')],unit=240,y0=420),None),
  L2=(v_bmr([dict(name='4n',segs=[('n',1)]*4,total='4 × n')],unit=200,y0=420),None),
  L3=(FL(['s + s + s + s','= 4s'],bw=560,gap=120),None),
  L4=(FL(['n','× 2  = 2n','+ 3']),None))
_o(6,4,
  R1=(v_rect(6,4,mode='area',cell=80),),R2=(FL(['n = 4','3n','3 × 4 = 12']),),
  L1=(v_rect(6,4,mode='area',cell=80),None),L2=(v_rect(5,3,mode='perimeter',cell=100),None),
  L3=(FL(['n = 4','3n + 2','12 + 2 = 14']),None),L4=(FL(['60 km','÷ 2 h','30 km/h']),None))
# ---- topic 9 (problem solving)
_o(9,1,
  R1=(FL(['+','−','×','÷'],bw=200,gap=120),),R2=(FL(['brackets','× ÷','+ −'],bw=330,gap=120),),
  L1=(v_bmr([dict(name='4 pens',segs=[('£3',1)]*4),dict(name='book',segs=[('£5',1.7)])],unit=150,y0=380),None),
  L2=(v_bmr([dict(name='4 pens',segs=[('£3',1)]*4,total='4 × 3 = 12')],unit=190,y0=420),None),
  L3=(FL(['£12','+ £5','= £17']),None),L4=(FL(['£17','> £12','sensible']),None))
_o(9,2,
  R1=(v_bmr([dict(name='whole',segs=[('part',1),('part',1)])],unit=300,y0=420),),
  R2=(v_bmr([dict(name='bigger',segs=[('8',1)]),dict(name='smaller',segs=[('5',0.6)],total='difference = 3')],unit=300,y0=380),),
  L1=(v_bmr([dict(name='total',segs=[('45',45),('35',35)],total='80')],unit=14,y0=420),None),
  L2=(v_bmr([dict(name='80',segs=[('45',45),('?',35)])],unit=14,y0=420),None),
  L3=(v_bmr([dict(name='Ann',segs=[('50',50)]),dict(name='Ben',segs=[('32',32),('18',18)])],unit=18,y0=380,gap=140),None),
  L4=(v_bmr([dict(name='bigger',segs=[('13',13)]),dict(name='smaller',segs=[('7',7),('6',6)])],unit=40,y0=380,gap=140),None))
_o(9,3,
  R1=(v_lists([('even',[0,2,4,6,8]),('odd',[1,3,5,7,9])]),),R2=(v_seqrow([3,6,9,12],jump='+3'),),
  L1=(FL(['always','sometimes','never'],bw=400,gap=90),None),L2=(v_lists([('even',[2,4,6]),('sum',[4,6,10])]),None),
  L3=(v_lists([('odd',[3,5,7]),('sum',[8,10,12])]),None),L4=(v_lists([('3×',[3,6,9,12])],common=[6,12]),None))
_o(9,4,
  R1=(FL(['+  ↔  −','×  ↔  ÷']),),R2=(FL(['answer','undo last','start'],bw=330,gap=110),),
  L1=(FL(['n','× 3','+ 4','19'],bw=300,gap=100),None),L2=(FL(['19','− 4','15'],bw=330,gap=110),None),
  L3=(FL(['15','÷ 3','5'],bw=330,gap=110),None),L4=(FL(['5','× 3','+ 4','19'],bw=300,gap=100),None))
# ---- topic 10 (factors, primes)
_o(10,1,
  R1=(v_array(3,8,lab=False,cell=60),),R2=(FL(['24 ÷ 4','= 6','no remainder'],bw=380),),
  L1=(v_tab('Pair','Product',[('1 × 24','24'),('2 × 12','24'),('3 × 8','24'),('4 × 6','24')],rowh=110),None),
  L2=(v_lists([('24',[1,2,3,4,6,8,12,24])],common=[],y0=450),None),
  L3=(v_lists([('17',[1,17])],y0=450),None),L4=(v_lists([('9',[1,3,9])],common=[3],y0=450),None))
_o(10,2,
  R1=(v_lists([('12',[1,2,3,4,6,12])],y0=450),),R2=(v_seqrow([4,8,12,16],jump='+4'),),
  L1=(v_lists([('12',[1,2,3,4,6,12]),('18',[1,2,3,6,9,18])],common=[1,2,3,6]),None),
  L2=(v_lists([('12',[1,2,3,4,6,12]),('18',[1,2,3,6,9,18])],common=[1,2,3,6],hl=6),None),
  L3=(v_lists([('4',[4,8,12,16,20,24]),('6',[6,12,18,24])],common=[12,24]),None),
  L4=(v_lists([('4',[4,8,12,16,20,24]),('6',[6,12,18,24])],common=[12,24],hl=12),None))
_o(10,3,
  R1=(v_lists([('prime',[2,3,5,7,11,13])],y0=450),),R2=(FL(['12','3 × 4']),),
  L1=(v_ftree(60),None),L2=(v_ftree(60,primes=True),None),L3=(FL(['2 × 2 × 3 × 5','2² × 3 × 5'],bw=620,gap=110),None),
  L4=(FL(['2 × 2','4 × 3','12 × 5 = 60'],bw=380,gap=90),None))
# ---- topic 11 (ratio)
_o(11,1,
  R1=(v_rbar([('red',3),('blue',2)]),),R2=(v_fbars([(1,2),(2,4)]),),
  L1=(v_rbar([('red',3),('blue',2)],total='5 parts'),None),
  L2=(FL(['2 : 3','4 : 6','10 : 15'],bw=330,gap=100),None),
  L3=(FL(['12 : 8','÷ 4','3 : 2'],bw=330,gap=110),None),
  L4=(v_rbar([('boys',2),('girls',3)]),None))
_o(11,2,
  R1=(v_rbar([('2 parts',2),('3 parts',3)],total='5 parts'),),R2=(FL(['60 ÷ 5','= 12']),),
  L1=(v_bmr([dict(name='£60',segs=[('£12',1)]*5,total='60 ÷ 5 = 12')],unit=200,y0=420),None),
  L2=(v_bmr([dict(name='£60',segs=[('£24',2),('£36',3)],total='2 × 12 and 3 × 12')],unit=190,y0=420),None),
  L3=(FL(['£24','+ £36','= £60']),None),
  L4=(v_bmr([dict(name='£60',segs=[('£12',1)]*5,total='2 boxes : 3 boxes')],unit=200,y0=420),None))
_o(11,3,
  R1=(v_conv(1,'m',100,'cm','100'),),R2=(FL(['£3.50','÷ 5','70p each']),),
  L1=(v_conv(2,'m',200,'cm','100'),None),L2=(v_conv(3,'kg','3,000','g','1,000'),None),
  L3=(FL(['350p','÷ 5','70p']),None),L4=(FL(['70p','65p','better buy: 65p'],bw=400,gap=90),None))
# ---- topic 13 (coordinates, 3D)
_o(13,1,
  R1=(v_xy([(3,5,'(3, 5)',None)]),),R2=(v_xy([(-3,-2,'(−3, −2)',None)]),),
  L1=(v_xy([(3,5,'(3, 5)',None)]),None),L2=(v_xy([(-2,4,'(−2, 4)',None)]),None),
  L3=(v_xy([],quad=True),None),L4=(v_xy([(3,4,'C4',None)],path=True),None))
_o(13,2,
  R1=(v_xy([(2,3,'(2, 3)',None),(-2,3,'(−2, 3)',OR)],mirror='y',path=False),),R2=(v_xy([(1,2,'(1, 2)',None),(4,2,'(4, 2)',OR)],path=False),),
  L1=(v_xy([(2,3,'(2, 3)',None),(-2,3,'(−2, 3)',OR)],mirror='y',path=False),None),
  L2=(v_xy([(2,3,'(2, 3)',None),(2,-3,'(2, −3)',OR)],mirror='x',path=False),None),
  L3=(v_xy([(1,2,'(1, 2)',None),(4,6,'(4, 6)',OR)],path=False,rng=6,cell=50,cy=560),None),
  L4=(v_xy([(5,5,'(5, 5)',None),(3,2,'(3, 2)',OR)],path=False),None))
_o(13,3,
  R1=(v_net('cross',at0=0.6,cy=430,s=130,nums=True),),R2=(v_layers(3,2,4,lab=False),),
  L1=(v_nets(),None),L2=(v_layers(3,2,4),None),L3=(v_layers(3,3,3,lab=False),None),
  L4=(FL(['8 corners: 3','12 edges: 2','6 faces: 1','1 middle: 0'],bw=330,gap=60),None))

# ------------------------------------------------------------------ question figure + working side by side
from PIL import Image as _Im, ImageChops as _Ch, ImageDraw as _ID
def _boxfit(d,fn,t,c,box,cache,key,align='mm'):
    """draw fn on a scratch canvas, crop to its final-state bounding box, scale to fit box, paste (fixed scale so nothing jumps)"""
    im=d._image; bg=im.getpixel((8,H-8))[:3]
    if key not in cache:
        tmp=_Im.new('RGB',(W,H),bg); td=_ID.Draw(tmp); fn(td,99.0,dict(c,ta=c.get('ta') or 1.0))
        bb=_Ch.difference(tmp,_Im.new('RGB',(W,H),bg)).getbbox()
        if not bb: cache[key]=None
        else:
            bb=(max(0,bb[0]-6),max(0,bb[1]-6),min(W,bb[2]+6),min(H,bb[3]+6)); cw,ch=bb[2]-bb[0],bb[3]-bb[1]
            sc=min((box[2]-box[0])/cw,(box[3]-box[1])/ch,1.4); cache[key]=(bb,sc)
    if cache[key] is None: return
    bb,sc=cache[key]
    tmp=_Im.new('RGB',(W,H),bg); td=_ID.Draw(tmp); fn(td,t,c)
    cr=tmp.crop(bb); nw,nh=max(1,int(cr.width*sc)),max(1,int(cr.height*sc))
    cr=cr.resize((nw,nh),_Im.LANCZOS)
    x=box[0]+((box[2]-box[0])-nw)//2; y=box[1]+((box[3]-box[1])-nh)//2
    im.paste(cr,(x,y))
def side(fig,work,boxF=(70,215,930,650),boxW=(990,215,1850,650)):
    cache={}
    def fn(d,t,c):
        _boxfit(d,fig,t,c,boxF,cache,'f')
        _boxfit(d,work,t,c,boxW,cache,'w')
    return fn
def apply2(qid,n,T,RL,M):
    ov=OV.get((str(qid),n))
    if not ov: return T,RL,M
    T=list(T); RL=list(RL); M=list(M)
    for key,fig in ov.items():
        if key[0] in 'RL' and key[:2] in ('R1','R2','L1','L2','L3','L4') : continue
        if key.startswith('RL'):
            i=int(key[2:])-1; h,t_,v,a,w=RL[i]; RL[i]=(h,t_,side(fig,v,(70,300,930,745),(990,300,1850,745)),a,w)
        elif key[0]=='T':
            i=int(key[1:])-1; q,v,a,nq,na=T[i]; T[i]=(q,side(fig,v),a,nq,na)
        elif key[0]=='M':
            i=int(key[1:])-1; t_,v,wr,why,rt,rn=M[i]; M[i]=(t_,side(fig,v,(70,215,930,760),(990,215,1850,760)),wr,why,rt,rn)
    return T,RL,M

# ------------------------------------------------------------------ question figures (shown from the moment the question appears)
def f_circ(show='r',txt='12 cm',lab=None):
    def fn(d,t,c):
        cx,cy,R_=W/2,450,215
        d.ellipse([cx-R_,cy-R_,cx+R_,cy+R_],fill=FILL,outline=BL,width=9); d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=RD)
        if show=='r':
            d.line([cx,cy,cx+R_,cy],fill=RD,width=11); d.text((cx+R_/2,cy-48),txt,font=F(B,58),fill=RD,anchor='mm')
        else:
            d.line([cx-R_,cy,cx+R_,cy],fill=GR,width=11); d.text((cx,cy-52),txt,font=F(B,58),fill=GR,anchor='mm')
        if lab: d.text((cx,cy+R_+55),lab,font=F(B,56),fill=INK,anchor='mm')
    return fn
def QF(T,n,**k): OV.setdefault((str(T),n),{}).update(k)
QF(7,2,T1=f_circ('r','12 cm'),T2=f_circ('d','30 cm'),RL1=f_circ('d','120 cm',lab='round table'),RL2=f_circ('r','35 cm',lab='wheel'),RL3=f_circ('d','2 cm',lab='coin'),RL4=f_circ('d','30 cm',lab='pizza'))

# ---- shared question-figure helpers
def _lbl(d,x,y,s,col,fs=52,anchor='mm'): d.text((x,y),s,font=F(B,fs),fill=col,anchor=anchor)
def f_polyang(pts,labs,cy=450,fs=46,name=None):
    """polygon (pts relative to centre) with an angle label inside each corner, along the bisector; None/'x' gets the red unknown colour"""
    def fn(d,t,c):
        P=[(W/2+x,cy+y) for x,y in pts]; _poly(d,P); n=len(P)
        for i,(p,l) in enumerate(zip(P,labs)):
            if not l: continue
            a=P[(i-1)%n]; b2=P[(i+1)%n]
            u=((a[0]-p[0]),(a[1]-p[1])); v=((b2[0]-p[0]),(b2[1]-p[1])); lu=math.hypot(*u); lv=math.hypot(*v)
            u=(u[0]/lu,u[1]/lu); v=(v[0]/lv,v[1]/lv); bs=(u[0]+v[0],u[1]+v[1]); lb=math.hypot(*bs) or 1; bs=(bs[0]/lb,bs[1]/lb)
            ang=math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1])))
            dist=min(210,max(95,66/max(0.2,math.sin(ang/2))))
            q=(p[0]+bs[0]*dist,p[1]+bs[1]*dist)
            _lbl(d,q[0],q[1],l,RD if l in ('x','?') else BL,fs)
        if name: _lbl(d,W/2,cy+260,name,INK,50)
    return fn
def f_around(angs,cy=450,R_=230,name=None):
    """rays from a point; angs list of degrees or 'x' (sum 360)"""
    def fn(d,t,c):
        cx=W/2; a=0.0; known=sum(v for v in angs if isinstance(v,(int,float))); 
        for v in angs:
            sw=v if isinstance(v,(int,float)) else 360-known
            p=_pt((cx,cy),R_,a); d.line([cx,cy,p[0],p[1]],fill=BL,width=8)
            _arc(d,(cx,cy),60,a,a+sw,GR,7); q=_pt((cx,cy),R_*0.62,a+sw/2)
            _lbl(d,q[0],q[1],f'{v}°' if isinstance(v,(int,float)) else 'x',BL if isinstance(v,(int,float)) else RD,52)
            a+=sw
        d.ellipse([cx-10,cy-10,cx+10,cy+10],fill=RD)
        if name: _lbl(d,cx,cy+R_+55,name,INK,48)
    return fn
def f_line_ang(a,b_,cy=520,R_=300):
    def fn(d,t,c):
        cx=W/2; d.line([cx-R_,cy,cx+R_,cy],fill=BL,width=8)
        for ang in (a,a+b_):
            p=_pt((cx,cy),R_,ang); d.line([cx,cy,p[0],p[1]],fill=BL,width=8)
        for lo,hi,tx,col in ((0,a,f'{a}°',BL),(a,a+b_,f'{b_}°',BL),(a+b_,180,'x',RD)):
            _arc(d,(cx,cy),70,lo,hi,GR,7); q=_pt((cx,cy),R_*0.55,(lo+hi)/2); _lbl(d,q[0],q[1],tx,col,50)
        d.ellipse([cx-10,cy-10,cx+10,cy+10],fill=RD)
    return fn
def f_pizza(n=8,cy=450,R_=220,lab=None):
    def fn(d,t,c):
        cx=W/2; d.ellipse([cx-R_,cy-R_,cx+R_,cy+R_],fill=(255,226,160),outline=(190,120,40),width=9)
        for i in range(n):
            p=_pt((cx,cy),R_,i*360/n+90); d.line([cx,cy,p[0],p[1]],fill=(190,120,40),width=6)
        a0=90; a1=90+360/n; _arc(d,(cx,cy),95,a0,a1,RD,9); q=_pt((cx,cy),R_*0.62,(a0+a1)/2); _lbl(d,q[0],q[1],'?',RD,60)
        if lab: _lbl(d,cx,cy+R_+55,lab,INK,50)
    return fn
def f_sym(kind,lab=None):
    f=v_sym(kind,at0=99,lab=False)
    def fn(d,t,c):
        f(d,t,c)
        if lab: _lbl(d,W/2,720,lab,INK,50)
    return fn
def f_solid(kind,lab=None):
    f=v_solid(kind,counts=False)
    def fn(d,t,c):
        f(d,t,c)
        if lab: _lbl(d,W/2,740,lab,INK,50)
    return fn
def f_cuboid(l,w_,h,u='cm',lab=None,cy=470,labs=True):
    def fn(d,t,c):
        s=40; L,Wd,Hh=l*s,w_*s*0.9,h*s; sc=min(1.7,360/max(L,Hh,1)) if labs else 1.7
        sc=min(sc,420/max(L+Wd*0.7,1)); L*=sc;Wd*=sc;Hh*=sc; ox,oy=Wd*0.7,-Wd*0.55
        x0=W/2-(L+ox)/2; y0=cy+(Hh-oy)/2
        fr=[(x0,y0),(x0+L,y0),(x0+L,y0-Hh),(x0,y0-Hh)]; bk=[(x+ox,y+oy) for x,y in fr]
        d.polygon(fr,fill=(255,247,222)); d.polygon([fr[1],bk[1],bk[2],fr[2]],fill=(255,230,170)); d.polygon([fr[3],fr[2],bk[2],bk[3]],fill=(255,240,190))
        for A in (fr,bk):
            for a_,b2 in zip(A,A[1:]+A[:1]): d.line([a_,b2],fill=BL,width=6)
        for a_,b2 in zip(fr,bk): d.line([a_,b2],fill=BL,width=6)
        if labs:
            _lbl(d,x0+L/2,y0+48,f'{l} {u}'.strip(),BL,48); _lbl(d,fr[1][0]+ox+18,(fr[1][1]+bk[1][1])/2,f'{w_} {u}'.strip(),OR,48,'lm'); _lbl(d,x0-18,y0-Hh/2,f'{h} {u}'.strip(),RD,48,'rm')
        if lab: _lbl(d,W/2,y0+(120 if labs else 70),lab,INK,50)
    return fn
def f_rect(w_,h_,u='cm',lab=None,cy=450):
    def fn(d,t,c):
        sc=min(1.0,520/max(w_,1),300/max(h_,1))*(1 if max(w_,h_)<=12 else 1)
        gw,gh=w_*sc*40 if w_*sc*40<=520 else 520,h_*sc*40 if h_*sc*40<=300 else 300
        gw=min(520,w_*44); gh=min(300,h_*44*(gw/(w_*44)))
        x0=W/2-gw/2; y0=cy-gh/2
        d.rectangle([x0,y0,x0+gw,y0+gh],fill=FILL,outline=BL,width=8)
        _lbl(d,x0+gw/2,y0-38,f'{w_} {u}',BL,52); _lbl(d,x0-24,y0+gh/2,f'{h_} {u}',RD,52,'rm')
        if lab: _lbl(d,W/2,y0+gh+55,lab,INK,50)
    return fn
def f_tribh(b_,h_,u='cm',lab=None,cy=470):
    def fn(d,t,c):
        gw=min(560,b_*44); gh=min(320,h_*64*(gw/(b_*44)) if b_*44 else 300)
        x0=W/2-gw/2; y1=cy+gh/2; y0=y1-gh; ax=x0+gw*0.3
        d.polygon([(x0,y1),(x0+gw,y1),(ax,y0)],fill=FILL,outline=BL); d.line([(x0,y1),(x0+gw,y1),(ax,y0),(x0,y1)],fill=BL,width=8)
        d.line([ax,y0,ax,y1],fill=RD,width=6); d.rectangle([ax,y1-26,ax+26,y1],outline=INK,width=4)
        _lbl(d,x0+gw/2,y1+42,f'base {b_} {u}',BL,48); _lbl(d,x0-(y1-y0)*0.0-gw*0.22-14+0.0,(y0+y1)/2,f'height {h_} {u}',RD,48,'rm')
        if lab: _lbl(d,W/2,y1+100,lab,INK,50)
    return fn
def f_spinner(n=8,red=3,cy=450,R_=220):
    def fn(d,t,c):
        cx=W/2
        for i in range(n):
            a0=90+i*360/n; col=RD if i<red else FILL2
            d.pieslice([cx-R_,cy-R_,cx+R_,cy+R_],-(a0+360/n),-a0,fill=mix_(col,0.55) if i<red else FILL2,outline=BL,width=6)
        d.polygon([(cx,cy-R_-6),(cx-22,cy-R_-48),(cx+22,cy-R_-48)],fill=INK)
    return fn

# ---- question figures per lesson (Your turn T1-T2, Real life RL1-RL4)
QF(7,3,T1=f_around([150,110,'x']),T2=f_polyang([(-220,-120),(230,-140),(260,130),(-240,120)],['80°','100°','90°','x']),
   RL1=f_pizza(8,lab='8 equal slices'),RL2=f_polyang([(-250,130),(250,130),(250,-120)],['35°','90°','x']),
   RL3=f_line_ang(60,70),RL4=f_polyang([(0,-190),(230,-30),(0,190),(-230,-30)],['60°','100°','x','100°']))
QF(7,4,T1=f_sym('equilateral'),T2=f_sym('square'),RL1=f_sym('square','window'),RL2=f_sym('rectangle','flag'),RL3=f_sym('equilateral','road sign'),RL4=f_sym('hexagon','tile'))
QF(7,5,T1=f_solid('pyramid'),T2=f_solid('cube'),RL1=f_solid('cube','dice'),RL2=f_solid('prism','tent'),RL3=f_solid('pyramid','pyramid'),RL4=f_cuboid(5,3,2,lab='box',labs=False))
QF(5,3,T1=f_rect(9,6),T2=f_tribh(14,5),RL1=f_rect(10,6,'m','garden'),RL2=f_tribh(4,3,'m','sail'),RL3=f_rect(5,4,'m','floor'),RL4=f_tribh(12,8,'cm','flag'))
QF(5,4,T1=f_cuboid(4,4,5),RL1=f_cuboid(10,5,4,lab='box'),RL3=f_cuboid(50,20,30,lab='tank'))
QF(5,5,T1=v_clocks([(8,35,'start'),(9,20,'end')],cy=450,r=190),RL2=v_clocks([(7,50,'leaves'),(8,35,'arrives')],cy=450,r=190),RL3=v_clocks([(13,10,'starts'),(14,0,'ends')],cy=450,r=190))
QF(5,6,T1=v_cal(31,4,hl=[8,22]),RL1=v_cal(31,0,hl=[3,17]),RL3=v_cal(31,1,hl=[9,30]))
QF(13,1,T1=v_xy([(-4,3,'(−4, 3)',None)],path=False),T2=v_xy([(0,0,'(0, 0)',None),(4,0,'(4, 0)',None),(4,3,'(4, 3)',None)],path=False,step=0,at0=0),
   RL2=v_xy([(5,2,'(5, 2)',None)],path=False),RL3=v_xy([(-2,1,'(−2, 1)',None)],path=False),RL4=v_xy([(1,-3,'(1, −3)',None)],path=False))
QF(13,2,T1=v_xy([(4,-1,'(4, −1)',None)],mirror='x',path=False),T2=v_xy([(3,4,'(3, 4)',None)],path=False),
   RL1=v_xy([(2,5,'(2, 5)',None)],mirror='y',path=False),RL2=v_xy([(4,4,'(4, 4)',None)],path=False),
   RL3=v_xy([(1,1,'(1, 1)',None)],mirror='x',path=False),RL4=v_xy([(0,0,'(0, 0)',None)],path=False))
QF(13,3,T1=v_bigcube(4,s=48,cy=470),T2=v_bigcube(3,s=60),RL1=v_net('cross',step=0),RL2=v_layers(2,3,2,lab=False),RL3=f_cuboid(4,3,2,lab='cuboid',labs=False),RL4=v_bigcube(3,s=60))
QF(8,4,T1=None) if False else None
QF(8,4,RL1=f_spinner(8,3))
QF(8,2,RL2=v_pie([('Cheese',1),('Other',3)],at0=0.6))
QF(8,5,RL1=v_venn(8,6,4,'Chess','Draughts',cy=470,r=150),RL3=v_venn(None,None,4,'Dog: 15','Cat: 9',cy=470,r=150))

QF(5,3,M1=f_tribh(8,5),M2=f_rect(8,5),M3=f_tribh(8,5))
QF(5,4,M1=f_cuboid(5,4,3),M2=f_cuboid(5,4,3))
QF(7,2,M1=f_circ('r','5 cm'),M2=f_circ('d','12 cm'),M3=f_circ('r','5 cm'))
QF(13,1,M1=v_xy([(3,5,'(3, 5)',None)],path=False,step=0,at0=0),M2=v_xy([(-2,4,'(−2, 4)',None)],path=False,step=0,at0=0))
QF(8,5,M1=v_venn(13,7,5,'Football','Swimming',cy=470,r=150),M2=v_venn(13,7,5,'Football','Swimming',outside=5,cy=470,r=150))
QF(7,3,M2=f_polyang([(0,-190),(-230,130),(230,130)],['50°','60°','x']))
