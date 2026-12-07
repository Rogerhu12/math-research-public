"""Whole-angle, time-integrated Hamiltonian coefficient changes at the R556 P3 lock."""
import argparse
import json
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar
from r508_material_field import radial_fields,scalar_fields
from material_positive_poisson import FullAngular,hi,lo,intersect
from two_sided_critical_momentum import q_at,row
from whole_material_wronskian import germ_values

def absup(v):
    return Ball(v.mag())

def enlarge(v,amount):
    return v+Ball(0.,amount.mag())

def limit(v,lb,ub):
    return intersect(v,lb,ub)

def local(AF,i,metric,interval,pulse):
    l,r=interval
    reg='before' if r<=5.05 else 'after' if l>=6. else 'inside'
    (v,ax,axx,axxx),(p,px,pxx,_)=scalar_fields(AF,i,l,r,reg)
    q=q_at(AF,i,l,r,reg)[0].rng()
    v,ax,axx,axxx,p,px,pxx=[z.rng() for z in [v,ax,axx,axxx,p,px,pxx]]
    u,k,w=[c.rng() for c in (metric[0],metric[1],metric[3])]
    J=w*w
    # Every addition q_3+Gamma*A+z has physical degree 9. Include the old
    # admissible material constant, the two metric amplitudes and field z.
    G=Ball(3.2500001e-6) if pulse else Ball(0.)
    gd=G*(7./2048)**2
    gd1=G*(7./2048)
    dvmax=Ball(2e-8)
    dpmax=Ball(6.7e-7)
    damax=Ball(6e-8)
    U=enlarge(u,gd1+1.89e-9)
    K=enlarge(k,G+3.34e-7)
    JJ=J*(1+Ball(0.,4.41e-10))
    P=enlarge(p,dpmax);a=enlarge(ax,damax)
    aa=enlarge(axx,9*damax);pa=enlarge(px,9*dpmax)
    paa=enlarge(pxx,81*dpmax);aaa=enlarge(axxx,81*damax)
    C=limit((aa+U*P)/JJ-1,-7.62,-.385)
    M=limit((pa-U*a)/JJ,-1.145,1.145)
    W=limit(2*enlarge(v,dvmax)-(P*P+a*a)/JJ,.629,4.427)
    Ca=(aaa+U*pa)/JJ;Ma=(paa-U*aa)/JJ
    Wa=2*a-2*(P*pa+a*aa)/JJ
    realpos=lambda x:Ball(np.nextafter(x.hull()[1],np.inf))
    b=absup(C);bi=realpos((-C).recip());wi=realpos(W.recip())
    ji=realpos(JJ.recip());jm=realpos(JJ)
    psi=realpos(W.sqrt());iri=realpos(W.sqrt().recip())
    i15=wi*iri;i25=wi*i15;i35=wi*i25
    A=realpos(W*W.sqrt()/(-C));D=realpos((JJ*(-C)*W.sqrt()).recip())
    Y=absup(M);c=absup(M/C);U0=absup(U);K0=absup(K);Pabs=absup(P);aabs=absup(a)
    bt=absup(Ca);mt=absup(Ma);wt=absup(Wa)
    ca=absup((Ma*C-M*Ca)/(C*C))
    at=A*(1.5*wt*wi+bt*bi)
    D0=absup((U*P+JJ)*C+JJ*M*M)
    xiCa=absup(aaa/JJ)
    xiWa=absup(2*a-2*a*aa/JJ)
    xiCt=absup((paa-K*P)/JJ-2*U*(C+1))
    xiWt=absup(2*P-2*a*pa/JJ+2*U*(a*a+P*P)/JJ)
    # All integrations with variable xi lie between p_base and p_actual.
    g=3*b*i25
    gXi=3*i25*U0*ji+15*b*Pabs*ji*i35
    gT=3*i25*xiCt+7.5*b*i35*xiWt
    gTheta=3*i25*xiCa+7.5*b*i35*xiWa
    costs=[]
    for energy in [False,True]:
        if energy:
            vv,pp,ac,cc,pc,ccc,pcc=map(Ball,[2.646,2.646,2.450,15.875,15.875,126.,126.])
            du,dk,dj=Ball(0.),Ball(0.),Ball(0.)
        else:
            vv=Ball(9.26e-11)+gd*2.32
            pp=Ball(3.54e-11)+gd1*2.32
            ac=Ball(4.21e-12)+gd*.789
            cc=9*Ball(4.21e-12)+gd*3.132
            pc=9*Ball(3.54e-11)+gd1*.789
            ccc=9*cc;pcc=9*pc
            du=gd1+1.89e-9;dk=G+3.34e-7;dj=2*(gd+1.67e-10)
        dc0=ji*(cc+U0*pp+du*Pabs)+dj*absup(C+1)
        dm0=ji*(pc+U0*ac+du*aabs)+dj*Y
        dc0a=ji*(ccc+U0*pc+du*absup(pa))+dj*bt
        dm0a=ji*(pcc+U0*cc+du*absup(aa))+dj*mt
        w0=2*vv+ji*(2*(Pabs*pp+aabs*ac)+dj*(Pabs*Pabs+aabs*aabs))
        w0a=2*(pp*Y+Pabs*dm0+ac*b+aabs*dc0)
        dA=A*(dc0*bi+1.5*w0*wi)
        dD=D*(dj+dc0*bi+.5*w0*wi)
        dcc=bi*(dm0+c*dc0)
        bl=bi*(dc0a+bt*bi*dc0)
        wl=wi*(w0a+wt*wi*w0)
        dAa=dA*(bt*bi+1.5*wt*wi)+A*(bl+1.5*wl)
        dDa=dD*(bt*bi+.5*wt*wi)+D*(bl+.5*wl)
        dca=bi*(dm0a+mt*bi*dc0)+(dcc*bt+c*dc0a)*bi+c*bt*bi*bi*dc0
        dd0=dk*D+K0*dD
        dd0a=dk*D*(bt*bi+.5*wt*wi)+K0*dDa
        # g_{p0} retains the fixed acceleration q; xi=p0 is held fixed.
        dg=3*i25*(ji*(cc+du*Pabs)+dj*absup(C+1))
        dg+=7.5*b*i35*(2*vv+ji*(2*aabs*ac+dj*(Pabs*Pabs+aabs*aabs)))
        d0=(du*Pabs+U0*pp+jm*dj)*b+absup(U*P+JJ)*dc0
        d0+=jm*(2*Y*dm0+dj*Y*Y)
        dV=dk*i15+1.5*K0*i25*w0+3*i25*d0+7.5*i35*D0*w0+absup(q)*dg+gT*pp
        beta=g*pp
        betaTheta=g*pc+(gTheta+gXi*absup(pa))*pp
        # These are full material coefficient changes, already containing the
        # upper bounds for the beta^2 and beta*h first-order terms.
        maxbeta=Ball(.000050)
        weakV=dV+A*maxbeta*beta
        strongV=weakV+ca*beta+c*betaTheta
        mass=A*beta
        massa=at*beta+A*betaTheta
        fields=[dA,dAa,dcc,dca,dd0,dd0a,weakV,strongV,beta,betaTheta,mass,massa,c*beta]
        costs.append([hi(t) for t in fields])
    return costs

def run(data,side,N):
    Z=Scalar(data/'meta.json',data/'jets.bin')
    AF=FullAngular(Z,N)
    records=[json.loads(t) for t in (data/'metric.ndjson').read_text().splitlines()]
    roots=json.loads((data/'roots.json').read_text());root0=row(roots[side]['root'])
    root=enlarge(root0,Ball([2.5e-11,4.5e-10][side]))
    sign=1-2*side
    left=np.array([a['l'] for a in records]);right=np.array([a['r'] for a in records])
    if np.any(left[1:]!=right[:-1]):raise ValueError('metric seam')
    middle=5.45176731631273
    start=lo(root) if not side else hi(root)
    end=middle
    L,R=sorted([start,end]);tstar=Ball(1e-6);cut=.00014
    special=[L,R,5.05,6.,left[0],right[-1],6.23092033107797-.0183,6.23092033107799-.00097]
    for b in [root0+sign*cut,root0+sign*.0001400005]:special.extend((lo(b),hi(b)))
    for t in [tstar,cut,.000019]:
        b=root+sign*t;special.extend((lo(b),hi(b)))
    xs=np.unique(np.r_[special,Z.times,left])
    xs=xs[(xs>=L)&(xs<=R)]
    packets=[[Ball(np.zeros(13)) for _ in range(3)] for _ in range(3)]
    for l,r in zip(xs[:-1],xs[1:]):
        ix=Z.times.searchsorted(l,'right')-1
        if ix<0 or r>Z.times[ix+1]:raise ValueError('scalar seam')
        oldt=(Ball.endpoints(l,r)-root0)*sign
        t=(Ball.endpoints(l,r)-root)*sign
        if hi(oldt)<.0000195:
            m=germ_values(roots[side],side,l,r)
        else:
            j=left.searchsorted(l,'right')-1
            if j<0 or r>right[j]:raise ValueError('uncovered metric')
            m=radial_fields(records[j],l,r)
        pulse=l<6.23092033107799-.00097 and r>6.23092033107797-.0183
        center,slope=local(AF,ix,m,(l,r),pulse)
        zero=Ball(np.asarray(center));linear=Ball(np.asarray(slope))
        dt=Ball(r)-Ball(l);constmu=Ball([20.5006,2.2586][side])
        if lo(oldt)<cut:
            if hi(t)>.000140001:raise ValueError('aligned curvature radius')
            mu=constmu
            # R556 aligned tables give curvature at most .004 on the full end.
            sk=Ball(.064)
            if lo(t)<=1e-6: integrated=2*(dt/mu).sqrt();point=None
            else: point=(Ball(lo(t))*mu).sqrt().recip();integrated=point*dt
        else:
            k0=-m[1].rng()
            if lo(k0)<=0:raise ValueError('core curvature enclosure')
            frac=Ball([.000021385,.001521384][side])
            sk=(Ball(hi(k0))*(1+frac)).sqrt()
            point=(Ball(lo(k0))*(1-frac)).sqrt().recip();integrated=point*dt
        for ixw,(intw,ptr) in enumerate([(dt,Ball(1.)),(dt*sk,sk),(integrated,point)]):
            packets[0][ixw]+=zero*intw
            if ptr is None:
                packets[1][ixw]+=linear*(intw*1.35e-6)
            else:
                packets[2][ixw]+=(linear*ptr)*(linear*ptr)*dt
    result=[]
    for j in range(3):
        a=packets[0][j]+packets[1][j]
        b=packets[2][j]
        sr=Ball(np.sqrt(np.nextafter(b.hull()[1],np.inf))*(1+1e-14)+1e-280)
        a+=sr*2.135728e-9
        result.append(np.nextafter(a.hull()[1],np.inf).tolist())
    return dict(side=side,angularCells=N,radialCells=len(xs)-1,
        field='R556 P3 rotation',columns=['A','A_theta','c','c_theta','d','d_theta','Vweak','Vstrong','beta','beta_theta','A_beta','A_beta_theta','c_beta'],
        weights=['1','sqrt(kappa)','1/sqrt(kappa)'],bounds=result)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('data',type=Path);ap.add_argument('--side',type=int,choices=(0,1),required=True)
    ap.add_argument('--angles',type=int,default=512)
    a=ap.parse_args();print(json.dumps(run(a.data,a.side,a.angles),separators=(',',':')),flush=True)
