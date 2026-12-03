"""Make every animated element appear when the narration reaches it (not on a fixed timer)."""
import re
from p4eng import say_time
def _sents(x): return [y.strip() for y in re.split(r'(?<=[.?!])\s+',x.strip()) if y.strip()]
def _norm(w):
    w=w.lower().strip('.,;:!?()\'"')
    w=w.replace('£','').replace('$','').replace('€','').replace('%','')
    if re.fullmatch(r'[\d,]*\d(\.\d+)?',w) : w=w.replace(',','')
    return w
def _toks(text): return [_norm(w) for w in text.split()]
def layout(s):
    """list of (words, start, end) for each spoken sentence of the slide, using the same split as the clip maker"""
    k=getattr(s,'kind','std')
    think=(k=='real' or getattr(s,'think',False)) and len(s.narr)==2
    if think:
        ss=_sents(s.narr[1]); a=s.ta+0.3; b=s.dur-0.8; st0=s.ta; dur=s.dur
    else:
        ss=_sents(' '.join(s.narr)); a=0.6; b=s.dur-0.8; st0=0.0; dur=s.dur
    w=[len(x.split()) for x in ss]; tot=max(1,sum(w)); pos=0; ends=[]
    for n in w[:-1]: pos+=n; ends.append(a+pos/tot*(b-a))
    ends.append(dur); out=[]; st=st0
    for x,e in zip(ss,ends): out.append((_toks(x),st,e,x)); st=e
    return out
def _find(tok,L,k0,w0):
    for k in range(k0,len(L)):
        ws=L[k][0]
        for i in range(w0 if k==k0 else 0,len(ws)):
            if ws[i]==tok: return k,i
    return None
def _step_keys(text,hl):
    keys=[]
    if hl: keys+= [_norm(x) for x in hl.split() if _norm(x)]
    nums=re.findall(r'\d[\d,]*(?:\.\d+)?',text)
    nn=[n.replace(',','') for n in nums]
    keys+= (nn[::-1] if ('=' in text or hl) else nn)
    keys+=[_norm(x) for x in reversed(text.split()) if len(_norm(x))>3 and not re.search(r'\d',x)]
    return keys
def match_steps(steps,L,k0=0):
    times=[]; ck,cw=k0,0; prev=0.5
    for st in steps:
        text,hl=(st[0],st[1] if len(st)>1 else None) if isinstance(st,tuple) else (st,None)
        hit=None
        for key in _step_keys(text,hl):
            r=_find(key,L,ck,cw)
            if r: hit=r; break
        if hit:
            k,i=hit; ck,cw=k,i+1
            _,s0,e0,_=L[k]; nw=max(1,len(L[k][0])); t=s0+0.3
        else:
            t=L[ck][1]+0.2 if ck<len(L) else prev+1.0
        t=max(t,prev+0.3,0.5); times.append(t); prev=t
    return times
def _walk(v):
    if hasattr(v,'steps') and hasattr(v,'times'): yield v
    if hasattr(v,'parts'):
        for p in v.parts: yield from _walk(p)
def _leaves(v):
    yield v
    if hasattr(v,'parts'):
        for q in v.parts: yield from _leaves(q)

NMS=['ones','tens','hundreds','thousands','ten thousands','hundred thousands','millions']
def _col_sync(s,L):
    # numbers appear as the voice says them (not before)
    for v in (_leaves(getattr(s,'vis',None)) if getattr(s,'vis',None) else []):
        if not hasattr(v,'cola') or not hasattr(v,'rowt'): continue
        if getattr(s,'kind','')=='mis' and L:
            # common-mistake slides: both numbers are on screen from the start; the shown working follows the explaining sentence
            v.rowt=[0.3,0.7]
            base=L[min(1,len(L)-1)][1]+0.3
            n_=len(v.rtl) if v.rtl else 0
            for q in range(n_): v.rtl[q]=base+0.5*q
            if n_:
                v.rset=True; v.synced=True
                v.carr=[(c_,t_,base) for (c_,t_,a_) in v.carr]
                s._last=max(getattr(s,'_last',0),base+0.5*n_)
            continue
        if getattr(s,'think',False) or getattr(s,'kind','') in ('real','rec','recap'): continue  # question slides: numbers are on screen from the start
        A=f"{v.cola:,}"; B=f"{v.colb:,}"
        ka=next((k for k,(ws,a_,b_,x) in enumerate(L) if A in x),None)
        if ka is None: continue
        ws,a_,b_,x=L[ka]
        ta=a_+0.4
        if B in x:
            tb=a_+0.4+0.55*(b_-a_)
        else:
            kb=next((k for k,(w2,a2,b2,x2) in enumerate(L) if k>ka and B in x2),None)
            tb=(L[kb][1]+0.3) if kb is not None else ta+1.2
        v.rowt=[ta,max(tb,ta+0.6)]
    """reveal-mode column slides: result digits and carry marks appear as the voice reaches each step"""
    vis=getattr(s,'vis',None)
    for v in (_leaves(vis) if vis else []):
        if not hasattr(v,'carr') or not hasattr(v,'colop'): continue
        op=v.colop; n=len(v.rtl) if v.rtl else 0
        def find(pref):
            for k,(ws,a_,b_,x) in enumerate(L):
                if x.startswith(pref): return k
            return None
        rt=[None]*n
        for i in range(n):
            if op=='+':
                m=find(f"Add the {NMS[i]}:")
                if m is not None: rt[i]=L[min(m+1,len(L)-1)][1]+0.3
                elif i>0:
                    k=find("Write the last carry")
                    if k is not None: rt[i]=L[k][1]+0.3
            else:
                m=find(f"Subtract the {NMS[i]}:")
                if m is not None: rt[i]=L[m][1]+0.5
        if None in rt: continue
        for q in range(1,n): rt[q]=max(rt[q],rt[q-1]+0.3)
        for q in range(n): v.rtl[q]=rt[q]
        v.rset=True; v.synced=True
        for k,((c,txt,at),(kd,i,off)) in enumerate(zip(list(v.carr),v.carm)):
            if kd=='a':
                m=find(f"Add the {NMS[i]}:")
                tt=None if m is None else L[min(m+1,len(L)-1)][1]+0.3
            else:
                m=find(f"Look at the {NMS[i]}:")
                if m is not None:
                    m2=next((k for k in range(m+1,len(L)) if L[k][3].lower().startswith(('exchange','take 1','borrow'))),None)
                    if m2 is not None: m=m2
                tt=None if m is None else L[m][1]+0.4+(0.3 if off>0 else 0)
            if tt is not None: v.carr[k]=(c,txt,tt)
        s._last=max(getattr(s,'_last',0),rt[-1])
        if getattr(s,'_whylast',False): s.wt=L[-1][1]+0.3
def _result_digits(s,L):
    """'Let's remember' slides: when one sentence states the result ("3.45 plus 2.8 is 6.25"), the answer digits appear inside that sentence, ones first, never earlier"""
    if getattr(s,'kind','std')!='std' or getattr(s,'think',False) or len(L)<2: return
    kr=None
    for kk,(ws,a_,b_,x) in enumerate(L):
        if re.search(r'\d.*\b(plus|minus|times|divided by)\b.*\bis \d',x.lower()) and not re.match(r'(to |so )',x.lower()): kr=kk
    if kr is None: return
    def digs(v):
        if hasattr(v,'rt') and hasattr(v,'ndig'): yield v
        if hasattr(v,'parts'):
            for p in v.parts: yield from digs(p)
    vs=list(digs(getattr(s,'vis',None))) if getattr(s,'vis',None) else []
    if not vs: return
    # the slide must not change until the answer and its decimal point have finished appearing: a full 1.5 s pause after the last digit
    P=1.5
    if kr==len(L)-1:
        s.dur+=P; L=layout(s)
    b_=L[kr][2]; vend=b_-P if kr==len(L)-1 else b_-0.4
    for v in vs:
        n=v.ndig; v.rt=[vend-0.2-(n-1-q)*0.5 for q in range(n)]
def _retime(s):
    L=layout(s) if getattr(s,'narr',None) else []
    if not L: return
    vis=getattr(s,'vis',None)
    k=getattr(s,'kind','std'); k0=0
    if k=='mis':
        for j,(ws,a,b,x) in enumerate(L):
            if x.startswith('Many students'): k0=j; break
    last=0.5; s._last=0.5
    if hasattr(s,'bullets') and getattr(s,'bullets',None):
        nb=len(s.bullets); m=len(L); bt=[]
        for i in range(nb):
            kk=min(m-1,max(0,m-nb+i)) if m>=nb else min(m-1,i+1)
            bt.append(L[kk][1]+0.3 if m>1 else 2.0+3.5*i)
        for i in range(1,nb): bt[i]=max(bt[i],bt[i-1]+0.8)
        s.bt=bt; s._last=max(s._last,bt[-1])
    _col_sync(s,L)
    if getattr(s,'_whylast',False) and L: s.wt=L[-1][1]+0.3
    for v in _walk(vis) if vis else []:
        if not v.steps: continue
        v.times=match_steps(v.steps,L,k0); last=max(last,v.times[-1])
    # digit columns: spread result digits over the explanation
    def digs(v):
        if hasattr(v,'rt') and hasattr(v,'ndig'): yield v
        if hasattr(v,'parts'):
            for p in v.parts: yield from digs(p)
    for v in (digs(vis) if vis else []):
        n=v.ndig; m=len(L); ts=[]
        fa_=getattr(v,'fa',0); FR=['tenths','hundredths','thousandths'][:fa_][::-1]
        NM=FR+['ones','tens','hundreds','thousands','ten thousands','hundred thousands','millions']
        idxs=[]
        for q in range(n):
            r=None
            for kk,(ws,a_,b_,x) in enumerate(L):
                xl=x.lower()
                if q<len(NM) and re.search(r'(?<![a-z])'+NM[q]+r'(?![a-z])',xl) and not (NM[q]=='thousands' and re.search(r'(ten|hundred) thousands',xl)) and (not idxs or kk>=max([x_ for x_ in idxs if x_ is not None] or [0])): r=kk; break
            idxs.append(r)
        if None in idxs and n>1:
            stp=[kk for kk,(ws,a_,b_,x) in enumerate(L) if not x.lower().startswith(('so ','the answer','let us','line up','write the')) and (re.match(r'(add|subtract) the ',x.lower()) or re.search(r'\d+ (plus|minus) \d+.* is \d',x.lower()))]
            if len(stp)>=2 and len(stp)<=n: idxs=[stp[min(q,len(stp)-1)] for q in range(n)]
        if None in idxs and n>1:
            # narration without column names: "Write 2 and carry 1." / "12 minus 5 is 7."
            wr=[kk for kk,(ws,a_,b_,x) in enumerate(L) if re.match(r'write \d',x.lower())]
            mn=[kk for kk,(ws,a_,b_,x) in enumerate(L) if re.search(r'minus \d+ is \d',x.lower())]
            cand=wr if len(wr)>=2 else (mn if len(mn)>=1 else [])
            if cand:
                idxs=[cand[q] if q<len(cand) else len(L)-1 for q in range(n)]
        if None not in idxs and n>1:
            ts=[L[kk][1]+0.7*(L[kk][2]-L[kk][1]) for kk in idxs]
            for q in range(1,n): ts[q]=max(ts[q],ts[q-1]+0.3)
            v.rt=ts; last=max(last,ts[-1]); continue
        for q in range(n):
            if m<=1: ts.append(L[0][1]+(q+1)/(n+1)*(L[0][2]-L[0][1]))
            else:
                kk=1+int(q*(m-1)/n); ts.append(L[min(kk,m-1)][1]+0.2)
        for q in range(1,n): ts[q]=max(ts[q],ts[q-1]+0.3)
        if getattr(s,'think',False) and len(s.narr)==2: ts=[max(t,s.ta+0.3) for t in ts]
        v.rt=ts; last=max(last,ts[-1])
    for v in (_leaves(vis) if vis else []):
        if getattr(v,'nvis',None):
            cand=[kk for kk,(ws,a_,b_,x) in enumerate(L) if re.search(r'goes into|divided by \d+ is|divided by \d+ remainder|÷',x.lower()) and re.search(r'\d',x)]
            cand=[kk for kk in cand if not x_is_intro(L[kk][3])]
            nv=v.nvis
            if len(cand)>=nv:
                cand=cand[-nv:]
                ts=[L[kk][1]+0.7*(L[kk][2]-L[kk][1]) for kk in cand]
                for q in range(1,nv): ts[q]=max(ts[q],ts[q-1]+0.3)
                v.bt=ts; last=max(last,ts[-1])
            elif L:
                m=len(L); ts=[L[min(1+int(q*(m-1)/nv),m-1)][1]+0.4*(L[min(1+int(q*(m-1)/nv),m-1)][2]-L[min(1+int(q*(m-1)/nv),m-1)][1]) for q in range(nv)]
                if getattr(s,'think',False) and len(s.narr)==2: ts=[max(t_,s.ta+0.3) for t_ in ts]
                for q in range(1,nv): ts[q]=max(ts[q],ts[q-1]+0.3)
                v.bt=ts; last=max(last,ts[-1])
    s._last=last
    try: warp_generic(s,L)
    except Exception as _e: print('warp failed',_e,flush=True)
    # take-away lines
    if k=='std' and not getattr(s,'think',False) and getattr(s,'lines',None):
        n=len(s.lines); m=len(L); lt=[]
        for i in range(n):
            kk=max(0,m-n+i); t=L[kk][1]+0.2 if m>1 else last+0.8
            t=max(t,last+0.6 if i==0 else lt[-1]+0.8); lt.append(min(t,s.dur-1.5))
        s.lt=lt
    if k=='mis':
        j=k0; aft=len(L)-1-j
        t0=L[j][1]+0.2
        if aft>=2: t1=L[j+1][1]+0.2; t2=L[-1][1]+0.2
        elif aft==1: t1=L[j+1][1]+0.2; t2=L[j+1][1]+0.55*(L[j+1][2]-L[j+1][1])
        else: t1=L[j][1]+0.5*(L[j][2]-L[j][1]); t2=L[j][1]+0.8*(L[j][2]-L[j][1])
        t2=max(t2,t1+0.8); s.lt=[t0,t1,min(t2,s.dur-1.0)]

def retime(s):
    d0=s.dur
    for _ in range(4):
        _retime(s)
        need=getattr(s,'_last',0)+1.0-s.dur
        if need<=0.01: break
        s.dur+=need+0.2
        try: timing_ext(s)
        except Exception: pass
    try: _snap_all(s)
    except Exception as _e: print('snap failed',_e,flush=True)
    try: _after_how(s)
    except Exception as _e: print('after_how failed',_e,flush=True)
    try: _result_digits(s,layout(s) if getattr(s,'narr',None) else [])
    except Exception as _e: print('result digits failed',_e,flush=True)
    return d0
def _snap_all(s):
    """text first, then the voice: every reveal happens when ITS sentence starts, never mid-sentence and never while the
    previous sentence is still being read; several reveals in one sentence are spaced 0.3 s apart"""
    if not getattr(s,'narr',None) or getattr(s,'kind','')=='title': return
    L=layout(s)
    if not L: return
    def snap(t):
        for k,(ws,a,b,x) in enumerate(L):
            if t<b-0.01: return a+0.15 if t>=a-0.01 or k>=0 else t
        return t
    def snap_list(ts):
        o=[]
        for t in ts:
            n=snap(t)
            if o and n<o[-1]+0.3 and abs(n-o[-1])<0.01: n=o[-1]+0.3
            o.append(max(n,o[-1]) if o else n)
        return o
    vis=getattr(s,'vis',None)
    for v in (_leaves(vis) if vis else []):
        for at in ('times','rt','bt'):
            ts=getattr(v,at,None)
            if ts and isinstance(ts,list) and all(isinstance(x,(int,float)) for x in ts): setattr(v,at,snap_list(ts))
    bt=getattr(s,'bt',None)
    if bt and isinstance(bt,list) and getattr(s,'kind','')!='recap': s.bt=snap_list(bt)
def _after_how(s):
    """answer first, then 'Let us see how we get it', and only THEN the working text (never together with the answer)"""
    if not (getattr(s,'think',False) or getattr(s,'kind','')=='real') or len(getattr(s,'narr',[]))!=2: return
    L=layout(s)
    import os
    if os.environ.get('DBG'):
        print('DBG ta',round(s.ta,2),'dur',round(s.dur,2),[(round(a,2),round(b,2),x[:25]) for ws,a,b,x in L],[(type(v).__name__,[round(t,2) for t in getattr(v,'times',[])]) for v in _walk(getattr(s,'vis',None)) ] if getattr(s,'vis',None) else '',flush=True)
    j=next((i for i,x in enumerate(L) if re.search(r"(let us|let's|lets) (see|find|work)",x[3].lower())),None)
    if j is None: return
    t0=L[j][2]+0.25
    if getattr(s,'kind','')=='real':
        s.wt=max(getattr(s,'wt',None) or 0,t0); return
    # two steps stacked in one sentence: the first (the restated problem) belongs to the sentence before it
    def _sidx(t):
        for k,(ws,a,b,x) in enumerate(L):
            if a-0.01<=t<b: return k
        return len(L)-1
    for v in (_walk(getattr(s,'vis',None)) if getattr(s,'vis',None) else []):
        ts=getattr(v,'times',None)
        if ts and len(ts)>=2 and all(isinstance(x,(int,float)) for x in ts):
            k0=_sidx(ts[0])
            if _sidx(ts[1])==k0 and k0-1>j: ts[0]=L[k0-1][1]+0.15
    # visual working steps never before the 'let us see how we get it' sentence is finished
    def _clamp(ts):
        o=[]
        for i,t in enumerate(ts): o.append(max(t,t0 if i==0 else o[-1]+0.3,t0))
        return o
    for v in (_walk(getattr(s,'vis',None)) if getattr(s,'vis',None) else []):
        for at in ('times','rt','bt'):
            ts=getattr(v,at,None)
            if ts and isinstance(ts,list) and all(isinstance(x,(int,float)) for x in ts) and min(ts)<t0: setattr(v,at,_clamp(ts))
    lines=getattr(s,'lines',[]) or []
    idx=[i for i,l in enumerate(lines) if not str((l[0] if isinstance(l,tuple) else l)).lower().startswith('answer')]
    if not idx: return
    rest=L[j+1:]; lt=list(s.lt); n=len(idx); prev=t0-0.8
    for q,i in enumerate(idx):
        t=rest[min(len(rest)-1,int(q*len(rest)/n))][1]+0.2 if rest else t0+0.8*q
        t=max(t,t0,prev+0.8); prev=t; lt[i]=min(t,s.dur-0.6)
    s.lt=lt
def timing_ext(s): pass

# ---------- generic visuals (charts, grids, number lines ...): spread their animation over the narration
def _events(vis,s):
    import p4base as b4
    b4.setsec(s.sec)
    prev=None; ch=[]; t=0.0; end=min(s.dur,40)
    while t<end:
        im,d=b4.canvas(); vis(d,t,{'ta':None,'level':None})
        h=hash(im.resize((96,54)).tobytes())
        if prev is not None and h!=prev: ch.append(t)
        elif prev is None and h!=hash(b4.canvas()[0].resize((96,54)).tobytes()): ch.append(0.0)
        prev=h; t+=0.1
    ev=[]
    for x in ch:
        if not ev or x-ev[-1][1]>0.45: ev.append([x,x])
        else: ev[-1][1]=x
    _events.lens=[e[1]-e[0]+0.3 for e in ev]
    return [e[0] for e in ev]
def _warp_fn(vis,E,T):
    def fn(d,t,c):
        if t<=T[0]: tn=t*(E[0]/T[0]) if T[0]>0 else E[0]
        elif t>=T[-1]: tn=E[-1]+(t-T[-1])
        else:
            for i in range(len(T)-1):
                if T[i]<=t<T[i+1]:
                    tn=E[i]+(t-T[i])/(T[i+1]-T[i])*(E[i+1]-E[i]); break
        vis(d,tn,c)
    return fn
def _targets(E,L,s):
    K=len(E); m=len(L); T=[]
    for k in range(K):
        if m==1: t=L[0][1]+(k+0.5)/K*(L[0][2]-L[0][1])
        elif k==0: t=L[0][1]+0.3
        else:
            R=K-1
            if R<=m-1: idx=m-R+(k-1)
            else: idx=1+round((k-1)*(m-2)/max(1,R-1))
            q=L[min(idx,m-1)]; t=q[1]+0.3
        T.append(max(t,0.3))
    for k in range(1,K): T[k]=max(T[k],T[k-1]+0.4)
    lens=getattr(_events,'lens',[0.3]*K)
    out=[]
    for k,t in enumerate(T):
        ln=lens[k] if k<len(lens) else 0.3
        out.append(min(t,s.dur-1.0-ln))
    for k in range(1,K): out[k]=max(out[k],out[k-1]+0.4)
    return [max(0.3,t) for t in out]
def warp_generic(s,L):
    vis=getattr(s,'vis',None)
    if vis is None or getattr(s,'think',False) or s.kind=='real': return
    leaves=list(vis.parts) if hasattr(vis,'parts') else [vis]
    new=[]
    for p in leaves:
        if hasattr(p,'steps') and hasattr(p,'times'): new.append(p); continue
        if hasattr(p,'rt') and hasattr(p,'ndig'): new.append(p); continue
        if getattr(p,'nvis',None): new.append(p); continue
        if hasattr(p,'parts') or getattr(p,'synced',False): new.append(p); continue
        try: E=_events(p,s)
        except Exception as e: new.append(p); continue
        if len(E)==0: new.append(p); continue
        T=_targets(E,L,s)
        new.append(_warp_fn(p,E,T))
    if len(new)==1 and not hasattr(vis,'parts'): s.vis=new[0]
    else:
        def fn(d,t,c): [f(d,t,c) for f in new]
        s.vis=fn


# ---------- explain the working in words after the answer (your turn / real life)
def spoken(text):
    t=text
    for a,b in [('−',' minus '),('×',' times '),('÷',' divided by '),('+',' plus '),('(',''),(')',','),(' = ',' is '),('=',' is ')]:
        t=t.replace(a,b)
    t=re.sub(r'\s+',' ',t).strip().strip(',')
    if t.startswith('is '): t='which is '+t[3:]
    t=re.sub(r',\s*(minus|times|divided by|plus)',lambda m:' '+m.group(1),t)
    return t
def x_is_intro(x): return x.lower().startswith(('to divide','we can check','now '))
CUR=None
def explain(s):
    if not getattr(s,'narr',None) or len(s.narr)!=2: return
    try:
        from steps_text import N as _N
        if CUR in _N:
            ss=_sents(s.narr[1]); s.narr=[s.narr[0], ss[0]+' Let us see how we get it. '+_N[CUR]]
            if getattr(s,'kind','')=='real': s._whylast=True
            return
    except ImportError: pass
    vis=getattr(s,'vis',None)
    if vis is None: return
    cs=[v for v in _leaves(vis) if getattr(v,'colsay',None) and getattr(v,'creveal',False)]
    if cs:
        n1=s.narr[1]
        if not re.search(r'(Add the|Subtract the|Look at the) [a-z ]+: ',n1):
            ss=_sents(n1); rest=' '.join(ss[1:])
            s.narr=[s.narr[0], (ss[0]+' Let us see how we get it. '+' '.join(cs[0].colsay)+' '+rest).strip()]
            if s.kind=='real' and rest: s._whylast=True
        return
    steps=[]
    for v in _walk(vis): steps+=list(v.steps)
    bs=[x for v in _leaves(vis) for x in getattr(v,'bsay',[])]
    if bs and not steps:
        if len(s.narr[1].split())<14+6*len(bs): s.narr=[s.narr[0], s.narr[1].rstrip()+' Let us see how we get it. '+' '.join(bs)]
        return
    if not steps: return
    if len(s.narr[1].split())>=14+6*len(steps): return
    parts=[]
    for st in steps:
        text=st[0] if isinstance(st,tuple) else st
        if re.search(r'[A-Za-z]{3,}.*=|\d',text): parts.append(spoken(text)+'.')
    if not parts: return
    ss_=_sents(s.narr[1]); base_=s.narr[1].rstrip()
    if len(ss_)>1 and re.match(r'(The answer|It is|So )',ss_[0]) and all(re.search(r'\d',x_) for x_ in ss_[1:]): base_=ss_[0]  # the working is narrated step by step below, so drop the one-line version
    s.narr=[s.narr[0], base_+' Let us see how we get it. '+' '.join(parts)]
