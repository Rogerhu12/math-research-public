"""Refine actual frozen W=0.10,0.20,0.32,0.44 descendants on a single
binary64 meridian each; reconstruct Cartesian fields. No original solve replay."""
import os,hashlib,zipfile,json,pathlib
import numpy as np
from scipy.linalg import solve
from scipy.spatial.distance import pdist
from scipy.fft import fft,ifft,fftfreq,dct
word=int(os.environ['FIXED_WORD'])
frozen=pathlib.Path('frozen.zip').read_bytes()
assert len(frozen)==349628 and hashlib.sha256(frozen).hexdigest()=='5138986c1c1de3a6d0c5161ac15c460f5c46419d9ffb0335611487251f4246e5'
with zipfile.ZipFile('frozen.zip') as z:
    for name in ['states.npz','source.py','record.json']:
        nn,=[j for j in z.namelist() if pathlib.Path(j).name==name]
        pathlib.Path('p_'+name).write_bytes(z.read(nn))
p=pathlib.Path('p_source.py').read_bytes()
assert hashlib.sha256(p).hexdigest()=='c095f4c30e96b69710bb1216dc7b8ec49481f0f4ed796317228e59dd9490361b'
p=p.decode()
ns={}
os.environ['CAP_WORD']='5'
exec(p[:p.index('def shoot')]+p[p.index('class Grid'):p.index('allrows=')],ns)
Grid,coeff,H,b,d=(ns[n] for n in ['Grid','coeff','H','b','d'])
W0=[.10,.20,.32,.44][word]
rows=[z for z in json.loads(pathlib.Path('p_record.json').read_text())['rows'] if z['N']==50]
i,=[i for i,r in enumerate(rows) if r['ok'] and r['W']==W0]
prev=np.load('p_states.npz')['u0_14_%d'%i]
a0=prev[-1];g0=Grid(50,14)
print('FIXED INPUT',word,W0,a0,float(a0).hex(),H,b,d)
def step(g,v,W):
    for it in range(14):
        f,A=g.fun(v,W,True)
        e=max(abs(f))
        if e<1.5e-12:return v,W,it,e,True
        A[:,-1]=g.fun(v.astype(complex),W+1j*1.e-20).imag*1.e20
        dv=solve(A,-f,check_finite=False,overwrite_a=True)
        dw=dv[-1];dv[-1]=0.
        for ix in range(10):
            sc=2.**-ix
            tryv=v+sc*dv;tryW=W+sc*dw
            if abs(tryW-W0)<.03 and max(abs(g.fun(tryv,tryW)))<e:
                v,W=tryv,tryW;break
        else:break
    return v,W,it,max(abs(g.fun(v,W))),False
def cv(g,v,W):
    c=dct(g.full(v,W),type=1,axis=0)/g.N
    c[[0,-1]]*=.5
    return c
def transfer(g,v,W,gg):
    y=np.polynomial.chebyshev.chebval(1-2*gg.x,cv(g,v,W)).T
    yy=np.zeros(gg.free.shape);yy[:,:g.J+1]=y[:,:g.J+1]
    yy[:,gg.J+1:gg.J+1+g.J]=y[:,g.J+1:]
    return gg.vec(yy,a0)
def audit(g,v,W,Nu,Q):
    from scipy.integrate import solve_ivp
    c=cv(g,v,W)
    t=np.arange(Nu+1)*np.pi/Nu
    u=(1-np.cos(t))*np.pi/4
    q=np.arange(Q)*2*np.pi/Q
    C=np.cos(np.outer(g.k,q));S=np.sin(np.outer(g.k[1:],q))
    J=g.J
    def rhs(t,y):
        x=np.cos(t)
        z=np.polynomial.chebyshev.chebval(1-2*x,c)
        n=z[:J+1]@C;m=z[J+1:]@S
        B,cs,la,chi=coeff(x,a0)
        l=(la+m*m)/n
        U=1+x*x*(a0+x*x*(b+d*x*x))
        ds=H/(U*chi)
        E,T,R,P=y.reshape(4,3,Q)
        return np.stack([H/U*l*R,H/U*m*R,-H/U*(l*E+m*T),ds*E]).ravel()
    y=np.zeros((4,3,Q))
    y[0,0]=y[1,1]=np.cos(q)
    y[0,1]=np.sin(q);y[1,0]=-y[0,1]
    y[2,2]=-1
    u[-1]=np.pi/2
    s=solve_ivp(rhs,[0.,np.pi/2],y.ravel(),method='DOP853',rtol=3.e-14,atol=1.e-15,t_eval=u,max_step=.014)
    assert s.success
    Z=s.y.T.reshape(Nu+1,4,3,Q);P=Z[:,3];E=Z[:,0];T=Z[:,1]
    offZ=np.max(abs(P[-1,2]-np.mean(P[-1,2])));offE=np.max(abs(E[-1,:2]))
    x=np.cos(u);v1=np.sin(u)
    U=1+x*x*(a0+x*x*(b+d*x*x))
    Up=x*(2*a0+x*x*(4*b+6*d*x*x))
    ds=np.hypot(H*v1,v1*v1*Up-x*U)
    r=v1*U
    # Differentiate positions only. Scale radial error at the two
    # endpoints separately. No differentiation of the propagated frame.
    w=(-1.)**np.arange(Nu+1);w[[0,-1]]*=.5
    D=w[None,:]/w[:,None]/(u[:,None]-u[None,:]+np.eye(Nu+1))
    D-=np.diag(D.sum(1))
    du=np.einsum('ij,jak->iak',D,P)/ds[:,None,None]
    dq=ifft(1j*fftfreq(Q,d=1/Q)*fft(P,axis=2),axis=2).real
    dq[1:]/=r[1:,None,None]
    # Pole angular unit vector from meridian derivative along the
    # corresponding perpendicular ray.
    dq[0]=np.roll(du[0],-Q//4,axis=-1)
    gram=np.stack([(du**2).sum(1)-1,(du*dq).sum(1),(dq**2).sum(1)-1])
    errors=np.max(np.abs(gram),axis=(1,2))
    # Doubled, centrally symmetric position diagnostic before seam correction.
    # Frame normal points inward here.
    P=P.copy();P[:,2]-=P[-1,2].mean()
    D0=2*np.max(np.linalg.norm(P,axis=1))
    support=np.min(-(Z[:,2]*P).sum(1))
    gap=np.max(np.abs(np.linalg.norm(P[-1],axis=0)-np.roll(np.linalg.norm(P[-1],axis=0),Q//4)))
    return dict(u=Nu,q=Q,gram=errors.tolist(),interior=float(abs(gram[:,1:-1]).max()),
                radius_floor=support,D=D0,gap=gap,ratio=gap/D0,flatZ=offZ,flatE=offE),P
out=[];fields={}
W=W0
for N,J,Nu,Q in [(50,14,84,160),(62,22,112,224),(74,30,144,288),(86,38,170,368)]:
    g=Grid(N,J)
    if J>14:
        pred=transfer(g0,prev,W,g)
        v,W,it,e,ok=step(g,pred,W)
    else:
        v=prev;it=0;e=max(abs(g.fun(v,W)));ok=True
    assert v[-1]==a0
    row=dict(W=W,J=J,N=N,steps=it,error=e,ok=ok,**g.audit(v,W))
    cart,P=audit(g,v,W,Nu,Q)
    row.update(cart)
    fields['v%d'%J]=v
    fields['P%d'%J]=P
    print('CARTESIAN',json.dumps(row));out.append(row)
    if not ok:break
    prev=v;g0=g
np.savez_compressed('fixed.npz',**fields)
pathlib.Path('metric.json').write_text(json.dumps(out))
for name in ['metric.json','fixed.npz']:
    data=pathlib.Path(name).read_bytes();print('OUTPUT HASH',name,len(data),hashlib.sha256(data).hexdigest())
