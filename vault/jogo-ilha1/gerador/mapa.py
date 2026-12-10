import math, random, sys
from base import *
CX,CY=450,384
import base; base.CX,base.CY=CX,CY
P=local_poly()
PX=[T(*p) for p in P]
def pathpts(pts,close=True,prec=1):
    s="M"+" L".join(f"{x:.{prec}f},{y:.{prec}f}" for x,y in pts)
    return s+(" Z" if close else "")
def smooth(pts,close=False):
    # Catmull-Rom to cubic bezier
    p=pts[:]
    if close: p=[p[-1]]+p+[p[0],p[1]]
    else: p=[p[0]]+p+[p[-1]]
    d=f"M{p[1][0]:.1f},{p[1][1]:.1f}"
    for i in range(1,len(p)-2):
        p0,p1,p2,p3=p[i-1],p[i],p[i+1],p[i+2]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6)
        c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    return d+(" Z" if close else "")
def ellipse_pts(u,v,rx,ry,n=10,seed=1,wob=0.14):
    r=random.Random(seed); pts=[]
    for i in range(n):
        t=2*math.pi*i/n; k=1+r.uniform(-wob,wob)
        pts.append(T(u+rx*k*math.cos(t), v+ry*k*math.sin(t)))
    return pts
BR="#4a2f1d"; BRD="#2a1a10"; BRASS="#b88a3e"; BRASSL="#e2c47a"; PARCH="#eadcb6"; CREAM="#f4e8d0"
SEA="#b9cfc4"; SEA2="#cfdccb"; SEA3="#dfe6cf"
SAND="#e3cd92"; GRASS="#a3ad68"; GRASS2="#93a05a"; FOREST="#566f3d"; WATER="#5b8fa6"; WATERD="#2f5568"
MOUNT="#8c6c49"; MOUNTD="#6a4f35"; SWAMP="#6f7f4f"
FONT="font-family=\"Fondamento,'Palatino Linotype',Georgia,serif\""
DEFS=f'''<defs>
<clipPath id="win"><rect x="26" y="56" width="848" height="640" rx="6"/></clipPath>
<clipPath id="isl"><path d="{pathpts(PX)}"/></clipPath>
<g id="tree"><ellipse cx="0" cy="-3" rx="5.2" ry="5.6" fill="#4b6636"/><ellipse cx="-1.4" cy="-4.6" rx="2.6" ry="2.6" fill="#6a8548"/><rect x="-0.7" y="1.5" width="1.4" height="3" fill="#3a2a1c"/></g>
<g id="tree2"><path d="M0,-9 L5,1 L-5,1 Z" fill="#3f5a33"/><path d="M0,-9 L5,1 L0,1 Z" fill="#344b2b"/><rect x="-0.7" y="1" width="1.4" height="2.4" fill="#3a2a1c"/></g>
<g id="peak"><path d="M-10,6 L0,-13 L10,6 Z" fill="{MOUNT}" stroke="{BRD}" stroke-width="0.7" stroke-linejoin="round"/><path d="M0,-13 L10,6 L2,6 Z" fill="{MOUNTD}"/><path d="M0,-13 L-3.2,-6.6 L-1,-7.6 L0.6,-6 L2.4,-7.4 Z" fill="{CREAM}"/></g>
<g id="hill"><path d="M-9,4 Q0,-9 9,4 Z" fill="#b9ab6c" stroke="#7d6e3f" stroke-width="0.7"/></g>
<g id="house"><path d="M-6,0 L-6,-6 L0,-11 L6,-6 L6,0 Z" fill="{PARCH}" stroke="{BRD}" stroke-width="1"/><path d="M-7.5,-5.5 L0,-12 L7.5,-5.5 Z" fill="{BRASS}" stroke="{BRD}" stroke-width="1"/></g>
<g id="port"><circle r="9" fill="{BRASS}" stroke="{BRD}" stroke-width="1.3"/><circle r="5.4" fill="{PARCH}" stroke="{BRD}" stroke-width="0.8"/><path d="M0,-3.5 L0,3.6 M-3,0 L3,0 M-3,1.6 Q0,5 3,1.6" fill="none" stroke="{BRD}" stroke-width="1.2" stroke-linecap="round"/></g>
<g id="tent"><path d="M-7,3 L0,-8 L7,3 Z" fill="#c45f3c" stroke="{BRD}" stroke-width="1" stroke-linejoin="round"/><path d="M0,-8 L0,3 L-2.4,3 Z" fill="#8f3f27"/></g>
<g id="ruin"><rect x="-7" y="-2" width="3" height="8" fill="#cdbf9b" stroke="{BRD}" stroke-width="0.8"/><rect x="-1.5" y="-7" width="3" height="13" fill="#cdbf9b" stroke="{BRD}" stroke-width="0.8"/><rect x="4" y="1" width="3" height="5" fill="#cdbf9b" stroke="{BRD}" stroke-width="0.8"/></g>
<g id="cave"><path d="M-8,5 Q-8,-8 0,-8 Q8,-8 8,5 Z" fill="#7a5f42" stroke="{BRD}" stroke-width="1"/><path d="M-3.5,5 Q-3.5,-2.5 0,-2.5 Q3.5,-2.5 3.5,5 Z" fill="{BRD}"/></g>
<g id="light"><path d="M-4,6 L-2.4,-6 L2.4,-6 L4,6 Z" fill="{PARCH}" stroke="{BRD}" stroke-width="1"/><rect x="-3" y="-10" width="6" height="4" fill="{BRASS}" stroke="{BRD}" stroke-width="1"/><path d="M-9,-8 L-3,-8 M3,-8 L9,-8" stroke="{BRASSL}" stroke-width="1.4"/></g>
<g id="star"><path d="M0,-12 L3,-3.6 L12,-3.6 L4.8,1.8 L7.4,10.4 L0,5.2 L-7.4,10.4 L-4.8,1.8 L-12,-3.6 L-3,-3.6 Z" fill="{BRASSL}" stroke="{BRD}" stroke-width="1.2" stroke-linejoin="round"/></g>
<g id="temple"><path d="M-7,3 L-7,-3 L0,-8 L7,-3 L7,3 Z" fill="{PARCH}" stroke="{BRD}" stroke-width="1"/><rect x="-4.6" y="-2" width="1.8" height="5" fill="{BRD}"/><rect x="-0.9" y="-2" width="1.8" height="5" fill="{BRD}"/><rect x="2.8" y="-2" width="1.8" height="5" fill="{BRD}"/></g>
<g id="bridge"><rect x="-9" y="-3" width="18" height="6" fill="#9a7447" stroke="{BRD}" stroke-width="1"/><path d="M-6,-3 L-6,3 M-2,-3 L-2,3 M2,-3 L2,3 M6,-3 L6,3" stroke="{BRD}" stroke-width="0.7"/></g>
<g id="fence"><path d="M-7,0 L7,0 M-5,-3 L-5,3 M0,-3 L0,3 M5,-3 L5,3" stroke="#6a4f35" stroke-width="1.2" fill="none"/></g>
<g id="reed"><path d="M-4,3 L-4,-4 M0,3 L0,-6 M4,3 L4,-3" stroke="#4d5b34" stroke-width="1.3"/><path d="M-6,4 Q0,1 6,4" stroke="{WATER}" stroke-width="1.2" fill="none"/></g>
<g id="tower"><path d="M-5,6 L-3,-6 M5,6 L3,-6 M-4,0 L4,0" stroke="#6a4f35" stroke-width="1.6"/><rect x="-6" y="-10" width="12" height="5" fill="#9a7447" stroke="{BRD}" stroke-width="1"/><path d="M-8,-10 L0,-16 L8,-10 Z" fill="{BRASS}" stroke="{BRD}" stroke-width="1"/></g>
<g id="mill"><path d="M-5,6 L-3,-6 L3,-6 L5,6 Z" fill="{PARCH}" stroke="{BRD}" stroke-width="1"/><path d="M0,-6 L-9,-13 M0,-6 L9,1 M0,-6 L9,-13 M0,-6 L-9,1" stroke="#6a4f35" stroke-width="1.6"/><circle cy="-6" r="1.8" fill="{BRD}"/></g>
<g id="pier"><rect x="-14" y="-2.5" width="28" height="5" fill="#9a7447" stroke="{BRD}" stroke-width="1"/><path d="M-9,-2.5 L-9,2.5 M-3,-2.5 L-3,2.5 M3,-2.5 L3,2.5 M9,-2.5 L9,2.5" stroke="{BRD}" stroke-width="0.7"/></g>
<g id="boat"><path d="M-8,0 Q0,7 8,0 L6,-2 L-6,-2 Z" fill="#8a5a36" stroke="{BRD}" stroke-width="1"/><path d="M0,-2 L0,-9 L5,-3 Z" fill="{CREAM}" stroke="{BRD}" stroke-width="0.8"/></g>
<g id="stilt"><rect x="-7" y="-8" width="14" height="7" fill="{PARCH}" stroke="{BRD}" stroke-width="1"/><path d="M-8,-8 L0,-14 L8,-8 Z" fill="#8a5a36" stroke="{BRD}" stroke-width="1"/><path d="M-5,-1 L-5,5 M5,-1 L5,5" stroke="#6a4f35" stroke-width="1.5"/></g>
<g id="bigtree"><ellipse cx="0" cy="-9" rx="12" ry="11" fill="#3f5a33" stroke="{BRD}" stroke-width="0.8"/><ellipse cx="-3" cy="-12" rx="6" ry="5" fill="#5f7d44"/><rect x="-2.4" y="0" width="4.8" height="7" fill="#3a2a1c"/></g>
</defs>'''
VIEW=None
TRIES=3000
def place_scatter(poly_inside, shape_fn, spacing, seed, tries=None, margin=26, avoid=None, density=1.0):
    r=random.Random(seed); out=[]
    for _ in range(tries or TRIES):
        u,v=shape_fn(r)
        if r.random()>density: continue
        x,y=T(u,v)
        if VIEW and not (abs(x-VIEW[0])<VIEW[2] and abs(y-VIEW[1])<VIEW[3]): continue
        if not inside(PX,x,y) or dist_edge(PX,x,y)<margin: continue
        if avoid and any(a(x,y) for a in avoid): continue
        if any((x-a)**2+(y-b)**2<spacing**2 for a,b,_ in out): continue
        out.append((x,y,r.random()))
    return out
def ell_fn(u,v,rx,ry):
    def f(r):
        a=r.uniform(0,2*math.pi); k=math.sqrt(r.random())
        return u+rx*k*math.cos(a), v+ry*k*math.sin(a)
    return f
def circ_avoid(u,v,rx,ry):
    cx,cy=T(u,v)
    rr=max(rx,ry)
    return lambda x,y: ((x-cx)**2+(y-cy)**2)<rr*rr
def build(var, fname):
    global VIEW,TRIES
    Z=var.get('zoom'); spf=Z['spf'] if Z else 1; gk=Z['gk'] if Z else 1
    VIEW=(Z['cx'],Z['cy'],Z['hw']+40,Z['hh']+40) if Z else None
    TRIES=24000 if Z else 3000
    o=[]
    A=o.append
    A(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="820" viewBox="0 0 900 820" role="img"><title>{var["title"]}</title><desc>{var["desc"]}</desc>')
    A(DEFS)
    A(f'<rect width="900" height="820" rx="16" fill="{BR}"/>')
    A(f'<rect x="8" y="8" width="884" height="804" rx="12" fill="none" stroke="{BRASSL}" stroke-width="1.2" stroke-dasharray="5 4" opacity="0.7"/>')
    # title plaque
    A(f'<rect x="250" y="12" width="400" height="38" rx="6" fill="{BRASS}" stroke="{BRD}" stroke-width="2"/><rect x="255" y="17" width="390" height="28" rx="4" fill="none" stroke="{BRD}" stroke-width="0.8"/>')
    A(f'<text x="450" y="37" text-anchor="middle" {FONT} font-size="18" font-weight="700" fill="{BRD}">{var["plaque"]}</text>')
    # window
    A(f'<rect x="26" y="56" width="848" height="640" rx="6" fill="{SEA}" stroke="{BRD}" stroke-width="3"/>')
    A('<g clip-path="url(#win)">')
    if Z: A(f'<g transform="translate(450,376) scale({Z["k"]}) translate({-Z["cx"]:.1f},{-Z["cy"]:.1f})">')
    # shallows rings
    pa=pathpts(PX)
    A(f'<path d="{pa}" fill="none" stroke="{SEA3}" stroke-width="120" stroke-linejoin="round" opacity="0.55"/>')
    A(f'<path d="{pa}" fill="none" stroke="{SEA2}" stroke-width="78" stroke-linejoin="round" opacity="0.8"/>')
    A(f'<path d="{pa}" fill="none" stroke="#e6ecd5" stroke-width="34" stroke-linejoin="round"/>')
    # wave marks
    r=random.Random(7)
    for _ in range(0 if Z else 70):
        x=r.uniform(40,860); y=r.uniform(70,690)
        if inside(PX,x,y) or dist_edge(PX,x,y)<62: continue
        A(f'<path d="M{x:.0f},{y:.0f} q6,-5 12,0 q6,5 12,0" fill="none" stroke="#8fb0aa" stroke-width="1.1" opacity="0.8"/>')
    # neighbors
    for (nx,ny,nr,lab) in ([] if Z else var.get("neigh",[])):
        rr=random.Random(int(nx)); pts=[]
        for i in range(9):
            t=2*math.pi*i/9; k=1+rr.uniform(-0.15,0.15)
            pts.append((nx+nr*k*math.cos(t), ny+nr*0.7*k*math.sin(t)))
        A(f'<path d="{smooth(pts,True)}" fill="#d8d4b2" stroke="#8a8460" stroke-width="1.2" stroke-dasharray="4 3" opacity="0.85"/>')
        A(f'<text x="{nx:.0f}" y="{ny+4:.0f}" text-anchor="middle" {FONT} font-size="11" font-style="italic" fill="#6b6444">{lab}</text>')
    # land
    A(f'<path d="{pa}" fill="{SAND}" stroke="{BRD}" stroke-width="2.2" stroke-linejoin="round"/>')
    A('<g clip-path="url(#isl)">')
    A(f'<path d="{pa}" fill="none" stroke="{GRASS}" stroke-width="64" stroke-linejoin="round"/>')
    A(f'<path d="{pa}" fill="none" stroke="#c9c487" stroke-width="30" stroke-linejoin="round" opacity="0.9"/>')
    A(f'<path d="{pa}" fill="none" stroke="{SAND}" stroke-width="22" stroke-linejoin="round"/>')
    # grass patches
    for (u,v,rx,ry,col,seed) in var.get("meadows",[]):
        A(f'<path d="{smooth(ellipse_pts(u,v,rx,ry,12,seed),True)}" fill="{col}" opacity="0.9"/>')
    # swamp
    for (u,v,rx,ry,seed) in var.get("swamp",[]):
        A(f'<path d="{smooth(ellipse_pts(u,v,rx,ry,10,seed,0.2),True)}" fill="{SWAMP}" opacity="0.95"/>')
        rr=random.Random(seed)
        for _ in range(9):
            a=rr.uniform(0,6.28); k=math.sqrt(rr.random())
            x,y=T(u+rx*k*math.cos(a)*0.85, v+ry*k*math.sin(a)*0.85)
            A(f'<use href="#reed" x="{x:.0f}" y="{y:.0f}"/>')
    # fields
    for (u,v,w,h) in var.get("fields",[]):
        x,y=T(u,v)
        A(f'<g transform="translate({x:.0f},{y:.0f}) rotate({math.degrees(ROT):.0f})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" fill="#d6c46a" stroke="#8d7a33" stroke-width="0.8"/>'+"".join(f'<path d="M{-w/2},{-h/2+i*h/5:.1f} L{w/2},{-h/2+i*h/5:.1f}" stroke="#a89443" stroke-width="0.8"/>' for i in range(1,5))+'</g>')
    # lakes (under rivers)
    for (pts,) in [(l,) for l in var.get("lakes",[])]:
        pp=[T(*q) for q in pts]
        A(f'<path d="{smooth(pp,True)}" fill="{WATER}" stroke="{WATERD}" stroke-width="2.4" stroke-linejoin="round"/>')
        A(f'<path d="{smooth(pp,True)}" fill="none" stroke="#8cb8c8" stroke-width="1" opacity="0.7" transform="translate(0,2)"/>')
    for (u,v,rx,ry) in var.get("templo",[]):
        x,y=T(u,v)
        # base de rocha (penhasco) e topo elevado
        A(f'<ellipse cx="{x:.1f}" cy="{y+4:.1f}" rx="{rx+3}" ry="{ry+3}" fill="#6a4f35" stroke="{BRD}" stroke-width="1.6"/>')
        A(f'<ellipse cx="{x:.1f}" cy="{y+1:.1f}" rx="{rx+3}" ry="{ry+2}" fill="#8c6c49" stroke="{BRD}" stroke-width="1"/>')
        for k in range(9):
            a=math.radians(20+k*20)
            px_=x+(rx+1)*math.cos(a); py_=y+4+(ry+1)*math.sin(a)
            A(f'<path d="M{px_:.1f},{py_-5:.1f} L{px_:.1f},{py_+1:.1f}" stroke="#4d3826" stroke-width="1" opacity="0.7"/>')
        # cachoeira: filetes caindo da borda do topo para o lago
        for ang,ln in [(-160,9),(-125,8),(-55,8),(-20,9),(15,7),(165,7)]:
            a=math.radians(ang)
            px_=x+(rx-1)*math.cos(a); py_=y+(ry-2)*math.sin(a)
            A(f'<path d="M{px_:.1f},{py_:.1f} L{px_:.1f},{py_+ln+4:.1f}" stroke="#eaf4f6" stroke-width="2.6" stroke-linecap="round" opacity="0.95"/>')
            A(f'<path d="M{px_:.1f},{py_+1:.1f} L{px_:.1f},{py_+ln+3:.1f}" stroke="#8cb8c8" stroke-width="1" stroke-linecap="round"/>')
            A(f'<ellipse cx="{px_:.1f}" cy="{py_+ln+5:.1f}" rx="5" ry="2" fill="none" stroke="#eaf4f6" stroke-width="1.1" opacity="0.9"/>')
        A(f'<ellipse cx="{x:.1f}" cy="{y-3:.1f}" rx="{rx-3}" ry="{ry-4}" fill="#a9b36c" stroke="{BRD}" stroke-width="1"/>')
        A(f'<use href="#temple" transform="translate({x:.1f},{y-3:.1f}) scale(1.7)"/>')
    for (u,v,rx,ry,seed) in var.get("islets",[]):
        A(f'<path d="{smooth(ellipse_pts(u,v,rx,ry,9,seed),True)}" fill="{SAND}" stroke="{BRD}" stroke-width="1.4"/>')
    # rivers
    for pts in var.get("rivers",[]):
        pp=[T(*q) for q in pts]
        d=smooth(pp)
        A(f'<path d="{d}" fill="none" stroke="{WATERD}" stroke-width="5.4" stroke-linecap="round"/>')
        A(f'<path d="{d}" fill="none" stroke="#86b6c8" stroke-width="3" stroke-linecap="round"/>')
    A('</g>')
    # mountains and trees (drawn above, but only inside island by sampling)
    lakeC=[]
    def poly_avoid(poly,m):
        return lambda x,y: inside(poly,x,y) or dist_edge(poly,x,y)<m
    for l in var.get("lakes",[]):
        lp=[T(*q) for q in l]; lakeC.append(poly_avoid(lp,10))
    for (u,v,rx,ry,seed) in var.get("islets",[]):
        lakeC.append(circ_avoid(u,v,rx+6,ry+6))
    for pts in var.get("rivers",[]):
        dense=[]
        for i in range(len(pts)-1):
            for k in range(12):
                f=k/12; dense.append(T(pts[i][0]+(pts[i+1][0]-pts[i][0])*f, pts[i][1]+(pts[i+1][1]-pts[i][1])*f))
        lakeC.append(lambda x,y,d=dense: min((x-a)**2+(y-b)**2 for a,b in d)<11**2)
    for (typ,u,v,label,dx,dy) in var["places"]:
        lakeC.append(circ_avoid(u,v,18,18))
    for sw in var.get("swamp",[]):
        lakeC.append(circ_avoid(sw[0],sw[1],sw[2]*0.9,sw[3]*0.9))
    for f in var.get("fields",[]):
        lakeC.append(circ_avoid(f[0],f[1],24,24))
    items=[]
    for (u,v,rx,ry,sp,seed,kind) in var.get("mount",[]):
        pts=place_scatter(None, ell_fn(u,v,rx,ry), sp*spf, seed, margin=24, avoid=lakeC)
        for x,y,rr in pts:
            d=math.hypot(*(np-nq for np,nq in zip((x,y),T(u,v))))/max(rx,ry)
            sc=(1.25-0.5*d)*(0.9+0.25*rr)*gk
            items.append((y,f'<use href="#{kind}" transform="translate({x:.0f},{y:.0f}) scale({sc:.2f})"/>'))
    for (u,v,rx,ry,sp,seed,dens) in var.get("forest",[]):
        pts=place_scatter(None, ell_fn(u,v,rx,ry), sp*spf, seed, margin=24, avoid=lakeC+[circ_avoid(*b) for b in var.get("clear",[])], density=dens)
        for x,y,rr in pts:
            kind="tree2" if rr<0.35 else "tree"
            sc=(0.85+0.4*rr)*gk
            items.append((y,f'<use href="#{kind}" transform="translate({x:.0f},{y:.0f}) scale({sc:.2f})"/>'))
    for (u,v,rx,ry,sp,seed) in var.get("hills",[]):
        pts=place_scatter(None, ell_fn(u,v,rx,ry), sp*spf, seed, margin=26, avoid=lakeC)
        for x,y,rr in pts:
            items.append((y,f'<use href="#hill" transform="translate({x:.0f},{y:.0f}) scale({(0.9+0.5*rr)*gk:.2f})"/>'))
    items.sort()
    A("".join(s for _,s in items))
    # places
    warn=[]
    for (typ,u,v,label,dx,dy) in var["places"]:
        x,y=T(u,v)
        if not inside(PX,x,y) and typ not in ("temple",): warn.append((label,u,v))
        sc=(1.25 if typ in("port","star") else 1.0)*gk*(Z.get("pk",1) if Z else 1)
        A(f'<use href="#{typ}" transform="translate({x:.0f},{y:.0f}) scale({sc})"/>')
        if label and not Z:
            A(f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="middle" {FONT} font-size="12.5" font-weight="700" fill="{BRD}" stroke="{CREAM}" stroke-width="3.4" paint-order="stroke" stroke-linejoin="round">{label}</text>')
    for (u,v,t) in ([] if Z else var.get("regions",[])):
        x,y=T(u,v)
        A(f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="middle" {FONT} font-size="13" font-style="italic" fill="#3b2a1a" stroke="{CREAM}" stroke-width="3" paint-order="stroke" opacity="0.92" letter-spacing="1.5">{t}</text>')
    if Z:
        A('</g>')
        A(var.get('overlay',''))
    # compass rose
    cx,cy=96,628
    A(f'<g transform="translate({cx},{cy})"><circle r="40" fill="{PARCH}" opacity="0.7" stroke="{BRD}" stroke-width="1.4"/><circle r="31" fill="none" stroke="{BRD}" stroke-width="0.8"/><path d="M0,-37 L6,0 L0,37 L-6,0 Z" fill="{BRD}"/><path d="M-37,0 L0,-6 L37,0 L0,6 Z" fill="#7a5a3a"/><path d="M0,-37 L6,0 L-6,0 Z" fill="#b2342a"/><circle r="4" fill="{BRASS}" stroke="{BRD}" stroke-width="1"/><text x="0" y="-45" text-anchor="middle" {FONT} font-size="14" font-weight="700" fill="{BRD}">N</text></g>')
    # scale bar 500 studs = 165px
    kb=165 if not Z else 33*Z["k"]; lb="500 studs" if not Z else "100 studs"
    A(f'<g transform="translate({805-kb:.0f},664)"><path d="M0,0 L{kb:.0f},0" stroke="{BRD}" stroke-width="2.4"/><path d="M0,-5 L0,5 M{kb/2:.0f},-3 L{kb/2:.0f},3 M{kb:.0f},-5 L{kb:.0f},5" stroke="{BRD}" stroke-width="2"/><text x="{kb/2:.0f}" y="-9" text-anchor="middle" {FONT} font-size="12" font-weight="700" fill="{BRD}" stroke="{CREAM}" stroke-width="3" paint-order="stroke">{lb}</text></g>')
    A(var.get('overlay_master','')) if not Z else None
    A('</g>')
    # frame corner studs
    for (x,y) in [(26,56),(874,56),(26,696),(874,696)]:
        A(f'<circle cx="{x}" cy="{y}" r="7" fill="{BRASS}" stroke="{BRD}" stroke-width="1.6"/><circle cx="{x-1.5}" cy="{y-1.5}" r="2" fill="{BRASSL}"/>')
    # legend
    A(f'<rect x="26" y="708" width="848" height="94" rx="6" fill="{PARCH}" stroke="{BRD}" stroke-width="2.4"/>')
    leg=[("port","Porto, vila"),("tent","Acampamento"),("ruin","Ruínas"),("cave","Caverna"),("light","Farol"),("peak","Montanha"),("tree","Floresta"),("reed","Pântano")]
    leg+=var.get("legend_extra",[])
    sp=104 if len(leg)<=8 else 94
    for i,(g,t) in enumerate(leg):
        lx=60+i*sp
        A(f'<use href="#{g}" transform="translate({lx},742)"/>')
        A(f'<text x="{lx}" y="770" text-anchor="middle" {FONT} font-size="11.5" font-weight="700" fill="{BRD}">{t}</text>')
    A(f'<text x="450" y="793" text-anchor="middle" {FONT} font-size="12" font-style="italic" fill="#5b4430">{var["foot"]}</text>')
    A(var.get('legend_svg',''))
    A('</svg>')
    open(fname,'w').write("\n".join(o))
    return warn, (min(x for x,_ in PX),max(x for x,_ in PX),min(y for _,y in PX),max(y for _,y in PX))
