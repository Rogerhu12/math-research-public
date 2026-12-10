"""Periodic Chebyshev development of the actual protected waist at K=-1/4. Both real unit asymptotic vectors and intrinsic Fermi coordinates are integrated without numerical angular derivatives."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.integrate import cumulative_simpson
from r940_develop_one_complete_analytic_waist_split_position_with_a_literal_swept_rotation_on_the_beta_belt import Waist,theta_data

D=.5
def rot(a,q,ang):
    return a*np.cos(ang)[:,None]+np.cross(q,a)*np.sin(ang)[:,None]+q*(np.sum(q*a,axis=1)*(1-np.cos(ang)))[:,None]
def local(A,B,X,Y,p,q,u,h):
    dot=np.sum(A*B,axis=1);cs=np.sqrt(np.maximum(1e-30,(1+dot)/2));sn=np.sqrt(np.maximum(1e-30,(1-dot)/2))
    axis=(A+B)/(2*cs[:,None]);ang=4*D*cs*h
    A1=rot(A,axis,ang);B1=rot(B,axis,ang)
    X1=X+(A-B+4*rot(A-B,axis,ang/2)+A1-B1)*(h/6)
    v=p-q;s=p+q;g=-4*D**2*dot
    def trace(dt):
        # Entire Taylor form, uniformly |g|<=1, dt<.01; the omitted terms are well below binary64.
        e=g*dt*dt;C=1+e*(.5+e*(1/24+e/720));S=dt*(1+e*(1/6+e*(1/120+e/5040)))
        return C*Y+S*v,C*v+g*S*Y
    Ym,_=trace(h/2);Y1,v1=trace(h)
    u1=u-h*sn*s/(6*D*cs)*(1/(1+Y*Y)+4/(1+Ym*Ym)+1/(1+Y1*Y1))
    return A1,B1,X1,Y1,(s+v1)/2,(s-v1)/2,u1
def solve(n,ws,depths,out):
    t=np.linspace(0,2*np.pi,16*n+1);rho,_,_,_=theta_data(t,ws.d);cs=D*rho/np.hypot(1,D*rho)
    grid=cumulative_simpson(np.hypot(1,D*rho)/(2*D),x=t,initial=0)
    mat=cumulative_simpson(rho,x=t,initial=0);period=mat[-1];x=grid[-1]*np.arange(n)/n;h=grid[-1]/n
    theta=CubicSpline(grid,t)(x);u=CubicSpline(t,mat)(theta);rho,dr,N,T=theta_data(theta,ws.d)
    cs=D*rho/np.hypot(1,D*rho);sn=1/np.hypot(1,D*rho);v=np.tile([0.,0.,1.],(n,1))
    A=cs[:,None]*T+sn[:,None]*v;B=cs[:,None]*T-sn[:,None]*v
    state=(A,B,ws.xy(theta),np.zeros(n),D*sn,-D*sn,u);rings=[np.full((n,16),np.nan) for _ in depths];complete=[np.zeros(n,dtype=bool) for _ in depths];elapsed=0
    while not all(c.all() for c in complete):
        prev=state;A,B,X,Y,p,q,u=local(*state,h/2)
        A=np.roll(A,-1,axis=0);p=np.roll(p,-1);B=np.roll(B,1,axis=0);q=np.roll(q,1)
        state=local(A,B,X,Y,p,q,u,h/2);elapsed+=h
        assert elapsed<.8
        for ir,z in enumerate(depths):
            active=(~complete[ir])&(state[3]>=np.sinh(D*z))
            if not np.any(active):continue
            t=(np.sinh(D*z)-prev[3][active])/(state[3][active]-prev[3][active]);f=[]
            for a,b in zip(prev,state):
                w=t[:,None] if a.ndim==2 else t
                f.append(a[active]*(1-w)+b[active]*w)
            A,B,X,Y,p,q,u=f;A/=np.linalg.norm(A,axis=1)[:,None];B/=np.linalg.norm(B,axis=1)[:,None]
            dot=np.sum(A*B,axis=1);cs=np.sqrt((1+dot)/2);sn=np.sqrt((1-dot)/2);T=(A+B)/(2*cs[:,None]);V=(A-B)/(2*sn[:,None]);N=np.cross(T,V)
            g=(p+q)/(2*D*cs);v=(p-q)/(2*D*sn);psi=np.hypot(g,v);s=g/psi;c=v/psi;k1=D*sn/cs;k2=-D*cs/sn
            kk=k1*c*c+k2*s*s;mm=(k1-k2)*s*c;nn=k1*s*s+k2*c*c
            rings[ir][active]=np.c_[u,X,c[:,None]*T-s[:,None]*V,s[:,None]*T+c[:,None]*V,N,kk,mm,nn]
            complete[ir][active]=True
    rec=[];outdata=[]
    for z,R in zip(depths,rings):
        raw=R[np.argsort(R[:,0])];uu=raw[:,0];assert max(np.diff(uu))<.1 and period-(uu[-1]-uu[0])>0
        uu=np.r_[uu,uu[0]+period];v=np.vstack([raw[:,1:],raw[0,1:]])
        U=period*np.arange(n)/n;mats=(U-uu[0])%period+uu[0];sp=CubicSpline(uu,v,axis=0,bc_type='periodic');Q=sp(mats);X,T,V,N=Q[:,:3],Q[:,3:6],Q[:,6:9],Q[:,9:12];k,m,b=Q[:,12:].T;J=np.cosh(D*z)
        xu=sp(mats,1)[:,:3];nu=sp(mats,1)[:,9:12];w=r=.294;Y=X-r*N
        ratio=np.inf;pair=None;diam=0
        stride=max(1,n//2048);idx=np.arange(0,n,stride)
        for i in idx:
            j=idx[idx!=i];den=2*np.sin(np.pi*(j-i)/n)**2
            v=(np.sum((Y[i]-Y[j])*N[i],axis=1)/den);a=np.argmin(v)
            if v[a]<ratio:ratio=float(v[a]);pair=[int(i),int(j[a])]
            diam=max(diam,np.max(np.linalg.norm(X[j]-X[i],axis=1)))
        rec.append(dict(z=z,frame_position_tan=float(np.linalg.norm(xu-J*T,axis=1).max()),frame_normal_tan=float(np.linalg.norm(nu-J*(k[:,None]*T+m[:,None]*V),axis=1).max()),joint_rim_exposure=float(ratio),weak_pair=pair,rolling_center_max=float(np.linalg.norm(Y,axis=1).max()),position_radius_max=float(np.linalg.norm(X,axis=1).max()),normal_vertical=[float(N[:,2].min()),float(N[:,2].max())],Gauss=float(abs(k*b-m*m+D*D).max()),rim_chord_diameter=float(diam)));outdata.append(Q)
    f=out/f"actual-chebyshev-beta-cauchy-rings-{n}.npz";np.savez_compressed(f,angles=n,intrinsic_waist_arclength=U,period=period,terminal_y=depths,fields=np.stack(outdata),waist=[ws.A,ws.B,ws.R,ws.d])
    print(json.dumps(dict(resolution=n,largest_chebyshev_time=elapsed,material_period=period,checks=rec,member=hashlib.sha256(f.read_bytes()).hexdigest())),flush=True)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True);w=Waist()
    for n in cfg['chebyshev_angles']:solve(n,w,np.array(cfg['chebyshev_depths']),out)
if __name__=='__main__':main()
