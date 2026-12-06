"""Physical meridian arclength and angular registration on the actual oblique-cut cap.

The original and moving caps use a common polar chart identified with the
same Cartesian B-cylinder near the pole. Integrate the angular derivative
by parts before combining it with the inverse arclength derivative.
"""
from pathlib import Path
import json,sys
import numpy as np
from numpy.polynomial import Legendre,Polynomial
from scipy.interpolate import CubicSpline
from scipy.special import roots_legendre
import cap

B=cap.B
RHO=.045
C=.5

def dot(a,b):
    return np.sum(a*b,axis=-1)
def step(q):
    z=np.clip((q-.10)/.80,0,1)
    return z**3*(10-15*z+6*z*z),30*z*z*(1-z)**2/.80
def foot(u,t):
    x,z,ct,st,k,_=cap.circle(u,t)
    f=np.stack((x-cap.R*st,z+cap.R*ct),axis=-1)
    v=(1-cap.R*k)[:,None]*np.stack((ct,st),axis=-1)
    rad=np.linalg.norm(f,axis=-1);dr=dot(f,v)/rad
    # Lift bearing by pi/2 so its origin is the negative z axis.
    b=np.arctan2(f[:,0],-f[:,1])%(2*np.pi)
    ds=(f[:,0]*v[:,1]-f[:,1]*v[:,0])/rad**2
    if np.any(ds<=0):raise ArithmeticError('inner stadium bearing failed')
    g=f[:,0]/rad;gp=(v[:,0]-g*dr)/rad
    y=np.sqrt(B**2-(RHO*g)**2);yp=-RHO**2*g*gp/y
    hi=np.arctan2(rad*y,B*RHO)
    hip=B*RHO*(dr*y+rad*yp)/((rad*y)**2+(B*RHO)**2)
    return f,b,ds,hi,hip
def unwrap_bearing(u,b):
    return b+2*np.pi*np.rint(u/cap.PERIOD-b/(2*np.pi))
def to_bearing(b,t):
    turn=np.floor(b/(2*np.pi));target=b-turn*2*np.pi
    lo=np.zeros_like(b);hi=lo+cap.PERIOD
    for _ in range(44):
        m=(lo+hi)/2;bb=foot(m,t)[1]
        lo=np.where(bb<target,m,lo);hi=np.where(bb<target,hi,m)
    return (lo+hi)/2+turn*cap.PERIOD
def args(alpha,f):
    x,z=f.T;co=np.cos(alpha);si=np.sin(alpha)
    a=co**2;b=(co*x/B)**2+si**2;e=(co*(.4*x+.2*z)+B*si)/cap.LEVEL
    lam=cap.scale_at(a,b,e)
    v,_=cap.maximum(lam**2*a,lam**2*b,cap.EPS)
    return np.stack((lam**2*(a-b)/cap.EPS,(v-lam*e)/cap.DELTA),axis=-1)
def cuts(u,t,f,hi,screen):
    turns=np.linspace(0.,1.,screen)
    a=cap.SEAM+(hi[:,None]-cap.SEAM)*turns
    val=args(a.ravel(),np.repeat(f,screen,axis=0)).reshape(len(u),screen,2)
    panels=[list(np.linspace(cap.SEAM,h,13)) for h in hi]
    rr=[];lo=[];rt=[];direction=[];fam=[];level=[]
    for j in range(2):
        for k in (-1.,-.65,0.,.65,1.):
            y=val[:,:,j]-k;r,i=np.where(y[:,:-1]*y[:,1:]<0)
            rr.extend(r);lo.extend(a[r,i]);rt.extend(a[r,i+1])
            direction.extend(np.sign(y[r,i]));fam.extend([j]*len(r));level.extend([k]*len(r))
    rr=np.asarray(rr,int);lo=np.asarray(lo);rt=np.asarray(rt);fam=np.asarray(fam,int)
    levels=np.asarray(level);sg=np.asarray(direction);I=np.arange(len(rr))
    for _ in range(35):
        m=(lo+rt)/2;v=args(m,f[rr])[I,fam]-levels;s=v*sg>0
        lo=np.where(s,m,lo);rt=np.where(s,rt,m)
    for row,v in zip(rr,(lo+rt)/2):panels[row].append(v)
    return [np.unique(v) for v in panels]
def true_jets(alpha,u,t):
    # Bound working memory independently of the tensor grid.
    result=[]
    for ix in np.array_split(np.arange(len(alpha)),max(1,int(np.ceil(len(alpha)/4096)))):
        d=cap.cap_jets(alpha[ix],u[ix],t)
        result.append(d['jets'])
    return np.concatenate(result)
def speed_terms(j):
    a,s,aa=j[:,1],j[:,2],j[:,3];v=np.linalg.norm(a,axis=1)
    if np.any(v<=1.e-10):raise ArithmeticError('meridian stopped before the pole circle')
    T=a/v[:,None];perp=s-dot(T,s)[:,None]*T
    # The large tangent term in X_s is removed before forming the product.
    return v,dot(aa,perp)/v,T,perp
def prim(t,c):
    return np.polynomial.polynomial.polyval(t,c).T
def ray(u,w,t,nq,screen):
    unique,inv=np.unique(u,return_inverse=True)
    f,b,bs,hi,hip=foot(unique,t)
    panels=cuts(unique,t,f,hi,screen);ll=np.array([len(p)-1 for p in panels])
    first=np.r_[0,np.cumsum(ll)[:-1]];rays=np.repeat(np.arange(len(unique)),ll)
    start=np.concatenate([p[:-1] for p in panels]);delta=np.concatenate([np.diff(p) for p in panels])
    g,weights=roots_legendre(nq);g=(1+g)/2;weights=weights/2
    pro=np.eye(nq);polys=[Legendre.fit(g,p,nq-1,domain=[0.,1.]).integ(lbnd=0).convert(kind=Polynomial).coef for p in pro]
    coeff=np.stack(polys,axis=1)
    a=start[:,None]+delta[:,None]*g
    j=true_jets(a.ravel(),np.repeat(unique[rays],nq),t)
    speed,ibp,_,_=speed_terms(j)
    speed=speed.reshape(-1,nq);ibp=ibp.reshape(-1,nq)
    full=np.stack((speed@weights,ibp@weights),axis=-1)*delta[:,None]
    cum=[np.vstack((np.zeros(2),block.cumsum(axis=0))) for block in np.split(full,first[1:])]
    tot=np.array([q[-1] for q in cum]);L=tot[:,0]
    bot=true_jets(np.full(len(unique),cap.SEAM),unique,t);top=true_jets(hi,unique,t)
    v1,i1,T1,p1=speed_terms(top);v0,i0,T0,p0=speed_terms(bot)
    t0=dot(T0,bot[:,2]);Ls=dot(T1,top[:,2])+v1*hip-t0-tot[:,1]
    if np.min(L)<=C:raise ArithmeticError(('length',np.min(L)))
    h,hp=step(w);want=C*w+(L[inv]-C)*h;cw=C+(L[inv]-C)*hp
    cell=np.array([min(len(cum[i])-2,max(0,np.searchsorted(cum[i][:,0],l,'right')-1)) for i,l in zip(inv,want)])
    pos=first[inv]+cell
    before=np.array([cum[i][k] for i,k in zip(inv,cell)])
    a=np.zeros(len(w));b=a+1
    for _ in range(40):
        m=(a+b)/2;value=delta[pos]*dot(prim(m,coeff),speed[pos])+before[:,0]
        a=np.where(value<want,m,a);b=np.where(value<want,b,m)
    m=(a+b)/2
    integ=delta[pos]*dot(prim(m,coeff),ibp[pos])+before[:,1]
    alpha=start[pos]+m*delta[pos]
    jj=true_jets(alpha,u,t);v,_,T,trans=speed_terms(jj)
    # At fixed w, I_s=[T.X_s]_bottom^alpha-integral(T_alpha.X_s).
    # This form never subtracts two very large tangential speeds.
    Yu=trans+T*(t0[inv]+integ+h*Ls[inv])[:,None]
    Yw=cw[:,None]*T
    return jj[:,0],Yu,Yw,dict(min_L=float(min(L)),max_L=float(max(L)),
             min_cw=float(min(cw)),alpha=alpha,raw=jj[:,1:3],L=L[inv],Ls=Ls[inv],
             radial_derivative=cw/v)
def metric(j,k):
    G=j@j.transpose(0,2,1);G0=k@k.transpose(0,2,1)
    A=np.linalg.inv(np.linalg.cholesky(G0))
    diff=A@(G-G0)@A.transpose(0,2,1)
    eig=np.linalg.eigvalsh(diff)
    return np.stack((diff[:,0,0],diff[:,0,1],diff[:,1,1]),axis=-1),np.max(abs(eig),axis=1)
def run(phase,ns,nw,nq):
    baseang=np.arange(ns)*cap.PERIOD/ns
    s,w=np.meshgrid(baseang,np.linspace(0,1,nw))
    s=s.ravel();w=w.ravel()
    eta=.32*phase/.95;u0=s+eta
    _,b0,db0,_,_=foot(s,0.);_,b1,db1,_,_=foot(u0,phase)
    b0=unwrap_bearing(s,b0);b1=unwrap_bearing(u0,b1)
    h,hp=step(w);v=to_bearing((1-h)*b1+h*b0,phase)
    dv=foot(v,phase)[2]
    vs=((1-h)*db1+h*db0)/dv;vw=hp*(b0-b1)/dv
    x,p,q,a=ray(s,w,0.,nq,97)
    y,pu,qw,b=ray(v,w,phase,nq,97)
    base=np.stack((p,q),axis=1);curr=np.stack((vs[:,None]*pu,qw+vw[:,None]*pu),axis=1)
    d,e=metric(curr,base)
    u_j=true_jets(a['alpha'],u0,phase)
    raw,eraw=metric(u_j[:,1:3],a['raw'])
    edge=np.isclose(w,0);pole=np.isclose(w,1)
    counts=np.bincount(np.argmax(abs(d),axis=1),minlength=3)
    res=dict(phase=phase,angular=ns,radial=nw,quadrature=nq,raw_native=float(max(eraw)),
       registered=float(max(e)),rms=float(np.sqrt(np.mean(e**2))),entries=np.max(abs(d),axis=0).tolist(),
       worst_waist_s=float(s[np.argmax(e)]),worst_w=float(w[np.argmax(e)]),
       pole_world_error=float(np.max(np.linalg.norm(y[pole]-x[pole],axis=1))),
       pole_metric_error=float(max(e[pole])),seam_metric_error=float(max(e[edge])),
       min_angular_derivative=float(min(vs)),min_length_clock=min(a['min_cw'],b['min_cw']),
       min_radial_derivative=float(min(b['radial_derivative'])),
       lengths=[a['min_L'],a['max_L'],b['min_L'],b['max_L']],
       largest_component_counts=counts.tolist())
    directory=Path('out');directory.mkdir(exist_ok=True)
    np.savez_compressed(directory/f'registered-cap-{phase}-{ns}-{nq}.npz',s=s,w=w,v=v,
        raw_material_alpha=a['alpha'],moving_material_alpha=b['alpha'],X0=x,X=y,
        TX0=base,TX=curr,G_relative=d,relative_spectral=e,raw_relative=raw,report=json.dumps(res))
    return res
def return_metric(phase,n=768):
    """Only two characteristics and the three vertical frame components are needed."""
    import belt
    from scipy.integrate import solve_ivp
    from scipy.interpolate import CubicSpline
    from qreturn import controlled_clock
    belt.D=.18
    # At the planar waist Ey=Ny=0, Vy=1 in every material bearing.
    s,theta,rad,*_=belt.input_circle(phase,n)
    a=np.arctan(.18*rad);y=np.stack((a,a,np.zeros(n),np.ones(n),np.zeros(n)))
    omega=2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n);omega[n//2]=0.
    def rhs(v,y):
        a,b,ey,vy,ny=y;p,q=np.tan(a),np.tan(b)
        ds=np.fft.ifft(np.fft.fft(y[:2],axis=1)*omega[None,:],axis=1).real
        cf=.18*np.tanh(.18*v);P=np.cosh(.18*v)
        m=.18*(p-q)/(p+q);nn=-.36*p*q/(p+q)
        return np.stack((q*(cf-ds[0]/P),p*(cf+ds[1]/P),m*ny,nn*ny,-m*ey-nn*vy))
    nodes=np.linspace(0.,.453,907);data=np.zeros((len(nodes),2,n))
    data[0]=y[[2,3]]
    for i in range(len(nodes)-1):
        v=nodes[i];dt=nodes[i+1]-v
        k1=rhs(v,y);k2=rhs(v+dt/2,y+dt*k1/2)
        k3=rhs(v+dt/2,y+dt*k2/2);k4=rhs(v+dt,y+dt*k3)
        y+=dt*(k1+2*k2+2*k3+k4)/6;data[i+1]=y[[2,3]]
    vr=np.unique(np.r_[np.linspace(.30,1.34,162),.34,.94,.98,1.22])
    clocks=np.asarray([controlled_clock(float(v),.30,.04,.06) for v in vr])
    j,dj,_=clocks.T;P=np.cosh(.18*j)[:,None];dj=dj[:,None]
    vertical=CubicSpline(nodes,data,axis=0)(j)
    eta=.32*phase/.95
    vertical=np.fft.ifft(np.fft.fft(vertical,axis=-1)*np.exp(eta*omega)[None,None,:],axis=-1).real
    Ey,Vy=vertical.transpose(1,0,2)
    g=np.zeros((len(j),n,2,2))
    g[:,:,0,0]=P*P;g[:,:,0,1]=g[:,:,1,0]=P*(1-dj)*Ey
    g[:,:,1,1]=dj*dj+(1-dj)**2+2*dj*(1-dj)*Vy
    return g,vr,s
def full_return_gram(t):
    g0,v,s=return_metric(0.);g,_,_=return_metric(t)
    A=np.linalg.inv(np.linalg.cholesky(g0));d=A@(g-g0)@A.swapaxes(-1,-2)
    e=np.linalg.eigvalsh(d)
    ids=np.unravel_index(np.argmax(abs(e)),e.shape)
    out=dict(phase=t,maximum=float(abs(e).max()),
        entries=np.max(abs(d),axis=(0,1)).tolist(),worst_v=float(v[ids[0]]),worst_s=float(s[ids[1]]))
    np.savez_compressed('out/geometric-return-metric.npz',s=s,v=v,G0=g0,G=g,report=json.dumps(out))
    print('TRUE_GEOMETRIC_RETURN_GRAM',json.dumps(out),flush=True)
    return out
def main():
    t=float(sys.argv[1]);out=[]
    Path("out").mkdir(exist_ok=True)
    ret=full_return_gram(t)
    for ns,nw,nq in [(48,25,8),(96,49,12)]:
        ans=run(t,ns,nw,nq);out.append(ans)
        print('TRUE_REGISTERED_CAP',json.dumps(ans),flush=True)
    Path('out/report.json').write_text(json.dumps(dict(cap=out,geometric_return=ret),indent=2))
if __name__=='__main__':main()
