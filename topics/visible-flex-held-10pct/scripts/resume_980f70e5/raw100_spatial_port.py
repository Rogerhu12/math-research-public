"""Compute the signed Cartesian spatial two-jet on the inner circle of R232 and audit independent angular/radial refinement."""
import argparse,hashlib,json,math
from pathlib import Path
import numpy as np

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def dot(a,b):return np.einsum('...i,...i->...',a,b)
def times(a,x):return np.asarray(a)[...,None]*x

def solve(raw,geo,M,N,steps,order,capture=None):
    assert N>2*(max(raw['even'])+M) and order+M<N//2
    psi=np.arange(N)*2*np.pi/N;freq=np.fft.rfftfreq(N,1/N);R,W=map(float.fromhex,(raw['R_hex'],raw['W_hex']))
    def d(x):return np.fft.irfft((1j*freq)*np.fft.rfft(x),n=N)
    def cut(x):
        a=np.fft.rfft(x);a[M+1:]=0;return np.fft.irfft(a,n=N)
    def gamma(n):
        out=[]
        for q,v in enumerate(('x_odd_cos_hex','y_odd_sin_hex','z_even_cos_hex')):
            ks=np.array(raw['odd'] if q<2 else raw['even']);c=np.array([float.fromhex(z) for z in raw[v]])
            z=np.zeros(N//2+1,complex);z[ks]=(.5 if q!=1 else -.5j)*c*(1j*ks)**n
            if q==2 and n==0:z[0]=float.fromhex(raw['z_mean_hex'])
            out.append(N*np.fft.irfft(z,n=N))
        return np.stack(out,axis=-1)
    G,D1,D2,D3=[gamma(j) for j in range(4)];P=dot(D1,D1);speed=np.sqrt(P);mu=np.mean(speed);c=mu/speed
    H0=np.cross(D1,D2);H=dot(H0,H0);J=dot(H0,D3);Pd=2*dot(D1,D2);Hd=2*dot(H0,np.cross(D1,D3));A=3*Pd*H-P*Hd
    ER=1+W*W;Q=ER*mu**2*H-P**3;assert np.min(Q)>0;f=.5*np.log(256*Q/(ER*P**3));v=ER*mu*P**1.5/H*(J/np.sqrt(Q)-A/(2*Q))
    T=D1/speed[:,None];B=H0/np.sqrt(H)[:,None];nf=np.cross(B,T);kap=np.sqrt(H)/P**1.5;aa=-1/(mu*kap);bb=-np.sqrt(ER-aa*aa)
    S=(times(aa,nf)+times(bb,B))/np.sqrt(ER);nu=np.cross(S,T);ctr=np.array([0.,0.,float.fromhex(raw['z_mean_hex'])]);X=ctr+(R/mu)*(G-ctr)
    rate=speed/mu-1;h=np.fft.rfft(rate);h[0]=0;h[1:]/=(1j*freq[1:]);qangle=np.fft.irfft(h,n=N);qangle-=qangle[0];theta=psi+qangle
    wins=np.array([[50,250],[100,280],[100,280],[18,100],[150,285],[200,285],[30,160],[65,220],[45,120],[120,200],[200,250],[30,70],[240,285]])*.001;cc=np.array([float.fromhex(s) for s in geo['coefficients_hex']]);k=15*W/(8*R)
    def metric(r):
        z=r/R;w0=k*r*(1-2*z*z/3+z**4/5);wp0=k*(1-z*z)**2;ix=(wins[:,0]<r)&(r<wins[:,1]);w=w0;wp=wp0
        for j in np.flatnonzero(ix):
            a,b=wins[j];t=(r-a)/(b-a);g=t*(1-t);b0=64*g**3;b1=192*g**2*(1-2*t)/(b-a)
            if j==1:w-=cc[j]*w0*b0;wp-=cc[j]*(wp0*b0+w0*b1)
            else:w+=cc[j]*b0;wp+=cc[j]*b1
        E=1+w*w;return E,r*w*wp/E,w*wp
    def dynam(r,Z):
        f0,v0=Z[:2];X,S,T,nu=Z[2:].reshape(4,3,N).transpose(0,2,1);E,q,_=metric(r);n=-np.exp(f0)/16;m=n*v0;k0=q/n**2;ell=(v0*v0+k0)/E
        df=d(f0);dv=d(v0);fx=cut(c*(v0*df+dv)+ell);vx=cut(c*(v0*dv-k0*df)+(q-1)*v0-v0*ell)
        l=(m*m+q)/(n*np.sqrt(E));sp=[times(r*np.sqrt(E),S),times(l,nu),times(m,nu),-times(l,S)-times(m,T)]
        return np.vstack([fx,vx,np.stack(sp).transpose(0,2,1).reshape(12,N)])/r
    Z=np.vstack([cut(f),cut(v),np.stack([X,S,T,nu]).transpose(0,2,1).reshape(12,N)])
    def material(r,Z):
        E,q,wwp=metric(r);f,v=Z[:2];X,S,T,nu=Z[2:].reshape(4,3,N).transpose(0,2,1);n=-np.exp(f)/16;m=n*v
        jets=np.stack([X,np.sqrt(E)*S,r*T,wwp/np.sqrt(E)*S+times((m*m+q)/(r*n),nu),T+times(m,nu),-r/np.sqrt(E)*S+times(r*n,nu)])
        dtheta=lambda x:np.stack([c*d(x[:,j]) for j in range(3)],axis=1)
        D=[float(np.max(np.linalg.norm(dtheta(jets[i])-jets[j],axis=1))) for i,j in [(0,2),(1,4),(2,5)]]
        kf=np.arange(order+1);arg=order*np.max(abs(qangle));assert arg<.001
        # The material angle is psi+qangle. Use a raw FFT per power to avoid subtracting large nearly equal modes at high k.
        weighted=jets*(speed/mu)[None,:,None];coef=0
        for j in range(5):coef=coef+(np.fft.rfft(weighted*qangle[None,:,None]**j,axis=1)[:,:order+1,:]/N)*((-1j*kf)**j/math.factorial(j))[None,:,None]
        return coef,jets,D,weighted,arg
    if capture is not None:
        capture(R,material(R,Z)[0]); rev=sorted((c for c in capture.knots if c!=R),reverse=True); ip=0
    for l,r in [(R,.285),(.285,.280)]:
        nstep=max(1,math.ceil(steps*(l-r)/(R-.280)-1e-10));rk=np.linspace(l,r,nstep+1)
        for s0,s1 in zip(rk,rk[1:]):
            dr=s1-s0;p1=dynam(s0,Z);p2=dynam(s0+dr/2,Z+dr*p1/2);p3=dynam(s0+dr/2,Z+dr*p2/2);p4=dynam(s1,Z+dr*p3);Z+=dr*(p1+2*p2+2*p3+p4)/6
            if capture is not None and ip<len(rev) and abs(s1-rev[ip])<2e-14:
                capture(s1,material(s1,Z)[0]);ip+=1
    if capture is not None:assert ip==len(rev)
    r=.280
    coef,jets,D,weighted,arg=material(r,Z);X,S,T,nu=Z[2:].reshape(4,3,N).transpose(0,2,1)
    frame=np.stack([S,T,nu]);Gram=np.einsum('iaj,kaj->aik',frame,frame)-np.eye(3)
    return coef,dict(angle_nodes=N,shape_modes=M,radial_steps=steps,frame_orthogonality=float(np.max(abs(Gram))),angular_Cartesian_identities=D,spatial_height_at_axis=float(X[0,2]),minimum_normal_z=float(nu[:,2].min()),mean_speed=float(mu),angular_pushforward_series_bound=float(math.exp(arg)*arg**5/math.factorial(5)*np.max(np.abs(weighted))))

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--raw',type=Path,required=True);p.add_argument('--geometry',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--levels',default='64:768:48,96:1024:96,144:1536:192,192:2048:384');p.add_argument('--output-modes',type=int,default=175);a=p.parse_args()
    assert sha(a.raw)=='9ce5681d70b3c0758a3eaaebdb6ca008077865b5e8237abbb27d4fdf7ec6e2f7' and sha(a.geometry)=='acbedf776090ca76109668a375cbb2d76dbae1fe3966e05c2ed452e8eb97b9f5'
    raw,geo=map(read,(a.raw,a.geometry));prior=None;rows=[]
    for level in a.levels.split(','):
        M,N,T=map(int,level.split(':'));c,record=solve(raw,geo,M,N,T,a.output_modes)
        if prior is not None:
            delta=c-prior;record['previous_projected_sup_l1']=[float(np.sum(abs(v[0]))+2*np.sum(abs(v[1:]))) for v in delta]
        rows.append(record);prior=c;print(record,flush=True)
    a.out.parent.mkdir(exist_ok=True,parents=True);arr=a.out.with_suffix('.npz');np.savez_compressed(arr,raw=sha(a.raw),geometry=sha(a.geometry),radius=.280,coefficients=c,jet_order=['X','Xr','Xtheta','Xrr','Xrtheta','Xthetatheta'])
    result=dict(source=sha(Path(__file__)),raw=sha(a.raw),geometry=sha(a.geometry),arrays=sha(arr),levels=rows,frequency_cutoff=a.output_modes,scope='Numerical signed physical-angle jets compared under three independent discretizations; R232 establishes the exact analytic solution. No certified coefficient truncation error is asserted.')
    a.out.write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()
