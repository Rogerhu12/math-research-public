"""Continuous physical-time and complete-angle prices for a fixed R518 trial."""
import argparse,json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,AngleField,ballstack,dot_matrix,root_table,EPS,TINY
from r508_material_field import scalar_fields,radial_fields,centered
from r508_material_taylor import Taylor,poly,addcost
from r518_pointwise_root_body import root_only,trace_coefficients,angular_matrix,eval_jets,projected,directed_hull
from r508_material_inner import J

CWIDTH=8.960e-11
START=.00002
def rm(x):
    return float(np.nextafter(np.max(x.mag()),np.inf))
def ceilval(x):
    return float(np.nextafter(np.max(x.c+x.r),np.inf))
def root_ports(Z,row,side,cs,N,arcs=0.):
    eps=1-2*side;rr=root_only(row,side);root=Ball.endpoints(*rr['root'])
    i,cf=trace_coefficients(Z,root)
    g=np.arange(N);mat=[angular_matrix(v,n,g,cs,N,arcs) for n,v in enumerate(cf)]
    fl=eval_jets(i,Z,mat,J(0.,1.),root,eps,side)
    (v,p,q),(a,pa,qa),(aa,paa,_),(aaa,_,_)=tuple(tuple(s.a[0] for s in r) for r in fl)
    w=Ball.endpoints(*rr['w'][0]);u=Ball.endpoints(*rr['u'][0]);w2=w*w
    kap,kp=(Ball.endpoints(*r) for r in rr['kap'][:2])
    W=2*(v+Ball(0.,CWIDTH))-(p*p+a*a)/w2
    C=(aa+u*p)/w2-1;M=(pa-u*a)/w2;S=(q-u*p)/w2-1
    Ca=(aaa+u*pa)/w2;Ma=(paa-u*aa)/w2;Sa=(qa-u*pa)/w2
    d=S*C-M*M;da=Sa*C+S*Ca-2*M*Ma;Wa=-2*(p*M+a*C)
    U=p*d/(C*W);Ua=(pa*d+p*da)/(C*W)-U*(Ca/C+Wa/W)
    m=eps*(u*S/C+U);ma=eps*(u*(Sa/C-S*Ca/(C*C))+Ua)
    a0=kap.sqrt().recip()/32;f0=-2*a0/3
    d1=a0*(4*eps*(2*U-u)+1.5*kp/kap)
    f1=2*(m*f0-d1);fa=2*(ma*f0-8*a0*eps*Ua)
    return a0,d1,f0,f1,fa,m

def acceleration(AF,i,l,r,regime):
    Z=AF.Z;h=Ball(Z.times[i+1])-Ball(Z.times[i])
    x=centered(l,r,Ball(Z.times[i]))/h
    field=AF.base(i)[0];q=poly([field.at(j+2) for j in range(6)],x)
    if regime=='inside':
        d=centered(l,r,Ball(5.05))/(Ball(6.)-Ball(5.05))
        q=q+poly([0.,0.,0.,1.,-3.,3.,-1.],d)*AF.bubbles[0].at(0)
        q=q+poly([0.,0.,0.,-1.,5.,-9.,7.,-2.],d)*AF.bubbles[0].at(1)
    return q

class Trial:
    def __init__(self,inp,side,cs,N):
        f=np.load(inp/('body-trial-'+str(side)+'.npz'))
        self.y=f['y'];self.B=f['b'];self.By=f['by'];self.M=self.B.shape[1]-1
        self.N=N;self.cs=cs
        ix=np.outer(np.arange(self.M+1),np.arange(N))%N
        self.C=Ball(cs[0].c[ix],cs[0].r[ix])
        self.S=Ball(cs[1].c[ix],cs[1].r[ix])
        self.memory=None
    def project(self,cs):
        keys=np.arange(self.M+1);weight=np.where(keys,2.,1.)
        a=cs[0]*weight;b=cs[1]*weight
        v=dot_matrix(a,self.C)-dot_matrix(b,self.S)
        d=-dot_matrix(a*keys,self.S)-dot_matrix(b*keys,self.C)
        return v,d
    def coeffs(self,i,h):
        if self.memory is not None and self.memory[0]==i:return self.memory[1]
        # Four exact nodal coefficients define the two polynomials. Project
        # their differences before multiplying by the Fourier basis.
        bi=self.B[i];bj=self.B[i+1];vi=self.By[i];vj=self.By[i+1]
        def row(extract):
            a,b,p,q=(Ball(extract(z)) for z in (bi,bj,vi,vj));dy=b-a
            return ballstack([a,p*h,3*dy-h*(2*p+q),-2*dy+h*(p+q)])
        v,d=self.project((row(np.real),row(np.imag)))
        self.memory=(i,(v,d));return v,d

def angular_sup(H,N,tailnorm):
    # If a pointwise strip bound M is available, the omitted two-sided
    # angular Fourier tail is <=2M exp(-.035 (L+1))/(1-exp(-.035)).
    # Decimal .035, π<3.141593 and the listed constant use outward slack.
    L=int(.26*N)
    e=float(np.nextafter(61*tailnorm*np.exp(-.03499*(L+1)),np.inf))
    den=1.-.5*(3.141593*L/N)**2
    return np.nextafter((H+e)/den+e,np.inf)

def upper_complex(AF,i,trial,ds,l,r,root,TD,RM):
    # Direct modal l1 estimates, including the central balancing bubble.
    # All .035-strip hypotheses on denominators are independently paid.
    Z=AF.Z;v,p,h,cf=Z.data(i);n=np.arange(len(v.c))
    a=np.sum(np.array([a.mag() for a in cf]),axis=0)
    b=zbal=Z.ca.mag()+Z.cb.mag()
    vk=v.mag()+h.mag()*p.mag()+h.mag()**2*a+500*b
    pk=p.mag()+h.mag()*a+500*b;qk=a+500*b
    wt=np.exp(.03500001*n)*(1+1e-10)
    sz=lambda x:float(np.sum(x*wt))*(1+1e-10)+1.
    vv=sz(vk);pp=sz(pk);qp=sz(qk);va=8*sz(n*vk)
    vaa=64*sz(n*n*vk)+100*sz(n*vk);pa=8*sz(n*pk)
    w=.994;wmax=1.723;um=1.01;km=9.55;wm=2*vv+(pp**2+va**2)/w**2
    cm=1+(vaa+um*pp)/w**2;mm=(pa+um*va)/w**2;sm=1+(qp+um*pp)/w**2
    fm=sm*cm+mm*mm+km*wm/w**2;gm=um+2*pp*(sm*cm+mm*mm)/(.243*.568)
    ell=2*(pp*mm+va*cm)/.568
    bm=mm/.243+km**.5*wm**.5/(w*.243)
    mass=um*sm/.243+pp*fm/(.243*.568)
    tm,th,kl,kh,kpm=TD
    # The endpoint arrays are scalar analytic functions. Derivatives up
    # to order three are bounded from the true modal l1 quantities at that
    # root; RM is a separately priced common root majorant.
    z=kh**.5;R=.5*th*kpm/(tm*kl)
    D=(R+th*gm)**2/(8*kl**.5)+th*th*wmax*wmax*(2*km*wm/w**2+3*fm)/(2*.243*.568*kl**.5)+th**3*z*ell**2*wm/(8*.243**2*w**2)
    G=2*((D+RM*(1+th))/tm**2+(mass+RM)*RM/tm+bm*RM+mass*RM)
    # Direct sufficient bound for the trial and its first two needed
    # derivatives on complex angle. Time is real in this estimate.
    bf=float(np.max(np.abs(trial.B[ds:ds+2])));vf=float(np.max(np.abs(trial.By[ds:ds+2])))
    yy=max(abs(trial.y[ds+1]-trial.y[ds]),1e-16)
    diag=(1+2*trial.M)*np.exp(.03500001*trial.M)*(1+16*bf+12*vf*yy)
    rad=(1+2*trial.M)*np.exp(.03500001*trial.M)*(1+18*bf/yy+15*vf)
    H=rad+2*th**.5*(bm*8*trial.M*diag+mass*diag)+G
    if not np.isfinite(H):raise ArithmeticError("unresolved complex majorant")
    return (H*(1+1e-7)+1.,2*th**.5*mass*(1+1e-7)+1.)

def price_cell(AF,i,row,lo,hi,root,ep,regime,ports,trial,j,ta,tb,clockroot,RM):
    l=min(lo,hi);r=max(lo,hi);t=centered(l,r,root)*ep;y=t.sqrt()
    tref=centered(l,r,Ball(clockroot))*ep
    ya=((Ball(ta)-Ball(clockroot))*ep).sqrt();yb=((Ball(tb)-Ball(clockroot))*ep).sqrt()
    yl=yb-ya;vp,dp=trial.coeffs(j,yl)
    # Stable mapping through the exact dyadic physical endpoints ta,tb.
    vpos=centered(l,r,Ball(ta))*ep/((tref.sqrt()+ya)*yl)
    by=poly([vp.at(k)*k for k in range(1,4)],vpos)*(y/tref.sqrt())/yl
    bb=poly([vp.at(k) for k in range(4)],vpos)
    ba=poly([dp.at(k) for k in range(4)],vpos)*AF.J
    u,k,kp,w=radial_fields(row,l,r);kap=-k/t
    (v,a,aa),(p,pa,_)=scalar_fields(AF,i,l,r,regime)
    q=acceleration(AF,i,l,r,regime);ww=w*w
    W=(v+Ball(0.,CWIDTH))*2-(p*p+a*a)/ww
    C=(aa+u*p)/ww-1;M=(pa-u*a)/ww;S=(q-u*p)/ww-1
    det=S*C-M*M;F=det-k*W/ww
    m=(u*S/C+p*F/(C*W))*ep;g=2*p*det/(C*W)-u
    ell=-2*(p*M+a*C)/W;zki=kap.sqrt().recip();qi=W.sqrt()/((-C)*w)
    b=(-M/C-(y/zki)*qi)*ep
    # R=(t k_tau/k)/2. D is the unsingularized, normalized root numerator.
    R=t*kp/(2*k)
    P=-ww*(2*k*W/ww+3*F)*zki/(2*C*W)
    L=ell*ell*qi*qi/(8*zki)
    D=(R+t*g)*(R+t*g)*zki/8-t*t*(P+t*L)
    a0,d1,f0,f1,fa,m0=ports
    G=2*((D-a0-t*d1)/(t*t)-(m-m0)*f0/t-b*fa-m*f1)
    resid=by+(b*ba+m*bb)*(2*y)-G
    er=rm(resid.rng());mass=(-2*y*m).rng();mn=ceilval(mass)
    tbox=t.rng();kb=kap.rng();tm,th=directed_hull(tbox);kl,kh=directed_hull(kb)
    if not tm>0 or not kl>0:raise ArithmeticError("unresolved true root separation")
    H,Mc=upper_complex(AF,i,trial,j,l,r,root,(tm,th,kl,kh,rm(kp.rng())),RM)
    dY=(Ball(r)-Ball(l))/( ((Ball(r)-root)*ep).sqrt()+((Ball(l)-root)*ep).sqrt())
    Mnorm=angular_sup(rm(mass),AF.N,Mc)
    L=int(.26*AF.N)
    mTail=61*Mc*np.exp(-.03499*(L+1))
    mplus=mn+.5*(3.141593*L/AF.N)**2*Mnorm+2*mTail
    return angular_sup(er,AF.N,H),max(0.,np.nextafter(mplus,np.inf)),rm(dY)
def root_strip_majorant(Z,root):
    i=int(np.searchsorted(Z.times,root.c))-1
    v,p,h,cf=Z.data(i);n=np.arange(len(v.c));wt=np.exp(.03500001*n)*(1+1e-8)
    q=np.sum(np.array([b.mag() for b in cf]),axis=0)
    extra=500*(Z.ca.mag()+Z.cb.mag());vk=v.mag()+h.mag()*p.mag()+h.mag()**2*q+extra
    pk=p.mag()+h.mag()*q+extra;qk=q+extra
    size=lambda x: float(np.sum(wt*x))*(1+1e-7)+1
    pp=size(pk);pa=8*size(n*pk);paa=64*size(n*n*pk)+100*size(n*pk)
    va=8*size(n*vk);vaa=64*size(n*n*vk)+100*size(n*vk)
    vaaa=512*size(n**3*vk)+2400*size(n*n*vk)+5000*size(n*vk)
    q0=size(qk);qa=8*size(n*qk);iw=1/.994**2
    C=1+iw*(vaa+1.01*pp);S=1+iw*(q0+1.01*pp);M=iw*(pa+1.01*va)
    Ca=iw*(vaaa+1.01*pa);Ma=iw*(paa+1.01*vaa);Sa=iw*(qa+1.01*pa)
    det=S*C+M*M;da=Sa*C+S*Ca+2*M*Ma;Wa=2*(pp*M+va*C)
    U=pp*det/(.243*.568);Ua=(pa*det+pp*da)/(.243*.568)+U*(Ca/.243+Wa/.568)
    m=1.01*S/.243+U;ma=1.01*(Sa/.243+S*Ca/.243**2)+Ua
    # Both root cap values have kappa>2, |kappa_t/kappa|<60.
    d1=.1*(4*(2*U+1.01)+90.)
    return max(1.,d1,m,.2*m+2*d1,.2*ma+1.6*Ua)*(1+1e-8)+1.

def bounded_observe(inp,side,N,index,count,adaptive,limit):
    Z=Scalar(inp/'meta.json',inp/'jets.bin');rq=json.loads((inp/'roots.json').read_text())
    ep=1-2*side;roots=[Ball.endpoints(*z['root']) for z in rq]
    root=roots[side];mid=(roots[0]+roots[1])*.5
    ref=float(np.mean(rq[side]['root']))
    clock=[json.loads(x) for x in (inp/'metric.ndjson').read_text().splitlines()]
    ends=np.array([z['r'] for z in clock])
    cs=root_table(N);AF=AngleField(Z,N);trial=Trial(inp,side,cs,N)
    tnodes=ref+ep*trial.y*trial.y
    # These dyadic physical knots define the trial: interpolation uses
    # the exact square roots of their distances to the fixed dyadic ref.
    # Cover the true initial and final circles, including their uncertainty.
    tnodes[0]=ref+ep*(START-8e-15);tnodes[-1]=mid.c+ep*(mid.r+8e-15)
    if np.min(ep*np.diff(tnodes))<=0:raise ArithmeticError("unseparated trial knots")
    ports=root_ports(Z,rq[side],side,cs,N);RM=root_strip_majorant(Z,root)
    lo=min(tnodes);hi=max(tnodes)
    cuts=np.unique(np.r_[tnodes,Z.times[(Z.times>lo)&(Z.times<hi)],ends[(ends>lo)&(ends<hi)],
                    [v for v in (5.05,6.) if lo<v<hi]])
    if ep==-1:cuts=cuts[::-1]
    # Every chunk is a consecutive physical subinterval. Stitch its two
    # scalar outputs by interval multiplication in increasing y.
    groups=np.array_split(np.arange(len(cuts)-1),count);active=groups[index]
    budget=0.;mass=0.;used=0;largest=[]
    for seq in active:
        a,b=cuts[seq:seq+2];l=min(a,b);r=max(a,b)
        middle=(l+r)*.5
        # Select by the left physical endpoint, including the exact half-open
        # boundary, so that no sub-ulp midpoint rounding can choose the
        # panel on the wrong side.
        idx=np.searchsorted(Z.times,l,side='right')-1
        im=np.searchsorted(ends,l,side='right')
        j=np.searchsorted(ep*tnodes,ep*a,side='right')-1
        if r>Z.times[idx+1] or r>clock[im]['r'] or l<clock[im]['l']:
            raise ValueError("unregistered scalar or metric junction")
        regime='before' if r<=5.05 else ('after' if l>=6. else 'inside')
        def get(x,z,lev):
            nonlocal budget,mass,used
            if x==z:return
            xm=.5*(x+z);scope=(AF,idx,clock[im],x,z,root,ep,regime,ports,trial,j,tnodes[j],tnodes[j+1],ref,RM)
            try: E,M,dy=price_cell(*scope)
            except ArithmeticError:
                if lev>=adaptive or xm==x or xm==z:raise
                get(x,xm,lev+1);get(xm,z,lev+1);return
            if E*dy>limit*max(dy,.0002) and lev<adaptive and xm!=x and xm!=z:
                get(x,xm,lev+1);get(xm,z,lev+1);return
            # exp(x)<=1/(1-x) on x<1. Aggregate a sum of masses as well
            # as the zero-initial-value response, both outwards.
            aM=np.nextafter(M*dy,np.inf)
            if aM>=.5:
                if lev>=adaptive:raise ArithmeticError("large time step")
                get(x,xm,lev+1);get(xm,z,lev+1);return
            budget=np.nextafter((budget+E*dy)*(1+1e-13)/(1-aM),np.inf)
            # -log(1-aM)<=aM/(1-aM); this is the exponent for arbitrary
            # nonzero incoming data on this chunk.
            mass=np.nextafter(mass+aM*(1+1e-13)/(1-aM),np.inf)
            used+=1
            if len(largest)<5 or E*dy>largest[-1][0]:
                largest.append((float(E*dy),int(seq),float(x),float(z),float(E)))
                largest.sort(reverse=True);del largest[5:]
        get(a,b,0)
        if (seq-active[0])%80==0:print(json.dumps(dict(side=side,cell=int(seq),bodyGain=budget,mu=mass,boxes=used)),file=__import__("sys").stderr,flush=True)
    return dict(side=side,index=index,count=count,boxes=used,initialIndex=int(active[0]),
                finalIndex=int(active[-1]),sourceGain=budget,positiveMassExponent=mass,
                rootMajorant=RM,worst=largest)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('input',type=Path);p.add_argument('--side',type=int,required=True)
    p.add_argument('--nodes',type=int,default=8192);p.add_argument('--index',type=int,default=0)
    p.add_argument('--count',type=int,default=1);p.add_argument('--depth',type=int,default=3)
    p.add_argument('--limit',type=float,default=.002)
    a=p.parse_args();print(json.dumps(bounded_observe(a.input,a.side,a.nodes,a.index,a.count,a.depth,a.limit),indent=2))
