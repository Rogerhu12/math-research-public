"""Evaluate the actual analytic torsion-root Frenet mouth with all labelled intervals shared."""
from pathlib import Path
import hashlib,json,sys
import numpy as np
from flint import arb,acb,ctx
from r940_enclose_a_single_periodic_five_jet_rim_and_the_entire_binormal_caustic_of_its_rolling_centers import (
    ex,hu,hull,norm,mag,mul,root,add,sub,summul,unit,der,cross,quotient,angle)
from r940_certify_every_local_and_separated_rolling_contact_of_the_periodic_single_seat_rim import bounds,certify
ctx.prec=170
def comp(z):return acb(ex(z.real),ex(z.imag))
def lin(a,b):return [x*b for x in a]
def plusone(x):return [1+x[0]]+x[1:]
def fields(X,kg,r,full):
    D=[der(x) for x in X];D2=[der(x) for x in D];sp=root(summul(D,D));T=unit(D)
    C=cross(D,D2);Bf=unit(C);U=cross(Bf,T);kap=quotient(root(summul(C,C)),mul(sp,mul(sp,sp)))
    b=quotient([kg]+[arb(0)]*(len(kap)-1),kap)
    a=root(plusone(lin(mul(b,b),-1)))
    NN=[sub(mul(b,y),mul(a,x)) for x,y in zip(U,Bf)];Y=[sub(x,lin(n,r)) for x,n in zip(X,NN)]
    base=[bounds([s[j] for s in ss]) for ss,j in ((Y,0),(NN,0))]
    if not full:return base
    base+= [bounds([s[1] for s in ss]) for ss in (Y,NN)]
    Nt=[der(x) for x in NN];V=cross(NN,T);k=mul(kap,a);m=quotient(summul(Nt,V),sp)
    nx,ny,nz=NN;dx,dy,dz=Nt
    ph=quotient(sub(mul(nx,dy),mul(ny,dx)),add(mul(nx,nx),mul(ny,ny)))
    if not ph[0]>0:raise ArithmeticError("nonpositive longitude derivative")
    clat=root(plusone(lin(mul(nz,nz),-1)))
    B=[nz[0].asin()]+[v/(j+1) for j,v in enumerate(quotient(dz,clat))]
    bp=quotient(der(B),ph);bpp=quotient(der(bp),ph)
    L=[arb.pi()/2-B[0]]+lin(B[1:],-1);eta=quotient(bp,clat);F=quotient(L,root(plusone(mul(eta,eta))))
    Q=quotient(m,k);E=plusone(mul(Q,Q));c=mul(mul(root(k),root(mul(E,root(E)))),mul(F,root(F)))
    c=lin(c,2*arb(2).sqrt()/(3*kp_sqrt));cp=quotient(der(c),ph);cpp=quotient(der(cp),ph)
    y0=[v[0] for v in Y];n0=[v[0] for v in NN]
    donor_gap=sum(v*n for v,n in zip(y0,n0))-donor[0]*n0[2]-norm([b*x for b,x in zip(donor[1:],n0)])
    return base,[kap[0],ph[0],B[0],bp[0],bpp[0],c[0],cp[0],cpp[0],norm([2*v[2] for v in Y]),norm(y0),
        norm(y0[:2]+[y0[2]+shift]),donor_gap]
def main():
    global kp_sqrt,donor,shift
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    f=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(f.read_bytes()).hexdigest()==cfg['sha']
    q=np.load(f);r=ex(cfg['radius']);kg=ex(q['geodesic_curvature']);donor=list(map(ex,cfg['donor']));shift=ex(cfg['shift'])
    kp_sqrt=(2*ex(cfg['negative_strength'])**2*131072).sqrt()
    lam=hu(arb('-1.6e-13'),arb('-1.4e-13'));N=cfg['nodes'];m=len(q['base'])-1;h=arb.pi()/N
    c=[[comp(x)+comp(y)*lam for x,y in zip(u,v)] for u,v in zip(q['base'],q['control'])]
    cs=[];L=[]
    for order in range(9):
        cc=[];rr=[]
        for axis in range(3):
            vals=[acb(0)]*N; val=arb(0)
            if order==0:vals[0]=c[0][axis];val=abs(c[0][axis])
            for j in range(1,m+1):
                w=c[j][axis]*acb(0,j)**order*acb(0,j*h).exp();vals[j]=w;vals[-j]=w.conjugate()
                val+=2*abs(c[j][axis])*j**order
            rr.append(val.upper());cc.append([z.real*N for z in acb.dft(vals,inverse=True)])
        cs.append(cc);L.append(rr)
    v=hu(-h,h);v2=hu(arb(0),h*h/2);worstlo=[arb(1e10)]*12;worsthi=[arb(-1e10)]*12;boxes=[];mid=[];angles=[]
    from math import factorial
    for i in range(N):
        X=[];M=[]
        for axis in range(3):
            a=[cs[j][axis][i] for j in range(9)]
            X.append([(a[j]+v*a[j+1]+v2*a[j+2]+arb(0,h**3*L[j+3][axis]/6))/factorial(j) for j in range(6)])
            M.append([a[j]/factorial(j) for j in range(3)])
        bf,zz=fields(X,kg,r,True);bb=fields(M,kg,r,False);boxes.append(bf);mid.append(bb)
        for it,z in enumerate(zz):worstlo[it]=min(worstlo[it],z.lower());worsthi[it]=max(worsthi[it],z.upper())
        a,b=bf[1][:2];ang=angle(hu(ex(a[0]),ex(a[1])),hu(ex(b[0]),ex(b[1])));assert ang is not None
        angles.append(float(ang.mid()))
    cap=lambda k:max(mag(worstlo[k]),mag(worsthi[k]))
    Bmin,Bmax=worstlo[2],worsthi[2];cb=hu(Bmin,(33*Bmax+67*arb.pi()/2)/100).cos().lower();J=(arb.pi()/2-Bmax).lower()
    wx=cap(3)/J;wb=1/J;wxx=cap(4)/J+2*wx**2;wxb=cap(3)/J**2
    c,cp,cpp=[cap(j) for j in [5,6,7]];d=ex(cfg['cusp']);ug=arb(67)/100
    v0=arb(3)/2*d.sqrt()*ug;v1=arb(3)/2*d.sqrt();s1=arb(2772)/1024*100/52;s2=arb(13860)/256*(arb(100)/52)**2
    vp=v1+v0*s1;vpp=2*s1*v1+s2*v0;hh=c*v0;hp=cp*v0+c*vp*wx;hb=c*vp*wb
    aa=(cpp*v0+2*cp*vp*wx+c*vp*wxx+c*vpp*wx**2)/cb**2+hb/cb+hh
    ab=(cp*vp*wb+c*vpp*wx*wb+c*vp*wxb+hp/cb)/cb;cc=c*vpp*wb**2+hh;loss=max((aa+ab).upper(),(cc+ab).upper())
    orb=hh+hp/cb+hb;rad=r+min(arb(0),shift*ex(cfg['q']))-loss
    ent=max(arb(0),(ex(cfg['tau'])*arb(1025).log()+shift*ex(cfg['q'])).upper())
    dmax=2*(r+max(worsthi[9],worsthi[10],donor[0]+shift+max(donor[1:]))+ent+ex(cfg['delta'])/2+orb)
    cut=(worsthi[8]*(2*arb.pi()/1024)**2/8+ex(cfg['delta']))/shift-ex(cfg['q'])
    margin=-shift*(Bmax.sin()+ex(cfg['q']))-ex(cfg['tau'])*arb(1025).log()+min(arb(0),worstlo[11])-ex(cfg['delta'])
    un=np.unwrap(np.r_[angles,angles[0]])
    Jout=dict(whole_curvature_lower=str(worstlo[0]),positive_normal_longitude_derivative=str(worstlo[1]),winding=float((un[-1]-un[0])/(2*np.pi)),
        max_consecutive_longitude_midpoints=float(abs(np.diff(un)).max()),cusp_positive=str(worstlo[5]),cusp_position=str(orb),
        signed_radius_lower=str(rad),reflected_diameter_upper=str(dmax),donor_margin=str(worstlo[11]),hard_rim_margin=str(margin),
        hard_nz_upper=str(cut),source_sha=cfg['sha'])
    (out/'true-uniform-analytic-rim-support-parameters.json').write_text(json.dumps(Jout));print(json.dumps(Jout),flush=True)
    certify(boxes,mid,2*np.pi,cfg,out)
if __name__=='__main__':main()
