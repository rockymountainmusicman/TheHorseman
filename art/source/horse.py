from engrave import *
import math
def t(v,a=0,s=0): return f'rgb({int(v)},{int(a/180*255)},{s})'
def limb(pts,open_=0):  # [(x,y,width)...] -> tapered smooth path
    import numpy as np
    P=np.array(pts,float); n=len(P); out=[]
    for i in range(n-1):
        p0=P[max(i-1,0)];p1=P[i];p2=P[i+1];p3=P[min(i+2,n-1)]
        for k in range(14):
            u=k/14; out.append(.5*((2*p1)+(-p0+p2)*u+(2*p0-5*p1+4*p2-p3)*u*u+(-p0+3*p1-3*p2+p3)*u**3))
    out.append(P[-1]); Q=np.array(out); d=np.gradient(Q[:,:2],axis=0); d/=np.linalg.norm(d,axis=1)[:,None]+1e-9
    nrm=np.stack([-d[:,1],d[:,0]],1)*Q[:,2:3]/2; L=Q[:,:2]+nrm; R=(Q[:,:2]-nrm)[::-1]
    f=lambda q:' L'.join(f'{x:.1f},{y:.1f}' for x,y in q)
    if open_: k=int(len(L)*open_); return 'M'+f(np.concatenate([L,R]))+'Z','M'+f(L[k:])+' L'+f(R[:len(R)-k])
    return 'M'+f(np.concatenate([L,R]))+'Z'
def horse():
    o=[]
    far=dict(fill=80); 
    def p(d,fill,sw=2.4): o.append(f'<path d="{d}" fill="{fill}" stroke="rgb(0,0,0)" stroke-width="{sw}" stroke-linejoin="round"/>')
    c=lambda v,a=20:t(v,a,0); m=lambda v,a:t(v,a,128)
    hoof=lambda x,y,r:o.append(f'<g transform="translate({x},{y}) rotate({r})"><path d="M-6,-6 L6,-6 L9,6 L-8,6Z" fill="rgb(0,0,0)"/></g>')
    # far legs
    p(limb([(318,196,34),(352,214,19),(392,205,12),(420,226,9),(432,236,8)]),c(95)); hoof(436,241,-50)
    p(limb([(176,190,44),(142,214,24),(112,222,13),(82,246,10),(70,252,8)]),c(95)); hoof(64,255,70)
    # tail
    p('M150,146 C120,118 96,140 70,128 C50,120 40,130 18,122 C34,140 50,142 60,146 C44,150 36,158 20,156 C44,172 66,164 82,164 C74,172 66,176 58,182 C90,184 120,178 154,168Z',m(150,150))
    # body + neck + head, one outline
    p('M146,150 C160,130 196,130 226,142 C250,150 270,146 292,136 C312,122 330,96 352,76 C358,68 366,62 374,60 L376,46 L386,58 C396,60 404,68 412,80 C422,92 436,102 442,110 C446,118 440,128 430,127 C422,126 416,122 406,118 C396,116 388,114 380,118 C368,134 358,156 352,180 C346,204 326,220 300,220 C270,224 236,214 208,220 C180,226 150,214 144,190 C140,174 140,160 146,150Z','url(#body)')
    # near legs
    def leg(pts,fill,op):
        a,b=limb(pts,op); o.append(f'<path d="{a}" fill="{fill}"/><path d="{b}" fill="none" stroke="rgb(0,0,0)" stroke-width="2.4" stroke-linejoin="round"/>')
    leg([(310,196,44),(352,200,24),(400,178,14),(436,190,10),(452,194,8)],'url(#leg)',.2); hoof(458,195,-80)
    leg([(180,182,62),(146,196,34),(116,184,15),(80,204,11),(60,204,9)],'url(#leg)',.22); hoof(54,204,92)
    # mane
    p('M376,58 C356,58 342,66 330,80 C322,78 314,82 304,82 C314,88 318,90 320,94 C308,96 302,102 290,104 C302,108 308,110 310,114 C300,118 294,126 284,130 C296,136 308,134 316,126 C334,108 350,84 376,70Z',m(150,140))
    # horn
    p('M388,60 L440,0 L401,68 C397,70 390,66 388,60Z',t(255,0,128),2.4)
    for k in (.18,.36,.54,.72): x,y=394+(440-394)*k,64-64*k; r=7*(1-k); o.append(f'<path d="M{x-r},{y-r*.9} Q{x+r*.2},{y-r*.1} {x+r*.9},{y+r*.9}" fill="none" stroke="rgb(0,0,0)" stroke-width="1.8"/>')
    # face
    o.append('<circle cx="394" cy="80" r="3.4" fill="rgb(0,0,0)"/><path d="M432,112 l5,3 M414,112 C422,118 430,120 438,119 M388,100 C392,108 390,114 384,117" stroke="rgb(0,0,0)" stroke-width="2.2" fill="none"/>')
    # bridle and reins
    o.append('<path d="M412,82 C410,94 412,106 408,118 M384,62 C386,80 396,98 411,98 M410,108 C376,126 340,126 306,112" stroke="rgb(0,0,0)" stroke-width="2.6" fill="none"/>')
    # saddle cloth
    p('M226,140 C246,150 268,148 286,138 L292,178 C268,190 246,190 230,180Z',t(235,0,255))
    o.append('<path d="M233,173 C250,182 270,182 289,171" stroke="rgb(0,0,255)" stroke-width="2" fill="none"/>')
    # cape
    p('M262,54 C236,58 216,44 192,52 C174,58 160,48 138,56 C150,66 158,68 164,74 C150,76 140,84 126,84 C146,100 168,98 184,104 C176,110 170,112 164,120 C196,126 232,118 252,126 C262,104 272,82 282,64Z','url(#cape)')
    # rider: near leg, torso, arm
    p(limb([(256,126,34),(284,146,28),(272,176,17),(266,196,13)]),t(120,60,0)); p('M258,190 L276,192 C280,198 290,200 296,204 L294,210 L256,206Z',t(20))
    p('M244,132 C240,104 250,70 274,52 C288,50 298,60 298,74 C296,98 284,116 276,136Z','url(#coat)')
    p(limb([(280,70,20),(300,96,16),(326,102,11)]),t(150,120,0)); o.append('<circle cx="330" cy="103" r="6.5" fill="rgb(255,0,0)" stroke="rgb(0,0,0)" stroke-width="2.2"/>')
    # head and hat
    p('M276,50 L276,34 C280,24 298,24 302,34 C304,38 308,42 306,44 L303,46 C303,54 296,58 288,57Z',t(255))
    o.append('<path d="M274,26 L290,28 C288,36 286,42 284,50 C280,56 272,56 268,50 C272,42 272,34 274,26Z" fill="rgb(40,60,0)" stroke="rgb(0,0,0)" stroke-width="1.6"/>')
    p('M250,30 C266,34 292,34 318,28 C312,22 306,20 302,20 C300,6 280,2 272,8 C268,12 268,18 268,22 C260,24 254,26 250,30Z',t(25)); o.append('<path d="M269,21 C280,25 292,24 302,20" stroke="rgb(255,0,255)" stroke-width="3" fill="none"/><path d="M296,38 l3,0 M296,50 l6,-1" stroke="rgb(0,0,0)" stroke-width="1.8"/>')
    return ''.join(o)
grad=lambda id,a,s,st,x2=0,y2=1:f'<linearGradient id="{id}" x1="0" y1="0" x2="{x2}" y2="{y2}">'+''.join(f'<stop offset="{o}" stop-color="{t(v,a,s)}"/>' for o,v in st)+'</linearGradient>'
DEFS='<defs>'+''.join(f'<linearGradient id="{i}" gradientUnits="userSpaceOnUse" x1="0" y1="50" x2="0" y2="225">'+''.join(f'<stop offset="{o}" stop-color="{t(v,12,0)}"/>' for o,v in [(0,255),(.42,250),(.72,190),(1,105)])+'</linearGradient>' for i in('body','leg'))+grad('cape',160,255,[(0,235),(.5,170),(1,90)])+grad('coat',100,0,[(0,215),(1,90)],1,0)+'</defs>'
