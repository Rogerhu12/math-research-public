"""Directed continuum test for the matrix of the nonconvex cap, before its fixed outward parallel."""
from flint import arb,ctx
from pathlib import Path
import sys,json
ctx.prec=128
cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
def q(n,d=1):return arb(n)/d
def hull(a,b):
    a=a.lower();b=b.upper()
    return arb((a+b)/2,(b-a)/2)
def thick(x,d):return arb(x.mid(),x.rad()+d)
def clip(x,l,h):
    lo=x.lower();hi=x.upper()
    if lo<l:lo=l
    if hi>h:hi=h
    return hull(lo,hi)
def sq(x):
    x=abs(x);a=x.lower();b=x.upper()
    if a<0:a=q(0)
    return hull(a*a,b*b)
def minbound(x,y):
    return hull(x.lower() if x.lower()<y.lower() else y.lower(),x.upper() if x.upper()<y.upper() else y.upper())
pi=arb.pi();R=q(300);l=q(62,10);width=q(12,100);c=pi-l/R-width*(1+1/R);first=c/2
def curvature(i,count):
    if i==0:return q(1)
    if i==count:return 1/R
    z=q(i,count)
    if z<q(1,100):chi=hull(q(0),q(1,10**30))
    elif z>q(99,100):chi=hull(1-q(1,10**30),q(1))
    else:chi=1/(1+(1/z-1/(1-z)).exp())
    return 1-(1-1/R)*chi
cells=16384;cell=width/cells;zero=q(0);one=q(1)
th=first;xx=q(0);zz=q(0);pieces=[];k0=one
for i in range(cells):
    k1=curvature(i+1,cells)
    ki=hull(k1,k0);k0=k1
    nt=th+ki*cell;box=hull(th,nt)
    nx=xx+cell*box.sin();nz=zz+cell*box.cos()
    if i%16==0:ts=th;xs=xx;zs=zz;ks=ki.upper()
    if i%16==15:pieces.append((hull(ts,nt),hull(xs,nx),hull(zs,nz),hull(ki.lower(),ks)))
    xx=nx;zz=nz;th=nt
A=1-first.cos()+xx+R*(l/(2*R)).sin()
b=first.sin()+zz+R*(1-(l/(2*R)).cos())
assert A>q(414939,100000) and A<q(414942,100000)
assert b>q(101675,100000) and b<q(101682,100000)
transition=[]
for t,x,z,k in pieces:
    X=A-(1-first.cos())-x;Z=first.sin()+z
    H=X*t.cos()+Z*t.sin();Ht=-X*t.sin()+Z*t.cos()
    transition.append((H,Ht,1/k))
rad=q(955,1000);rho=q(947,1000);rtest=q(944,1000);rr=rad+rho;rp=rad-rho
ordinary=1/(rho+rtest);before=q(1526,1000);e=q(2,10**6);leg=q(48,100)
ta=hull(q(108495,100000),q(108527,100000))
def make(t):
    D=2*rad*t.sin()+leg*t.cos();v=b+rad-2*rad*t.cos()+leg*t.sin()
    m=(v+rad-A)/D
    return D,v,m
D,v,ms=make(ta);yc=before+D
def gap(t):
    D,v,m=make(t)
    return ((A-rad-v)**2+D**2).sqrt()-2*rad*t-leg
assert gap(q(108495,100000))>q(4,10000) and gap(q(108527,100000))<-q(4,10000)
# The retained meridian difference is below .00012. The two positive convolutions change their
# length difference before the common last arc by less than 2e-5, from epsilon times total variation of slopes.
assert 2*(rad+(v*v+yc*yc).sqrt())<q(942,100)
strongD=2*(rad+((A-rad)**2+before**2).sqrt())
assert strongD<q(9419,1000)
print('directed profile A,b',A,b,'macro clock four',A-(b*b+((c+l+2*width)/2-4)**2).sqrt(),flush=True)
print('two radius envelope',strongD,2*(rad+(v*v+yc*yc).sqrt()),flush=True)
# Up to .060 above the cut the weak second derivative is below the target even before metric shear.
base=q(6,100)
assert 1/rr/(1-((base+e)/rr)**2)**q(3,2)<ordinary
ymax=rr*ta.sin()+3*e
def angular(kind,i,d):
    if kind>=2:return transition[kind-2]
    a=hull(q(i,2**d),q(i+1,2**d))
    if kind==0:
        t=first*a
        return 1+(A-1)*t.cos(),-(A-1)*t.sin(),one
    t=l*a/(2*R)
    return R+(b-R)*t.cos(),(b-R)*t.sin(),R
def axial(i,d):
    yy=base+(ymax-base)*hull(q(i,2**d),q(i+1,2**d))
    ex=thick(yy,e);r0=(rr*rr-sq(ex)).sqrt()
    p=minbound(ex/r0,ta.tan())
    # Beyond the first weak arc a tangent line subtracts at most .5*sup(f'')*(delta x)^2.
    # Here yy never exceeds the smallest allowable tangent point by .00036.
    assert ymax.upper()-rr.lower()*ta.lower().sin()+e<q(4,10000)
    wu=thick(b+rad-r0,q(1,10**6));sw=v+rp*(1+sq(ms)).sqrt()+ms*(yy-D)
    wyy=(1+sq(p))**q(3,2)/rr
    return wu,sw,p,wyy
stats=[0,0,0];worst=None;unresolved=[]
def check(kind,si,sd,yi,yd,level):
    global worst
    if unresolved:return
    H,Ht,rc=angular(kind,si,sd);W,U,p,wyy=axial(yi,yd)
    eta=clip((H-b)/(A-b),zero,one)
    a=1-eta
    hy=a*p+eta*ms;hytheta=(ms-p)*Ht/(A-b)
    Q=(U-W)/(A-b)
    rad_h=W+Q*(rc-b)
    # Partial derivatives are those of the actual horizontal support, not a planar curvature surrogate.
    sg=(1+sq(hy)).sqrt()
    rhs=ordinary*sg**3+ordinary*sg*sq(hytheta)/(1+ordinary*rad_h*sg)
    left=a*wyy
    gap=rhs-left
    if gap>0:
        w=gap.lower()
        if worst is None or w<worst:worst=w
        stats[0]+=1;stats[2]=max(stats[2],level);return
    stats[1]+=1
    if level>=32 or (kind>=2 and yd>=21):
        if len(unresolved)<30:unresolved.append([kind,si,sd,yi,yd,str(gap)])
        return
    if kind>=2 or (yd<=sd+1):
        check(kind,si,sd,yi*2,yd+1,level+1);check(kind,si,sd,yi*2+1,yd+1,level+1)
    else:
        check(kind,si*2,sd+1,yi,yd,level+1);check(kind,si*2+1,sd+1,yi,yd,level+1)
for kind in range(2+len(transition)):
    check(kind,0,0,0,0,0)
    if len(unresolved):break
print('adaptive complete quadratic-form cells',stats,'remaining',unresolved,'positive directed lower',worst,flush=True)
result=dict(A=str(A),b=str(b),theta_range=str(ta),inside_parallel=str(rho),normal_radius=str(rtest),max_diameter=str(2*(rad+(v*v+yc*yc).sqrt())),
            meridian_transition_cells=cells,angular_transition_groups=len(transition),core_determinant_leaves=stats,remaining=unresolved,
            determinant_lower=str(worst))
(out/'continuous-full-nonconvex-carrier-core-focal-and-diameter.json').write_text(json.dumps(result,indent=2))
assert not unresolved
