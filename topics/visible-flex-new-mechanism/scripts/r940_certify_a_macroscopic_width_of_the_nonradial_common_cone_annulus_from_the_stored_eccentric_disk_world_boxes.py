"""Uniform in phase. Price only the positive-to-flat extension on top of an already certified disk."""
from pathlib import Path
import importlib.util
import math
import json
import sys
import numpy as np
from flint import arb,ctx
from numba import njit
ctx.prec=128
def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+".py"))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj);return obj
k=module("r940_bound_every_large_positive_exit_disk_pair_using_its_actual_tangent_or_boundary_tangent")
side=module("r940_certify_the_eccentric_positive_exit_disk_its_orbit_short_chords_and_both_rolling_balls")
receiver=module("r940_certify_a_wider_exactly_flat_bent_disk_against_the_entire_eccentric_positive_donor")
strata=module("r940_resolve_the_remaining_first_contacts_by_the_actual_normal_strata_of_the_side_disk")
S=1000000
R=374000
W=80000
PI_LO=3141592
PI_HI=3141593
TWOPI=6283185
norm2=k.d2
rootup=k.rootup
def nearest(v):
    b=round(float(v.mid())*S);e=math.ceil(float(abs(v-arb(b)/S).upper())*S)+2
    if not abs(v-arb(b)/S)<arb(e)/S:raise ArithmeticError("scalar outward rounding")
    return b,e
def roof(v):
    z=math.ceil(float(v.upper())*S)+2
    if not v<arb(z)/S:raise ArithmeticError("upper endpoint")
    return z
def interval(a,b):return arb(a).union(arb(b))
def pack(old,nrad,raw,inp):
    dl,du=side.coordinates(old,inp)
    # Each row is X, N, coordinate error, normal error, radial bounds, maximum P,
    # actual canonical angular center/error (microradians), outer-boundary flag.
    angular=((old[:,18]*TWOPI+512)//1024)
    prev=np.column_stack((old[:,:6],old[:,12:14],dl,du,old[:,16]+old[:,17]+2,angular,
                         np.full(len(old),3071),np.zeros(len(old),np.int64))).astype(np.int64)
    sbase=interval("1.3506958339","1.3506968665")
    P0=arb("2.05");p0=interval("2.0011883117","2.0011936576")
    K0=interval(".0706990",".0707054");eps=arb(5)/10**9
    P=P0+p0*eps-K0*P0*eps**2/3;p=p0-K0*P0*eps/2;r0=P/p
    w=1/(1-arb(".17")*P0*P0).sqrt()
    c=(arb(".04")*w**4-K0).sqrt()
    W0=arb(".20")*w
    nr=21;step=W//(nr-1)
    arr=[];peak_speed=0;peak_curve=0
    for i in range(257):
        row=old[i*nrad+nrad-1]
        angle=(arb(i)*2*arb.pi()/1024).union((arb(i)*2+1)*arb.pi()/1024)
        angle=angle.union((arb(i)*2-1)*arb.pi()/1024)
        co=(2*angle).cos();si=(2*angle).sin()
        m=c*si+interval("-.000003",".000003")
        kk=W0+c/w*co+interval("-.000003",".000003")
        mu=2*c*co+interval("-.00028",".00028")
        ku=-2*c/w*si+interval("-.00028",".00028")
        be=m/kk;der=mu/kk-m*ku/(kk*kk);AA=p*(1+(be*be))-der
        # The analytic proof A>0 is independent of this interval division.
        Alo=arb(max(0,float(AA.lower())-1e-8))
        if AA.lower()>0 and not Alo<AA:raise ArithmeticError("unpaid A")
        group=[]
        for j in range(nr):
            lo=max(0,j*step-step//2);hi=min(W,j*step+step//2)
            x=interval(lo,hi)/S
            term=(2*r0+x)*x
            length=term/(r0+(r0*r0+(1+(be*be))*term).sqrt())
            lb=length*be
            off=(lb/(r0+length)).atan()
            theta=angle-off/p
            if not length.is_finite():
                raise ArithmeticError(f"nonfinite i={i} row={j} P={P} p={p} r0={r0} w={w} c={c} angle={angle} k={kk} beta={be} x={x} term={term} radicand={r0*r0+(1+(be*be))*term}")
            lt,el=nearest(length);bt,eb=nearest(lb)
            xi,ei=nearest(theta)
            # Original frame boxes include the entire angular cell. The true
            # transition changes its frame by <=2.526 delta at either phase.
            xx=row[:3]+k.rounded_div(lt*row[6:9]-bt*row[9:12],S)
            ex=int(row[12]+el+eb+(abs(lt)*row[14]+abs(bt)*row[15]+S-1)//S+8)
            en=int(row[13]+3)
            pathlow=math.floor(float(sbase.lower())*S)+lo-2
            pathhi=math.ceil(float(sbase.upper())*S)+hi+3
            maxP=roof(P+p*x)
            group.append(np.r_[xx,row[3:6],ex,en,pathlow,pathhi,maxP,xi,ei,int(j==nr-1)])
            if j==nr-1:
                bfac=abs(off.cos()+be*off.sin())
                ratio=P/(P+length*Alo)
                edge=ratio*kk*(1+(be*be)).sqrt()*bfac
                kedge=ratio*kk*bfac**2
                peak_speed=max(peak_speed,roof(edge));peak_curve=max(peak_curve,roof(((p/(P+p*x))**2+kedge**2).sqrt()))
        arr.append(group)
    a=np.array(arr,dtype=np.int64);v=[]
    for i in range(1024):
        quad=i//256;j=i%256 if quad%2==0 else 256-i%256
        b=a[j].copy();sign=np.array([-1 if quad in (1,2) else 1,-1 if quad>=2 else 1,1],np.int64)
        b[:,:3]*=sign;b[:,3:6]*=sign
        # Quarter reflections apply to the zero-width two-harmonic reference.
        # The full nonradial phase perturbation was already enclosed in m,k and F,N.
        local=a[j,:,11]
        if quad==1:b[:,11]=PI_HI-local
        if quad==2:b[:,11]=PI_HI+local
        if quad==3:b[:,11]=TWOPI-local
        b[:,12]+=2
        v.append(b)
    ex=np.concatenate(v)
    # The first row also covers the tiny transition itself: its direction-free
    # position error is <delta and its normal error <2.526 delta from the old rim.
    return prev,ex,nr,peak_speed,peak_curve

@njit
def length_upper(a,b):
    ang=abs(a[11]-b[11])%TWOPI;ang=min(ang,TWOPI-ang)+a[12]+b[12]+2
    ds=max(a[9]-b[8],b[9]-a[8])
    highest=min(a[10],b[10])
    return min(a[9]+b[9],ds+(highest*ang+S-1)//S+3),ang
@njit
def can_interior(a,b,right):
    v=b if right else a;w=a if right else b
    d=b[:3]-a[:3];n=3*v[3:6]+w[3:6];de=a[6]+b[6];ne=3*v[7]+w[7]
    err=de+(R*ne+S-1)//S
    cutoff=err*rootup(n)
    for j in range(3):
        t=(j+1)%3;l=(j+2)%3
        if abs(d[t]*n[l]-d[l]*n[t])>cutoff:return True
        if d[j]*S>R*max(0,n[j])+err*S or d[j]*S<R*min(0,n[j])-err*S:return True
    return False
@njit
def price(a,b,src,tar,er,et,tr,idx,tag,start,stop,edge_limit):
    c=np.zeros(5,np.int64);bad=np.zeros((48,2),np.int64);nb=0
    for i in range(start,stop):
        st=np.empty(100,np.int64);st[0]=0;sp=1
        rr=er[i]+(2*R if tag!=2 else 0)
        while sp:
            sp-=1;node=tr[st[sp]];dd=0
            for jj in range(3):
                if tag==2:
                    t=max(abs(node[jj]-src[i,jj]),abs(node[jj+3]-src[i,jj]))
                else:t=max(0,node[jj]-src[i,jj],src[i,jj]-node[jj+3])
                dd+=t*t
            if tag==2:
                if dd<(3740000-2*R-er[i])**2:c[1]+=1;continue
            elif dd>rr*rr:c[1]+=1;continue
            if node[6]:
                st[sp]=node[7];st[sp+1]=node[8];sp+=2;continue
            for it in range(node[7],node[8]):
                j=idx[it];v=a[i];w=b[j]
                diff=src[i]-tar[j];d2=norm2(diff)
                if tag==2:
                    if d2<(3740000-2*R-er[i]-et[j])**2:c[1]+=1;continue
                elif d2>(rr+et[j])**2:c[1]+=1;continue
                if tag!=2:
                    le,an=length_upper(v,w)
                    if tag==0 and le<1174950:
                        c[2]+=1;continue
                    if tag==1:
                        ia=le<=615000 or can_interior(v,w,False)
                        ib=le<=615000 or can_interior(v,w,True)
                        A=v[13];B=w[13]
                        if (not A and not B and (ia or ib)) or (not A and ia) or (not B and ib):
                            c[2]+=1;continue
                        if A and B and ia and ib and an<=edge_limit:c[3]+=1;continue
                if nb<48:bad[nb]=np.array([i,j])
                nb+=1;c[0]+=1
    return c,bad[:min(nb,48)]
def targets(arr,sgn):
    return arr[:,:3]+k.rounded_div(sgn*R*arr[:,3:6],S),arr[:,6]+k.ceildiv(abs(sgn)*R*arr[:,7],S)+2
def main(inp,out,job):
    old,nrad,raw=k.recover(inp,32800,25300)
    a,b,n,sp,cc=pack(old,nrad,raw,inp)
    # Each arc <=1.00 has direct signed balls when the coefficient inequality passes.
    limit=0
    for ix in range(1,1501):
        L=arb(ix)/1000
        y=arb(cc)/S*L/2
        if y<1.55 and (y.sin()/y)**2>(arb(R)*sp/S**2)**2+2*arb(R)*sp/S**2:
            limit=ix*1000
    # P at the final true circumference is below 2.212.
    angular_limit=limit*S//2212000
    allarr=np.concatenate([a,b]);job=int(job)
    trgt,src=(allarr,b) if job!=3 else (b,a)
    # tag 0 short chord, tag 1 opposite balls at ordered centers, tag 2 initial D.
    tag=[0,1,2,1][job]
    sg=[0,1,1,1][job];tg=[0,-1,1,-1][job]
    x,er=targets(src,sg);y,et=targets(trgt,tg);tr,ids=k.tree(y,et)
    stop=257*(n if job!=3 else nrad)
    counts,bad=price(src,trgt,x,y,er,et,tr,ids,tag,0,stop,angular_limit)
    d=dict(job=job,r=R/S,width=W/S,edge_normal_speed=sp/S,edge_curvature=cc/S,edge_angular_limit=angular_limit/S,
           counts=counts.tolist(),examples=[(src[i].tolist(),trgt[j].tolist()) for i,j in bad[:4]])
    dest=Path(out);dest.mkdir(exist_ok=True,parents=True)
    if job==2:
        # All phases against the entire previously enclosed bent Euclidean lower cap.
        # The slab formula encloses b's integer world + uncertainty in its native sign.
        oldrec=k.recover
        fake=np.zeros((len(b),19),np.int64);fake[:,:6]=b[:,:6];fake[:,12:14]=b[:,6:8]
        receiver.world.recover=lambda *args:(fake,0,None)
        try:d['lower_component_at_larger_radius']=receiver.certify(inp)
        finally:receiver.world.recover=oldrec
    (dest/"macroscopic-shoulder.json").write_text(json.dumps(d,indent=2)+"\n")
    print("DIRECTED_COMMON_WIDTH",json.dumps(d),flush=True)
if __name__=="__main__":main(*sys.argv[1:])
