"""Enclose the projected field-to-mean response outside the two subtracted root jets."""
import argparse,json
from pathlib import Path
import numpy as np
from broad_phase_mean import H,A,L,E,CSTAR,estimate_metric,poly
from r508_material_scalar import Ball,Scalar,AngleField,digest

def sqr(x):return x*x
def size(x):return float(np.max(x.mag()))
def upper(x):return float(np.max(np.nextafter(x.c+x.r,np.inf)))
def lower(x):return float(np.min(np.nextafter(x.c-x.r,-np.inf)))

def base(AF,i,ab,regime):
    Z=AF.Z;dt=ab-Ball(Z.times[i]);hh=Ball(Z.times[i+1])-Ball(Z.times[i]);xx=dt/hh
    M=Ball(6)-Ball(5.05); vb=[Ball(0.),Ball(0.)];pb=[Ball(0.),Ball(0.)];qb=[Ball(0.),Ball(0.)]
    if regime=='after':
        pb=[M/140,Ball(0.)];vb=[M*M/280+(ab-6)*pb[0],-M*M/2520]
    if regime=='middle':
        u=(ab-Ball(5.05))/M
        for j,co in enumerate([[0,0,0,1,-3,3,-1],[0,0,0,-1,5,-9,7,-2]]):
            qb[j]=poly([Ball(a) for a in co],u)
            pb[j]=M*poly([Ball(0.)]+[Ball(a)/(n+1) for n,a in enumerate(co)],u)
            vb[j]=M*M*poly([Ball(0.),Ball(0.)]+[Ball(a)/((n+1)*(n+2)) for n,a in enumerate(co)],u)
    vv=[];pp=[];qq=[]
    for j,z in enumerate(AF.base(i)):
        co=[z.at(k+2) for k in range(6)]
        q=poly(co,xx);p=dt*poly([a/(k+1) for k,a in enumerate(co)],xx)+z.at(1)
        v=(dt*poly([a/((k+1)*(k+2)) for k,a in enumerate(co)],xx)+z.at(1))*dt+z.at(0)
        ac=AF.bubbles[j].at(0);bc=AF.bubbles[j].at(1)
        vv.append(v+ac*vb[0]+bc*vb[1]);pp.append(p+ac*pb[0]+bc*pb[1]);qq.append(q+ac*qb[0]+bc*qb[1])
    vv[0]=vv[0]+Ball(0.,CSTAR)
    return vv,pp,qq

def signed_box(x,lower_bound,upper_bound):
    l=np.maximum(np.nextafter(x.c-x.r,-np.inf),lower_bound)
    r=np.minimum(np.nextafter(x.c+x.r,np.inf),upper_bound)
    if np.any(l>r):raise ValueError('disjoint field identities')
    return Ball.endpoints(l,r)

def block(AF,i,row,lo,hi,roots,modeList):
    ab=Ball.endpoints(lo,hi)
    (v,a,aa),(p,pa,paa),(pp,ppa,_)=base(AF,i,ab,'before' if hi<=5.05 else 'after' if lo>=6 else 'middle')
    u,k,kp,w=[Ball.endpoints(*row[key]) for key in ("u","k","kp","w")];w2=w*w;W=signed_box(2*v-(p*p+a*a)/w2,.631,7.01)
    rt=W.sqrt();C=signed_box((aa+u*p)/w2-1,-7.55,-.388);S=(pp-u*p)/w2-1;M=(pa-u*a)/w2
    Q=signed_box(-w*C/rt,.14,16.5);q=-k;qr=q.sqrt();G=2*p*(S-M*M/C)/W-u;h=-2*(p*M+a*C)/W;B=-kp/(2*q)+G
    # Any of the sharper R497/R520 pointwise F bounds implies this common enclosure.
    F=Ball(0.,2.34e-9);det=F+k*W/w2
    def df(z,za,zaa,zp,zpa,zpp):
        dW=2*z-2*(p*zp+a*za)/w2
        dC=(zaa+u*zp)/w2;dS=(zpp-u*zp)/w2;dM=(zpa-u*za)/w2
        dd=dS*C+S*dC-2*M*dM
        dQ=Q*(dC/C-dW/(2*W))
        dG=2*(zp*det+p*dd)/(W*C)-(G+u)*(dW/W+dC/C)
        dh=-2*(zp*M+p*dM+za*C+a*dC)/W-h*dW/W
        dWV=k*dW/(2*w2*W*rt)+3*dd/(W*rt)-4.5*det*dW/(W*W*rt)
        return (dQ*B*B+2*Q*B*dG)/(8*qr)-w*w2*dWV/(2*qr)-qr*(2*h*dh-h*h*dQ/Q)/(8*Q)
    weights=[size(df(*v)) for v in np.eye(6)]
    ctime=(paa-k*p+u*pp)/w2-2*u*(C+1)
    mtime=(ppa+k*a-u*pa)/w2-2*u*M
    wtime=2*p-2*(p*pp+a*pa-u*(p*p+a*a))/w2
    D=-C/(W*rt);Sc=M/(W*rt);Gcoef=(-S+F/C)/(W*rt)
    Dp=(-ctime+1.5*C*wtime/W)/(W*rt);Sp=(mtime-1.5*M*wtime/W)/(W*rt)
    VV=(2*k+3*w2*F/W)/(W*rt)
    # Exact R527 fixed-scalar weak column in the middle (chi=1).
    be2=rt.recip()
    be1=(p*(S-C)+2*a*M-F*p/C)/(W*rt)
    be0=(-4*w2*F-2*w2*(S+C)-4*k*v+w2*F*(2-3*(p*p+a*a)/(w2*W)+2*(C+1)/C))/(W*rt)
    if lower(D)<=0:raise ArithmeticError('time mass')
    # For all normalized H^1 data on the complete annulus Lebesgue time length >1,
    # using an adjacent interval of length one gives the H^1 point trace <=sqrt(2).
    trace=1.415
    BM=size(be2);BL=size(be1);BV=size(be0)
    # c1=(u_plus-u_minus)/(2/32768) times a unit cutoff. |u_minus|,|u_plus|<1;
    # 32768 safely bounds c1. |c1'|/w^2<1833.044332 on the real annulus.
    du,ddu,_=[Ball.endpoints(*v) for v in row['eta']]
    eta=BM*size(ddu)+BL*size(du)+BV*1.235
    kw=size(w2*rt/(2*v*v))*1.00001 # R517 |Z|<2 and l_b=l_* in the negative band.
    left=roots[1].c-H*(A+4*L+E)-2e-14;right=roots[1].c-H*A+2e-14
    active=bool(hi>left and lo<right)
    metric=(BM+BL*H*L+BV*H*H*L*L) if active else 0.
    out=[]
    for m in modeList:
        n=3*m
        # D_m z'' = lower order+actual metric/auxiliary loads; P_m is orthogonal.
        t0=(n*size(Sp)+n*n*size(Gcoef)+size(VV))/lower(D)
        t1=(size(Dp)+2*n*size(Sc))/lower(D)
        Wz=weights[0]+n*weights[1]+n*n*weights[2]+weights[5]*t0
        Wp=weights[3]+n*weights[4]+weights[5]*t1
        Wf=weights[5]/lower(D)
        h=Ball(hi)-Ball(lo)
        vals=[Wz*trace, Wp*Wp,Wf*metric,Wf*eta,Wf*kw]
        out.append([x*(1+2e-12)*h for x in vals])
    return out

def main():
    p=argparse.ArgumentParser();p.add_argument('physical',type=Path);p.add_argument('optical',type=Path)
    p.add_argument('--angles',type=int,default=512);p.add_argument('--part',type=int,default=0);p.add_argument('--parts',type=int,default=1)
    a=p.parse_args()
    if not (a.optical/'broad-amp.ndjson').is_file():raise ValueError('physical amplitude and metric grid required')
    if digest(a.optical/'roots.json')!='09e60b969e3f7256ca72ca705ec467454b2f1e505b09bf0ab162a7c58700f418':raise ValueError('roots')
    R=[Ball.endpoints(*x['root']) for x in json.loads((a.optical/'roots.json').read_text())]
    Z=Scalar(a.physical/'meta.json',a.physical/'jets.bin'); AF=AngleField(Z,a.angles,arcs=True);modes=(3,7)
    # Use the same fixed material-time outer endpoints that the complementary inner cells use.
    left=R[0].c+1.99e-5;right=R[1].c-1.99e-5
    if not (1.98e-5<lower(Ball(left)-R[0])<=upper(Ball(left)-R[0])<2e-5 and 1.98e-5<lower(R[1]-Ball(right))<=upper(R[1]-Ball(right))<2e-5):raise ValueError('inner radii')
    acc=[[Ball(0.) for i in range(5)] for m in modes];cells=0;end=left
    dt=1.99e-5;geo=[]
    while dt<.2:
        geo.extend([R[0].c+dt,R[1].c-dt]);dt*=1.06
    extra=[5.05,6,R[1].c-H*(A+4*L+E)-2e-14,R[1].c-H*A+2e-14,*geo]
    def piece(row,ll,rr,i,depth=0):
        nonlocal cells
        try:res=block(AF,i,row,ll,rr,R,modes)
        except ArithmeticError:
            if depth>=8:raise ArithmeticError(f'unresolved material cell {ll} {rr} {i}')
            md=(ll+rr)/2;piece(row,ll,md,i,depth+1);piece(row,md,rr,i,depth+1);return
        for j in range(2):
            for k in range(5):acc[j][k]=acc[j][k]+res[j][k]
        cells+=1
    for nr,line in enumerate((a.optical/'broad-amp.ndjson').open()):
        row=json.loads(line);l=max(left,row['l']);r=min(right,row['r'])
        if l>=r:continue
        if l!=end:raise ArithmeticError('gap')
        end=r
        if nr%a.parts!=a.part:continue
        cuts=[l,r]
        for ll,rr in zip(cuts[:-1],cuts[1:]):
            i=int(np.searchsorted(Z.times,(ll+rr)/2)-1)
            if not Z.times[i]<=ll<=rr<=Z.times[i+1]:raise ArithmeticError('panel')
            piece(row,ll,rr,i)
    if end!=right:raise ArithmeticError('incomplete')
    print(json.dumps({'state':'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203','part':a.part,'parts':a.parts,'cells':cells,'cuts':[left,right],'angles':a.angles,'columns':['fieldL1','timeDerivativeL2Squared','wideForcing','etaForcing','kwForcing'],'rows':[[float(x.mag()) for x in rr] for rr in acc]},indent=2))
if __name__=='__main__':main()
