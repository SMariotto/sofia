import math, random
exec(open('/home/claude/tmp/gen.py').read().split("out={")[0])
S=0.56
ROT=0.4
CX,CY=450,350
def local_poly(n=220):
    pts=[]
    for i in range(n):
        t=2*math.pi*i/n
        r=D(t)*S
        pts.append((r*math.cos(t), r*math.sin(t)))
    return pts
def T(u,v):
    c,s=math.cos(ROT),math.sin(ROT)
    return (CX+u*c-v*s, CY+u*s+v*c)
def inside(poly,x,y):
    ins=False; n=len(poly)
    j=n-1
    for i in range(n):
        xi,yi=poly[i]; xj,yj=poly[j]
        if ((yi>y)!=(yj>y)) and (x<(xj-xi)*(y-yi)/(yj-yi+1e-9)+xi): ins=not ins
        j=i
    return ins
def dist_edge(poly,x,y):
    best=1e9; n=len(poly)
    for i in range(n):
        x1,y1=poly[i]; x2,y2=poly[(i+1)%n]
        dx,dy=x2-x1,y2-y1
        t=max(0,min(1,((x-x1)*dx+(y-y1)*dy)/(dx*dx+dy*dy+1e-9)))
        d=math.hypot(x-(x1+t*dx), y-(y1+t*dy)); best=min(best,d)
    return best
if __name__=="__main__":
    P=local_poly()
    xs=[p[0] for p in P]; ys=[p[1] for p in P]
    print("u",min(xs),max(xs),"v",min(ys),max(ys))
    td=-0.9
    print("dent local", D(td)*S*math.cos(td), D(td)*S*math.sin(td), "r", D(td)*S)
    # grid map
    for v in range(-280,300,20):
        row=""
        for u in range(-400,420,10):
            row+= "#" if inside(P,u,v) and dist_edge(P,u,v)>28 else ("." if inside(P,u,v) else " ")
        print(f"{v:5d} {row}")
