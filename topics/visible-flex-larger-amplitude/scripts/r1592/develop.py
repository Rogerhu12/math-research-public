"""Cartesian development of finite controls; no nonlinear fit."""
import io,os,numpy as np,json,hashlib,pathlib,zipfile
from scipy.integrate import solve_ivp
from scipy.fft import fft,ifft,fftfreq,dct
inputs=[[16407453319,3914111,"5d958f0bf2d350fd65ec402e6cd571f10f2f90b805c382031dddbe775f273ef9"],[16407842733,5861081,"5ce468053d665c4e51787698fe97d834aa6b0b5d3ad562007bab8dee57e06939"],[16408318674,5688696,"5ecfb508270c822687939211afc5c5e791dc607ee13247748bedb69b52b0674b"],[16406907862,4450182,"81c299ea7e2ce94564fcc558ae4bac83ae8deaf418177ba837d3d4ba938f322e"],[16408062368,6174791,"b7750e2d53445c398b06c1c0aeb2b6cd3bb0496ba0b96d1725992e7b458e1d39"],[16408024728,7920055,"a113f07c2bed05321c74d27de0ee68319eae53ccff8a5d1929bfc3dea50349cd"]]
ind=int(os.environ['PHYSICAL_GEODESICS'])
raw=pathlib.Path('finite.zip').read_bytes()
ar,size,digest=inputs[ind]
assert len(raw)==size and hashlib.sha256(raw).hexdigest()==digest
with zipfile.ZipFile(io.BytesIO(raw)) as z:
    for name in ['design.npz','design.json','parent.zip','source.py']:
        which,=[k for k in z.namelist() if k.split('/')[-1]==name]
        pathlib.Path('method.py' if name=='source.py' else name).write_bytes(z.read(which))
os.environ['METRIC_DESIGN']=str(ind)
source=pathlib.Path('method.py').read_text()
exec(source[:source.index('def run():')])
saved=np.load('design.npz')
options=json.loads(pathlib.Path('design.json').read_text())
def develop(g,x,Q,nstep):
    v,W,R=split(x)
    U=g.full(v[:-1],W);J=g.J
    d=charts.geom(v[-2],True)
    idx=np.cumsum([0]+charts.ns)
    q=2*np.pi*np.arange(Q)/Q
    k=g.k[1:,None]
    y0=np.zeros((4,3,Q))
    y0[0,0]=y0[1,1]=np.cos(q);y0[0,1]=np.sin(q);y0[1,0]=-y0[0,1]
    y0[2,2]=-1
    Z0=y0.ravel();maxE=np.zeros(3);curv=0;sup=1.e6
    stack=[];angle=0.;comparison=0.
    for i in range(K,-1,-1):
        n=charts.ns[i];u=U[idx[i]:idx[i+1]+1]
        if i==K:
            # Model geometry uses the regular square-root cap variable.
            d0=d[-1][0];g0=1/d0[4];gp0=g0*L*d0[1]/d0[3]
            def geo(t):
                tau=1-t;P=g0+gp0/b;M=g0-gp0/b
                G=(P+M*tau**2)*.5;T=(P-M*tau**2)*.5
                V=np.sqrt(tau*tau+(b*T/L)**2);chi=G/V
                return tau/G,L*V/(b*G*G),chi,(b*chi/L)**2
        else:
            # Interpolate g and g' rather than square roots.
            B,c,la,ch,r,z=d[i].T
            gg=1/r;gp=L*c*gg/ch
            cv=dct(np.c_[gg,gp],type=1,axis=0)/n;cv[[0,-1]]*=.5
            P=base.copy();P[ctrl0]+=v[-2];P[ctrl1]+=v[-1]
            qa,qb=np.r_[P[2:],-b*b][i:i+2]
            def geo(t):
                g0,gp0=np.polynomial.chebyshev.chebval(1-2*t,cv)
                chi=g0/np.sqrt(1+(gp0/L)**2)
                q0=qa+(qb-qa)*t*t*(3-2*t)
                return 1/g0,L/(K*g0*chi),chi,-q0*(chi/L)**2
        cc=dct(u,type=1,axis=0)/n;cc[[0,-1]]*=.5
        def rhs(t,Y):
            nonlocal angle
            z=np.polynomial.chebyshev.chebval(1-2*(t if i<K else 1-(1-t)**2),cc)
            pp=z[1:J+1];b0=z[0]
            th=q.copy()
            for _ in range(24):
                p=b0+pp@np.cos(k*th);sn=np.sin(k*th)
                F=b0*(th-q)+(pp/g.k[1:])@sn
                if np.max(abs(F))<5.e-15:break
                th-=np.clip(F/p,-.35,.35)
            angle=max(angle,np.max(abs(F)))
            y=z[J+1:]@sn
            r,ds,chi,ll=geo(t)
            a=ll*p+y*y/p;m=y/p
            E,T,N,X=Y.reshape(4,3,Q)
            return -ds*np.stack([chi*a*N,chi*m*N,-chi*(a*E+m*T),E]).ravel()
        grid=np.linspace(1.,0.,nstep+1)
        sol=solve_ivp(rhs,[1.,0.],Z0,method='DOP853',t_eval=grid,rtol=9.e-13,atol=3.e-14,max_step=.03125)
        assert sol.success
        F=sol.y.T.reshape(nstep+1,4,3,Q);Z0=sol.y[:,-1]
        stack.extend(F[:])
        pp=F[:,3]
        qq=ifft(1j*fftfreq(Q,d=1/Q)*fft(pp,axis=2),axis=2).real
        for h,t in enumerate(grid):
            r,ds,chi,la=geo(t)
            du=F[h,0]
            dq=qq[h]/r if r>1.e-12 else np.roll(du,-Q//4,axis=-1)
            maxE=np.maximum(maxE,[np.max(abs((du**2).sum(0)-1)),np.max(abs((du*dq).sum(0))),np.max(abs((dq**2).sum(0)-1))])
            comparison=max(comparison,np.max(abs(dq-F[h,1])))
    Z=np.stack(stack)
    P=Z[:,3]
    P[:,2]-=P[-1,2].mean()
    P1=np.roll(P,-Q//4,axis=-1)
    rot=np.stack([-P[:,1],P[:,0],P[:,2]],axis=1)
    dist=np.linalg.norm(P1-rot,axis=1)
    sup=-(Z[:,2]*P).sum(1)
    diam=2*np.linalg.norm(P,axis=1).max()
    held=g.audit(v[:-1],W)
    C=held['C']
    return dict(gram=maxE.tolist(),diam=diam,discrep=dist.max(),compensated=dist.max()/diam,
        axisgap=held['gap']/diam,angle=angle,seam=max(abs(P[-1,2]).max(),abs(Z[-1,0,:2]).max()),
        sup=sup.min(),C=C,CD=C*diam,integrability=comparison,off=held['E'])
output=[]
for n,J,ne,Q,S in [(6,8,19,160,12),(8,12,27,224,16),(10,17,35,320,20)]:
    prepare([n]*K+[ne])
    g=Grid(sum(charts.ns),J);g.mesh()
    last=[r for r in options if r['J']==J]
    if not last:continue
    x=saved['j%d_i%d'%(J,last[-1]['iter'])]
    z=dict(J=J,**develop(g,x,Q,S))
    print('CART',json.dumps(z),flush=True);output.append(z)
s0=json.dumps(output).encode()
pathlib.Path('full.json').write_bytes(s0)
print('DIGEST','full.json',len(s0),hashlib.sha256(s0).hexdigest())
