from engrave import *
from horse import t,limb,grad
import math
S='stroke="rgb(0,0,%d)" stroke-width="%s" stroke-linejoin="round" stroke-linecap="round"'
def king(W=300,H=440):
    o=[]
    def p(d,fill,s=0,sw=2.6): o.append(f'<path d="{d}" fill="{fill}" {S%(s,sw)}/>')
    def ln(d,sw=2.2,c='rgb(0,0,0)'): o.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>')
    cx=150; wy=352; R=66
    # far leg
    p(limb([(158,232,34),(196,262,24),(184,304,16),(178,322,13)]),t(110,150,0)); p('M168,318 L186,320 C192,326 204,328 208,334 L206,341 L166,338Z',t(20))
    # wheel
    o.append(f'<circle cx="{cx}" cy="{wy}" r="{R}" fill="none" stroke="rgb(0,0,0)" stroke-width="11"/><circle cx="{cx}" cy="{wy}" r="{R}" fill="none" stroke="rgb(255,0,0)" stroke-width="2.2" stroke-dasharray="7 6"/><circle cx="{cx}" cy="{wy}" r="{R-9}" fill="none" stroke="rgb(0,0,0)" stroke-width="1.6"/>')
    for i in range(20):
        a=i*math.pi/10+.08; b=a+(.5 if i%2 else -.5); ln(f'M{cx+9*math.sin(b):.1f},{wy-9*math.cos(b):.1f} L{cx+(R-9)*math.sin(a):.1f},{wy-(R-9)*math.cos(a):.1f}',1.3)
    # fork, post, saddle
    p(f'M{cx-7},{wy} L{cx-5},262 L{cx+5},262 L{cx+7},{wy}Z',t(200,90,128)); o.append(f'<circle cx="{cx}" cy="{wy}" r="9" fill="rgb(255,0,128)" {S%(0,2.6)}/>')
    ln(f'M{cx+30},{wy-16} L{cx-30},{wy+16}',6); ln(f'M{cx-42},{wy+16} L{cx-20},{wy+16}',6); ln(f'M{cx+20},{wy-16} L{cx+42},{wy-16}',6)
    p('M112,246 C130,256 170,256 190,244 C188,262 168,264 150,266 C130,266 114,262 112,246Z',t(30))
    # robe behind
    p('M112,124 C92,160 76,206 58,262 C74,256 80,266 92,258 C102,268 110,256 122,262 L178,262 C190,256 198,268 208,258 C220,266 226,256 242,262 C224,206 208,160 188,124Z','url(#robe)',255)
    p('M58,262 C74,256 80,266 92,258 L98,240 C88,246 78,240 66,244Z',t(255)); p('M242,262 C226,256 220,266 208,258 L202,240 C212,246 222,240 234,244Z',t(255))
    for x,y in((72,252),(86,250),(228,252),(214,250)): ln(f'M{x},{y-3} l0,6',2.6)
    # near leg
    p(limb([(138,236,38),(104,276,26),(110,330,17),(114,350,13)]),'url(#legk)'); p('M104,346 L122,348 C126,354 136,356 142,361 L140,368 L102,366Z',t(20)); ln('M99,300 C106,305 114,305 121,301',2)
    # tunic
    p('M116,122 C108,160 108,206 110,246 C134,254 168,254 192,246 C194,206 192,160 184,122Z','url(#tunic)')
    p('M109,212 C134,222 168,222 193,212 L193,226 C168,236 134,236 109,226Z',t(235,0,128)); o.append(f'<rect x="141" y="215" width="20" height="18" rx="3" fill="rgb(255,0,128)" {S%(0,2.4)}/>')
    for y in(150,170,190): o.append(f'<circle cx="150" cy="{y}" r="3.4" fill="rgb(255,0,128)" {S%(0,1.8)}/>')
    # arms up
    for s in(1,-1):
        X=lambda x:150+s*(x-150)
        q=[(186,134,28),(222,146,24),(240,112,18),(244,92,14)] if s==1 else [(114,134,28),(78,146,24),(58,116,18),(52,98,14)]
        p(limb(q),t(140,(60 if s==1 else 120),255)); hx,hy=q[-1][:2]
        a=limb([(q[-1][0]-(q[-1][0]-q[-2][0])*.5,(q[-1][1]+q[-2][1])/2,19),(hx,hy,17)]); p(a,t(255))
        o.append(f'<path d="M{hx-9},{hy-2} C{hx-14},{hy-12} {hx-10},{hy-18} {hx-6},{hy-12} L{hx-5},{hy-20} C{hx-3},{hy-24} {hx},{hy-22} {hx},{hy-13} L{hx+3},{hy-21} C{hx+6},{hy-24} {hx+8},{hy-20} {hx+6},{hy-12} C{hx+12},{hy-18} {hx+14},{hy-12} {hx+9},{hy-2}Z" fill="rgb(255,0,0)" {S%(0,2.2)}/>')
    # ermine collar
    p('M108,132 C112,112 188,112 192,132 C200,146 180,156 150,158 C120,156 100,146 108,132Z',t(255))
    for x,y in((118,140),(134,146),(150,150),(166,146),(182,140)): ln(f'M{x},{y-3} l0,6 M{x-3},{y+2} l3,-3 l3,3',1.8)
    # head, beard, moustache
    p('M124,84 C124,60 176,60 176,84 L174,104 C170,124 130,124 126,104Z',t(255))
    p('M124,92 C126,100 134,104 140,102 C146,98 154,98 160,102 C166,104 174,100 176,92 C182,112 172,138 150,148 C128,138 118,112 124,92Z','url(#beard)')
    ln('M136,116 C138,126 142,132 146,138 M150,114 L150,142 M164,116 C162,126 158,132 154,138',1.6)
    p('M150,98 C142,92 132,96 122,88 C124,104 140,108 150,102 C160,108 176,104 178,88 C168,96 158,92 150,98Z',t(255),0,2)
    ln('M150,82 C146,90 146,93 150,94 M134,82 C137,79 142,79 144,82 M156,82 C158,79 163,79 166,82',2); o.append('<circle cx="140" cy="86" r="2.6" fill="rgb(0,0,0)"/><circle cx="161" cy="86" r="2.6" fill="rgb(0,0,0)"/>')
    o.append('<circle cx="131" cy="94" r="4.2" fill="rgb(255,0,255)"/><circle cx="169" cy="94" r="4.2" fill="rgb(255,0,255)"/>')
    # crown
    p('M120,68 L112,30 L130,48 L139,22 L150,44 L161,22 L170,48 L188,30 L180,68 C162,74 138,74 120,68Z','url(#crown)',0)
    p('M119,61 C138,68 162,68 181,61 L180,71 C162,78 138,78 120,71Z',t(255,0,128))
    for x,y in((112,28),(139,20),(161,20),(188,28)): o.append(f'<circle cx="{x}" cy="{y}" r="4.6" fill="rgb(255,0,255)" {S%(0,2)}/>')
    # juggled balls
    n=7
    for i in range(n):
        a=math.radians(-74+148*i/(n-1)); x=150+116*math.sin(a); y=106-128*math.cos(a)
        s=(128,255)[i%2]; o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="11" fill="url(#ball{s})" {S%(0,2.6)}/>')
    return ''.join(o)
rad=lambda s:f'<radialGradient id="ball{s}" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="{t(255,45,s)}"/><stop offset=".4" stop-color="{t(230,45,s)}"/><stop offset="1" stop-color="{t(60,45,s)}"/></radialGradient>'
DEFS='<defs>'+grad('robe',90,255,[(0,90),(.3,190),(.6,120),(1,60)],1,0)+grad('legk',60,0,[(0,235),(1,120)],1,0)+grad('tunic',0,0,[(0,240),(.55,205),(1,80)],1,0)+grad('beard',90,0,[(0,250),(1,140)],1,0)+grad('crown',90,128,[(0,250),(.5,220),(1,90)],1,0)+rad(128)+rad(255)+'</defs>'
