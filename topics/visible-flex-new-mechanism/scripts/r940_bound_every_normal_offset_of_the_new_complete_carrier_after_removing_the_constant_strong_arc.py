"""Directed world, normal curvature, diameter, and planar support on the changed strong arc."""
from pathlib import Path
import json
import sys
from flint import arb, ctx

cfg=json.loads(Path(sys.argv[1]).read_text())
out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
common=Path(cfg['certificate_source']).read_text()
initial=common[common.index('def q('):common.index('th=first')]
ctx.prec=128
exec(compile(initial,cfg['certificate_source'],'exec'))
amp=q(-8,100)
count=32768
step=first/count
xx=zero;zz=zero;pieces=[]
for j in range(count):
    u=hull(q(j,count),q(j+1,count))
    mid=q(2*j+1,2*count)
    theta=first*mid*(1+amp*(1-mid*mid)**6)
    # The second derivatives of sin(theta) and cos(theta) have magnitude below 12 on the entire arc.
    xn=xx+step*thick(theta.sin(),step*step/2)
    zn=zz+step*thick(theta.cos(),step*step/2)
    if j%16==0:
        left=q(j,count);startx=xx;startz=zz
    if j%16==15:
        u=hull(left,q(j+1,count));scale=1-sq(u)
        ang=first*u*(1+amp*scale**6)
        curv=one+amp*scale**5*(1-13*sq(u))
        pieces.append((ang,hull(startx,xn),hull(startz,zn),curv))
    xx,zz=xn,zn
th=first;k0=one
for i in range(cells):
    k1=curvature(i+1,cells);ki=hull(k1,k0);k0=k1
    nt=th+ki*cell;box=hull(th,nt)
    nx=xx+cell*box.sin();nz=zz+cell*box.cos()
    if i%16==0:ts=th;xs=xx;zs=zz;ks=ki.upper()
    if i%16==15:pieces.append((hull(ts,nt),hull(xs,nx),hull(zs,nz),hull(ki.lower(),ks)))
    xx=nx;zz=nz;th=nt
A=xx+R*(l/(2*R)).sin()
b=zz+R*(1-(l/(2*R)).cos())
assert A>q(41382,10000) and A<q(41383,10000)
assert b>q(10224,10000) and b<q(10225,10000)
transition=[]
support_min=arb(100)
for t,x,z,k in pieces:
    X=A-x;Z=z
    H=X*t.cos()+Z*t.sin();Ht=-X*t.sin()+Z*t.cos()
    transition.append((H,Ht,1/k))
    support=H-2*abs(t.cos())-q(25,1000)*abs(t.sin())
    support_min=minbound(support_min,support)
assert support_min>q(944,1000)
# The final weak arc is centered on the z-axis. Its support relative to the moving origin remains large.
assert b-2*(l/(2*R)).sin()-q(25,1000)>q(944,1000)
print('new exact quarter',A,b,'strong and transition supports',support_min,flush=True)
tail=common[common.index('rad=q(955'):common.index('for kind in range(2+len(transition)):')]
tail=tail.replace('108495','108102').replace('108527','108132')
exec(compile(tail,cfg['certificate_source'],'exec'))
# The changed entire initial arc is covered by the stored directed groups, rather than the old radius-one formula.
for kind in range(1,2+len(transition)):
    check(kind,0,0,0,0,0)
    if unresolved:break
print('changed arc continuous Schur',stats,'remaining',unresolved,'margin',worst,flush=True)
result=dict(A=str(A),b=str(b),theta=str(ta),outside_diameter_bound=str(2*(rad+(v*v+yc*yc).sqrt())),
            bare_radius=str(rtest),decorated_radius='.943',curvature_radius_change_amplitude=str(amp),
            old_hard_seat_origin_support=str(support_min),curvature_leaves=stats,remaining=unresolved,
            coordinate_support_groups=len(transition),min_final_schur=str(worst))
(out/'changed-strong-arc-directed-geometry.json').write_text(json.dumps(result,indent=2))
assert not unresolved
