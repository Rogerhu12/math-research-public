"""Close the five existing developed belts with a smooth convex transverse cap and an explicitly priced return."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
import belt

R=.996
B=3.61
EPS=1e-5


def hermite(z):
    return z*z*(3-2*z)


def primitive(z):
    return z**3-.5*z**4


def clock(v):
    if v<=.30: return v,1.,0.
    if v<=.66:
        z=(v-.30)/.36
        return .30+.36*(z-2*primitive(z)),1-2*hermite(z),-12*z*(1-z)/.36
    if v<=.82: return .30-(v-.66),-1.,0.
    z=min(1.,(v-.82)/.28)
    return max(0.,.14+.28*(-z+primitive(z))),-1+hermite(z),6*z*(1-z)/.28


def state_at_saved(data,row):
    v=float(data['v'][row])
    j=data['jets'][row]
    N=data['N'][row]
    p=np.cosh(belt.D*v)
    k=np.einsum('ij,ij->i',j[:,5],N)/p**2
    m=np.einsum('ij,ij->i',j[:,4],N)/p
    a=np.arctan((m+belt.D)/k)
    b=np.arctan((belt.D-m)/k)
    return np.column_stack((a,b,j[:,0],j[:,2]/p,j[:,1],N))


def advance(state,v,stop,ds):
    count=max(1,int(np.ceil((stop-v)/.0015)))
    if stop==v: return state
    dt=(stop-v)/count
    for i in range(count):
        s=v+dt*i
        a=belt.rhs(s,state,ds)
        b=belt.rhs(s+dt/2,state+dt*a/2,ds)
        c=belt.rhs(s+dt/2,state+dt*b/2,ds)
        d=belt.rhs(s+dt,state+dt*c,ds)
        state=state+dt*(a+2*b+2*c+d)/6
    return state


def middle(data):
    s=data['s']; saved_v=data['v']
    freq=(2j*np.pi*np.fft.fftfreq(len(s),d=belt.PERIOD/len(s)))[:,None]
    def ds(x): return np.fft.ifft(freq*np.fft.fft(x,axis=0),axis=0).real
    v=np.unique(np.r_[saved_v,np.linspace(.30,1.10,67),.30,.48,.66,.82,1.10])
    clk=np.asarray([clock(t) for t in v])
    states={}
    prev=0.
    state=state_at_saved(data,0)
    for h in np.unique(clk[:,0]):
        row=np.searchsorted(saved_v,h,side='right')-1
        if saved_v[row]>=prev:
            state=state_at_saved(data,row);prev=float(saved_v[row])
        state=advance(state,prev,float(h),ds)
        states[h]=state
        prev=float(h)
    fields=[];Ns=[];curvs=[];det=[]
    up=np.array([0.,1.,0.])
    for t,(h,d,e) in zip(v,clk):
        raw,normal,_,_=belt.output(h,states[h],ds)
        F,V,P,Fvv,Fvs,Fss=raw.transpose(1,0,2)
        Y=F+(t-h)*up
        Yv=up+d*(V-up)
        Ys=P
        Yvv=d*d*Fvv+e*(V-up)
        Yvs=d*Fvs
        n=np.cross(Ys,Yv)
        area=np.linalg.norm(n,axis=1)
        n=n/area[:,None]
        D1=np.stack((Yv,Ys),axis=1)
        G=D1@D1.transpose(0,2,1)
        L=np.linalg.cholesky(G)
        II=np.asarray([[np.sum(Yvv*n,axis=1),np.sum(Yvs*n,axis=1)],
                       [np.sum(Yvs*n,axis=1),np.sum(Fss*n,axis=1)]]).transpose(2,0,1)
        inv=np.linalg.inv(L)
        eig=np.linalg.eigvalsh(inv@II@inv.transpose(0,2,1))
        fields.append(np.stack((Y,Yv,Ys,Yvv,Yvs,Fss),axis=1))
        Ns.append(n);curvs.append(eig);det.append(area)
    return v,np.asarray(fields),np.asarray(Ns),np.asarray(curvs),np.asarray(det)


def abs_smooth(t):
    u=np.clip(t/EPS,-1.,1.)
    c=35/128+35/16*(u**2/2-u**4/4+u**6/10-u**8/56)
    d=35/16*(u-u**3+3*u**5/5-u**7/7)
    return np.where(abs(t)<EPS,EPS*c,abs(t)),np.where(abs(t)<EPS,d,np.sign(t))


def shell(data):
    X=data['jets'][0,:,0]
    N=-data['N'][0]
    foot=X-R*N
    n=len(foot)
    px=foot[:,0]
    # One free ray angle on the entire cap. Additional rows resolve both
    # sides of the epsilon-wide transition in the defining function.
    lo_angle=np.arctan(1.10/B)
    regular=np.broadcast_to(np.linspace(lo_angle,np.pi/2,57)[:,None],(57,n))
    ratios=np.linspace(-1.3,1.3,17)
    edge=np.arctan(np.sqrt(1+EPS*ratios[:,None]-(px/B)**2))
    angles=np.concatenate((regular,edge),axis=0)
    c=np.cos(angles);h=np.sin(angles)
    w=c[:,:,None]*foot[None,:,:]
    w[:,:,1]=B*h
    fa=c*c
    fb=(w[:,:,0]**2+w[:,:,1]**2)/B**2
    norm=np.maximum(fa,fb)
    low=(1-EPS)/norm
    high=1/norm
    for _ in range(39):
        m=(low+high)/2
        val=.5*((fa+fb)*m+abs_smooth((fa-fb)*m)[0])
        low=np.where(val<1,m,low)
        high=np.where(val>=1,m,high)
    scale=np.sqrt((low+high)/2)
    core=scale[:,:,None]*w
    _,der=abs_smooth((fa-fb)*scale**2)
    weight=(1+der)/2
    support=np.einsum('ij,ij->i',N,foot)
    grada=(2*scale*c/support)[:,:,None]*N[None,:,:]
    gradb=2*core/B**2
    gradb[:,:,2]=0
    grad=weight[:,:,None]*grada+(1-weight[:,:,None])*gradb
    normal=grad/np.linalg.norm(grad,axis=2)[:,:,None]
    return angles,core+R*normal,normal,weight


def directed():
    ctx.prec=128;a=arb
    ix=a(1)
    for k in range(3,66,2): ix*=a(k-1)/k
    A=1+22*ix;b=1+a(22)/65
    eps=a('.00001');r=a('.996');w=a('.42');d=a('.04');B=a('3.61')
    p=(d*w).cosh()
    slope=a('.93');focal=d*slope
    nchange=(d**2+focal**2).sqrt()
    de=focal*w**2/2
    eta=( ((p-1)+d*w)**2 + (focal*w)**2 ).sqrt()
    diag=d**2*w*2*focal*w+1
    mix=2*d*nchange*w*w/2
    mineig=1-(focal*w)**2/4-mix
    curv=max(float(((diag+d)/mineig).upper()),
             float(((focal+a(25)/3*focal*w+d)/mineig).upper()))
    crest=a('.95')*A+a('.05')*b
    hard=2*(r+(B**2+(b-r)**2).sqrt())+2*de
    late=2*(r+(1-eps).sqrt()*(B**2+(crest-r)**2).sqrt())-2*de
    gap=a('3.35')+r-de-a('.0001')
    route=2*(gap*gap+b*b).sqrt()
    raw=2*a('.95')+2*de
    path=(1+eta)*2*r*(raw/(2*r)).asin()
    assert ((A-r)**2+a('1.11')**2)/B**2<1-2*eps
    assert (A-r)*(1-a('.004')/(b-r))>a('3.35')
    assert (a('.004')>de+a('.0001') and
            (d*w).cosh()<a('1.001') and curv<1.042 and path*a('1.042')<a.pi())
    assert hard<a('9.252') and late>a('11.70') and route>a('9.08')
    return {k:str(x) for k,x in dict(curvature_bound=curv,position=de,tangent=eta,
                 old_to_new_short_route=path,D0_upper=hard,D1_lower=late,
                 unmarked_lower=(late-hard)/2,weak_crossing_lower=route,
                 measured_weak_to_strong_chord=2*A,
                 marked=a('.95')*(A-b),cosh_upper=p).items()}


def main():
    out=Path('new');out.mkdir(exist_ok=True)
    proof=directed()
    reports=[]
    for i in range(5):
        with np.load(Path('original')/f'negative-whole-circle-{i}.npz') as d:
            data={k:d[k] for k in ('s','theta','v','jets','N','phase')}
        v,Y,N,k,area=middle(data)
        ang,cap,cn,wt=shell(data)
        seam=np.max(np.linalg.norm(Y[-1,:,0]-cap[0],axis=1))
        toward=np.max(np.linalg.norm(N[-1]+cn[0],axis=1))
        if seam>1e-9 or toward>1e-9: raise ArithmeticError((seam,toward))
        np.savez_compressed(out/f'closed-transverse-caps-{i}.npz',s=data['s'],v=v,
                            jets=Y,normal_inward=N,curvatures=k,cap_angles=ang,cap=cap,
                            cap_outward_normal=cn,cap_mix=wt)
        reports.append(dict(phase=float(data['phase']),max_curvature=float(np.max(abs(k))),
                            min_area=float(area.min()),seam=seam,normal_seam=toward,
                            mixed_cells=int(np.count_nonzero((wt>0)&(wt<1))),
                            roof_radial_rows=int(len(ang)),transition_rows=len(v)))
    report=dict(directed=proof,replay=reports)
    print(json.dumps(report,indent=2),flush=True)
    (out/'summary.json').write_text(json.dumps(report,indent=2))

if __name__=='__main__':
    main()
