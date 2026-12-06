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
    return f'<path d="{d}" fill="none" stroke="{G}" stroke-width="{w}" stroke-linecap="round"/>'
g={}
# slide2 photo4, canvas scale .325 -> want ~4px: w=13
A=(1849,2707);B=(2161,2896);C=(1646,3653);D=(1347,3375)
s=''
a,b=off(D,A,22);p,q=ext(a,b,.35,.35);s+=L(p,q,13,'55 36')
a,b=off(C,B,-22);p,q=ext(a,b,.35,.35);s+=L(p,q,13,'55 36')
g['2']=s
# slide3 photo3 scale .3516 -> w=11
A3=[(1272,1712),(1302,1676),(1350,1657),(1386,1666),(1400,1697)]
B3=[(1438,1598),(1464,1558),(1511,1546),(1555,1567),(1567,1600)]
C3=[(1627,1668),(1645,1586),(1672,1570),(1730,1576),(1770,1632),(1767,1690)]
g['3']=path(A3,11)+path(B3,11)+path(C3,11)
# slide4 photo1 scale .826
T1=(776,847);T2=(914,961);LB=(558,1107);RB=(680,1238)
s=''
for a,b in [(LB,T1),(RB,T2)]:
    p,q=ext(a,b,0.15,0.06); s+=L(p,q,5,'22 15')
p,q=ext(T1,T2,0.12,0.2); s+=L(p,q,6)
s+=ra(T1,nv(T1,T2),nv(T1,LB),36,5)+ra(T2,nv(T2,T1),nv(T2,RB),36,5)
s+=f'<text x="{T2[0]+28}" y="{T2[1]+70}" fill="{G}" font-family="Cormorant Garamond" font-weight="700" font-size="70">90°</text>'
g['4']=s
json.dump(g,open('geom.json','w'))
