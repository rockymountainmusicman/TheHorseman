import sys
from engrave import *
import king,horse
K='/mnt/project-files/brand/umberfield-kit/png/umberfield-logo-on-'
def save(base,f): Image.fromarray(base.clip(0,255).astype('u1')).save(f+'.jpg',quality=90,subsampling=0)
def king_panel():
    W,H=900,590; PU='#55327a'; CR='#efe3c4'
    px,py,pw,ph=312,66,276,446
    rays=''.join(f'<path d="M450,300 L{450+700*math.cos(a):.0f},{300+700*math.sin(a):.0f} L{450+700*math.cos(a+.1309):.0f},{300+700*math.sin(a+.1309):.0f}Z" fill="#d9c5e0"/>' for a in [i*.2618 for i in range(24)])
    tear=lambda x,y,w,h:f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="#45265f" stroke="#efe3c4" stroke-width="2"/><rect x="{x+5}" y="{y+5}" width="{w-10}" height="{h-10}" rx="3" fill="none" stroke="#d9a942" stroke-width="1"/>'
    star=lambda x,y,r,c:'<path fill="'+c+'" d="M'+' L'.join(f'{x+(r if i%2==0 else r*.42)*math.sin(i*math.pi/5):.1f},{y-(r if i%2==0 else r*.42)*math.cos(i*math.pi/5):.1f}' for i in range(10))+'Z"/>'
    svg=f'''<svg width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="c"><rect x="{px+8}" y="{py+8}" width="{pw-16}" height="{ph-16}"/></clipPath><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#623c8b"/><stop offset="1" stop-color="#4a2a6b"/></linearGradient></defs>
    <rect width="{W}" height="{H}" fill="url(#g)"/><rect x="7" y="7" width="{W-14}" height="{H-14}" rx="8" fill="none" stroke="#d9a942" stroke-width="1.6"/>
    {tear(22,66,276,446)}{tear(602,66,276,446)}
    <rect x="{px+3}" y="{py+4}" width="{pw}" height="{ph}" fill="#2a1440"/><rect x="{px}" y="{py}" width="{pw}" height="{ph}" fill="{CR}"/><g clip-path="url(#c)">{rays}<path d="M300,478 C380,462 520,462 600,478 L600,520 L300,520Z" fill="#a884c4"/></g>
    <rect x="{px+8}" y="{py+8}" width="{pw-16}" height="{ph-16}" fill="none" stroke="#37194f" stroke-width="2.4"/><rect x="{px+12.5}" y="{py+12.5}" width="{pw-25}" height="{ph-25}" fill="none" stroke="#37194f" stroke-width=".9"/>
    {''.join(star(x,y,9,'#37194f') for x in(px+27,px+pw-27) for y in(py+28,py+ph-28))}
    <image x="724" y="529" width="150" height="{150*400/1720:.1f}" href="{uri(K+'dark.png')}"/></svg>'''
    base=np.asarray(shoot(svg,W,H,2,'kb.png').convert('RGB')).astype('f4').copy()
    w,h=270,424
    a=f'<svg width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{king.DEFS}<rect width="{w}" height="{h}" fill="rgb(255,255,0)"/><g transform="translate(5,36) scale(.867)">{king.king()}</g></svg>'
    paste(base,315,68,2,engrave(a,w,h,'k',pitch=2.9),CR,'#e0b04c','#a884c4','#37194f')
    n=noise(H*2,W*2,3,1.3)+noise(H*2,W*2,90,1.6); base+=n[...,None]
    save(base,'king-panel')
def horse_panel():
    W,H=860,600; INK='#33241a'; CR='#efe3c4'
    x0,y0,w0,h0=24,66,812,214
    hatch=''.join(f'<path d="M0,{y} H{W}" stroke="#8a6320" stroke-width="{.35+.25*((y*7)%5)/4:.2f}" opacity=".38"/>' for y in range(2,H,3))
    svg=f'''<svg width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6bf5c"/><stop offset=".35" stop-color="#d6a640"/><stop offset=".6" stop-color="#e3ba56"/><stop offset="1" stop-color="#c2902f"/></linearGradient></defs>
    <rect width="{W}" height="{H}" fill="url(#g)"/>{hatch}
    <rect x="7" y="7" width="{W-14}" height="{H-14}" fill="none" stroke="{INK}" stroke-width="2.2"/><rect x="12" y="12" width="{W-24}" height="{H-24}" fill="none" stroke="{INK}" stroke-width=".9"/>
    <rect x="500" y="296" width="336" height="160" fill="{CR}"/><rect x="500" y="296" width="336" height="160" fill="none" stroke="{INK}" stroke-width="2.4"/><rect x="505" y="301" width="326" height="150" fill="none" stroke="{INK}" stroke-width=".8"/><path d="M24,474 H836" stroke="{INK}" stroke-width="1.6"/><path d="M24,478 H836" stroke="{INK}" stroke-width=".7"/>
    <image x="688" y="{538}" width="146" height="{146*400/1720:.1f}" href="{uri(K+'light.png')}"/></svg>'''
    base=np.asarray(shoot(svg,W,H,2,'hb.png').convert('RGB')).astype('f4').copy()
    T=horse.t; import random; random.seed(4)
    hill=lambda d,v,a,s:f'<path d="{d}" fill="{T(v,a,s)}" stroke="rgb(0,0,{s})" stroke-width="2.2"/>'
    fir=lambda x,y,s:f'<path d="M{x},{y-34*s} L{x+9*s},{y-18*s} L{x+5*s},{y-19*s} L{x+13*s},{y-6*s} L{x+7*s},{y-7*s} L{x+16*s},{y+6*s} L{x-16*s},{y+6*s} L{x-7*s},{y-7*s} L{x-13*s},{y-6*s} L{x-5*s},{y-19*s} L{x-9*s},{y-18*s}Z" fill="rgb(0,0,0)"/>'
    stars=''.join(f'<path transform="translate({x},{y}) scale({s})" d="M0,-6 L1.4,-1.4 L6,0 L1.4,1.4 L0,6 L-1.4,1.4 L-6,0 L-1.4,-1.4Z" fill="rgb(255,0,0)"/>' for x,y,s in [(60,30,1),(118,62,.7),(170,24,.8),(40,92,.6),(238,44,.6),(620,28,.8),(700,56,1),(756,24,.7),(770,92,.6),(560,20,.6),(662,96,.6),(292,18,.7)])
    a=f'''<svg width="{w0}" height="{h0}" xmlns="http://www.w3.org/2000/svg">{horse.DEFS}<defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{T(45,0)}"/><stop offset=".85" stop-color="{T(185,0)}"/></linearGradient><clipPath id="w"><path d="M22,2 H{w0-22} A20,20 0 0 0 {w0-2},22 V{h0-22} A20,20 0 0 0 {w0-22},{h0-2} H22 A20,20 0 0 0 2,{h0-22} V22 A20,20 0 0 0 22,2Z"/></clipPath></defs>
    <rect width="{w0}" height="{h0}" fill="rgb(255,255,0)"/><g clip-path="url(#w)"><rect width="{w0}" height="{h0}" fill="url(#sky)"/>{stars}
    <circle cx="436" cy="102" r="92" fill="rgb(255,0,128)" stroke="rgb(0,0,0)" stroke-width="2"/>
    {hill('M-5,150 C90,118 170,130 250,152 C340,130 470,140 560,150 C650,118 740,122 820,146 V220 H-5Z',222,25,0)}
    {''.join(fir(x,y,s) for x,y,s in [(40,146,1),(66,142,.8),(96,142,1.1),(690,136,1),(716,138,.8),(744,140,1.15),(778,146,.9),(140,144,.7),(652,140,.7)])}
    {hill('M-5,196 C120,176 260,188 400,194 C560,200 700,178 820,190 V220 H-5Z',205,6,128)}
    <g transform="translate(256,8) scale(.71)">{horse.horse()}</g></g>
    <path d="M22,2 H{w0-22} A20,20 0 0 0 {w0-2},22 V{h0-22} A20,20 0 0 0 {w0-22},{h0-2} H22 A20,20 0 0 0 2,{h0-22} V22 A20,20 0 0 0 22,2Z" fill="none" stroke="rgb(0,0,0)" stroke-width="3.4"/></svg>'''
    paste(base,x0,y0,2,engrave(a,w0,h0,'h',pitch=2.7),CR,'#d9a24a','#a8452e',INK)
    base+=(noise(H*2,W*2,3,1.6)+noise(H*2,W*2,90,1.8))[...,None]
    save(base,'horse-panel')
import math
{'k':king_panel,'h':horse_panel}[sys.argv[1]]()
