import json,math
G='#e9c98a'
def L(a,b,w,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="{G}" stroke-width="{w}" stroke-linecap="round"{d}/>'
def ext(a,b,k1,k2):
    dx,dy=b[0]-a[0],b[1]-a[1];return (a[0]-dx*k1,a[1]-dy*k1),(b[0]+dx*k2,b[1]+dy*k2)
def off(a,b,o):
    dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);nx,ny=dy/l,-dx/l
    return (a[0]+nx*o,a[1]+ny*o),(b[0]+nx*o,b[1]+ny*o)
def nv(a,b):
    dx,dy=b[0]-a[0],b[1]-a[1];l=math.hypot(dx,dy);return (dx/l,dy/l)
def ra(P,u,v,sz,w):
    a=(P[0]+u[0]*sz,P[1]+u[1]*sz);c=(P[0]+v[0]*sz,P[1]+v[1]*sz);m=(P[0]+(u[0]+v[0])*sz,P[1]+(u[1]+v[1])*sz)
    return f'<polyline points="{a[0]:.0f},{a[1]:.0f} {m[0]:.0f},{m[1]:.0f} {c[0]:.0f},{c[1]:.0f}" fill="none" stroke="{G}" stroke-width="{w}"/>'
def path(pts,w):
    d=f'M{pts[0][0]},{pts[0][1]}'
    for i in range(len(pts)-1):
        p0=pts[max(i-1,0)];p1=pts[i];p2=pts[i+1];p3=pts[min(i+2,len(pts)-1)]
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6);c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        d+=f' C{c1[0]:.0f},{c1[1]:.0f} {c2[0]:.0f},{c2[1]:.0f} {p2[0]},{p2[1]}'
    return f'<path d="{d}" fill="none" stroke="{G}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>'
g={}
# slide2 parallels: m4
A=(807,782);B=(912,856);C=(737,1100);D=(634,1016)
s=''
a,b=off(D,A,7);p,q=ext(a,b,.4,.45);s+=L(p,q,6,'24 16')
a,b=off(C,B,-7);p,q=ext(a,b,.4,.45);s+=L(p,q,6,'24 16')
g['2']=s
# slide3 ribs: m1 tips
tips=[[(853,579),(879,568),(901,571),(919,589),(927,620),(921,651),(910,671)],
[(817,682),(839,674),(861,678),(877,696),(883,731),(879,767),(872,791)],
[(783,867),(808,856),(832,859),(848,878),(857,913),(853,944),(846,967)],
[(906,1144),(928,1138),(946,1142),(959,1162),(963,1193),(952,1218),(938,1230)]]
g['3']=''.join(path(t,6) for t in tips)
# slide4 90: m3
T1=(759,442);T2=(897,560);LB=(547,716);RB=(683,828)
s=''
for a,b in [(LB,T1),(RB,T2)]:
    p,q=ext(a,b,0.15,0.08); s+=L(p,q,5,'20 13')
p,q=ext(T1,T2,0.15,0.22); s+=L(p,q,6)
s+=ra(T1,nv(T1,T2),nv(T1,LB),30,4)+ra(T2,nv(T2,T1),nv(T2,RB),30,4)
s+=f'<text x="{T2[0]+30}" y="{T2[1]+55}" fill="{G}" font-family="Cormorant Garamond" font-weight="700" font-size="62">90°</text>'
g['4']=s
json.dump(g,open('geom.json','w'))
