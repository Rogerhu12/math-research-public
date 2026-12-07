"""Physical optical potential on the negative band outside two endpoint collars."""
import json,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar
from r508_material_inner import J,pol
from material_positive_poisson import FullAngular,intersect
from nonlinear_optical_root_mass import bp,mag,hi,low,physical_fields

def field_rows(af,i,l,r):
    z=af.Z; t=J(Ball.endpoints(l,r),1.);d=t-z.times[i];h=Ball(z.times[i+1])-Ball(z.times[i])
    x=d/h;le=Ball(6.)-Ball(5.05)
    if l>=6.:
        vvr=[(t-6.)*(le/140)+le*le/280,J(-le*le/2520)]
        ppr=[J(le/140),J(0.)];qqr=[J(0.),J(0.)]
    elif r<=5.05:
        vvr=ppr=qqr=[J(0.),J(0.)]
    else:
        if l<5.05 or r>6.:raise ValueError('bubble edge')
        y=(t-5.05)/le
        vvr=[];ppr=[];qqr=[]
        for bc in [[0,0,0,1,-3,3,-1],[0,0,0,-1,5,-9,7,-2]]:
            qqr.append(pol([Ball(z) for z in bc],y))
            ppr.append(pol([Ball(0.)]+[Ball(z)/(k+1) for k,z in enumerate(bc)],y)*le)
            vvr.append(pol([Ball(0.),Ball(0.)]+[Ball(z)/((k+1)*(k+2)) for k,z in enumerate(bc)],y)*le*le)
    vs=[]
    for n,z in enumerate(af.base(i)):
        co=[z.at(j+2) for j in range(6)]
        v=(pol([c/((j+1)*(j+2)) for j,c in enumerate(co)],x)*d+z.at(1))*d+z.at(0)
        p=pol([c/(j+1) for j,c in enumerate(co)],x)*d+z.at(1)
        q=pol(co,x)
        for j in range(2):
            a=af.bubbles[n].at(j);v=v+vvr[j]*a;p=p+ppr[j]*a;q=q+qqr[j]*a
        vs.append((v,p,q))
    return vs

def run_row(V,w,u,k,qp,ex):
    _,_,_,_,H,g,Ha,ga,L,wv,speed,_=physical_fields(V,w,u,k,ex,True)
    dg=g.a[1]+speed.a[0]*ga.a[0]
    qt=-k.a[0]
    coeff=-H.a[0]*qp/(4*qt)-dg/2-g.a[0]*g.a[0]/4-H.a[0]*g.a[0]/2+qt*L.a[0]+wv.a[0]
    return mag(H.a[0]),mag(coeff)

def run(folder,metric,side,N,end=None):
    frames=json.loads(Path(metric).read_text())[side];z=Scalar(folder/'meta.json',folder/'jets.bin')
    for i in np.flatnonzero((z.times[1:]>4.66)&(z.times[:-1]<6.24)):
        v,p,h,powers=z.data(i)
        if low(h)<=.00000104 or max(mag(c) for c in [v,p,*powers,z.ca,z.cb])>=3.254:
            raise ValueError('scalar coefficient outside analytic continuation bound')
    if max(max(abs(v) for v in r['qp']) for r in frames)>=22:
        raise ValueError('exterior physical curvature slope')
    af=FullAngular(z,N)
    rootS=4.671418214845624;rootN=6.230920331077978
    ex={};raw=Ball(0.);geom=Ball(0.);reg=Ball(0.);Hcum=Ball(.0008*(.009282,.024094)[side],1e-13)
    # A lower/upper enclosure at the inward starting time, all actual roots.
    mulo,muhi=((20.35,20.54),(2.1964,2.27355))[side]
    t=Ball.endpoints(.0008-1.1e-9,.0008+1.1e-9)
    A=(2/3)*t*t.sqrt()*Ball.endpoints(mulo,muhi).sqrt()
    m,M,B,C,meanlo,meanhi=((.6395,1.262,13.665,5535,1.0069,1.0071),(.8583,1.134,9.635,3906,.9194,.9196))[side]
    ks=[.002,.016,.02093,.025,.030,.04,.05,.3,2.]
    rinv=[0.]*9
    for j,r in enumerate(frames if end is None else frames[:end]):
        l,rr=r['a'],r['b'];dt=Ball(rr)-Ball(l);i=r['i']
        if l<z.times[i] or rr>z.times[i+1]:raise ValueError('scalar time grid mismatch')
        q=bp(r['q']);qp=bp(r['qp']);w0=bp(r['w']);u0=bp(r['u'])
        hx,cf=run_row(field_rows(af,i,l,rr),J(w0,w0*u0),J(u0,q),J(-q,-qp),qp,ex)
        Hcum=Hcum+dt*hx
        # R561 provides the directed integral on every physical leg.
        # Middle partial flow has log range [-.256965,.006055].
        from r508_material_taylor import Taylor
        def expB(v):return Taylor.const(v).exp().rng()
        cap=(.256966,.256966)[side]
        L=min(hi(Hcum),cap)+1e-13
        em=expB(Ball(L));den=min(1.89,hi(em*meanhi/m))+1e-12
        zq=q.sqrt();Afull=Ball.endpoints(low(A),hi(A+dt*zq))
        rrho=min(1/.59,hi(em*M/meanlo))+1e-12
        sp=hi(Afull*em/meanlo)
        ratio=min((M/m)**2-1,(4*M*9*C/3+(3*B)**2)*sp*sp/m**2,4*M*3*B*sp/m**2)
        reach=expB(Ball(4*L));fee=reach*(ratio*(1+1e-11)+1e-13)+(reach-1)
        raw=raw+dt*den*cf/zq
        geom=geom+dt*den*(5/36)*zq*fee/(Afull*Afull)
        # If the opposite optical endpoint is at least .098 away, and
        # s_e<=S/2, use the regular sin-pole difference; otherwise the
        # positive cosecant itself is at most (pi/(2*dother))^2.
        dother=(.098,.23)[side];sl=low(Afull)/1.89;su=hi(Afull)/.59
        rad=4.59**2 if su<.342 else (3.142/(2*dother))**2
        reg=reg+dt*rrho*zq*(5/36)*rad
        loT,hiT=r['t'];A=A+dt*zq
        for n,lim in enumerate(ks):
            if hiT>=(0 if n==0 else ks[n-1])-1e-9 and loT<=lim+1e-9:rinv[n]=max(rinv[n],den)
    return dict(side=side,count=len(frames) if end is None else end,cell=ex,field=hi(raw),geometry=hi(geom),regular=hi(reg),mass=hi(Hcum),action=[low(A),hi(A)],factor=rinv)
if __name__=='__main__':
    p=Path(sys.argv[1]);print(json.dumps(run(p,sys.argv[2],int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]) if len(sys.argv)>5 else None)),flush=True)
