"""Full nonround central connector with exact material arclength on every ring."""
import json,time
from pathlib import Path
import numpy as np
from scipy.optimize import minimize
from scipy.spatial import cKDTree
import belts as b
import forearms as f

C=f.C
def wave(v):
    x=np.pi*v;sn=np.sin(x);cs=np.cos(x);k=np.pi/C
    a=sn**3;ap=3*sn**2*cs*k;app=(6*sn*cs**2-3*sn**3)*k*k
    return ((a,ap,app),(a*cs,ap*cs-a*sn*k,app*cs-2*ap*sn*k-a*cs*k*k))

def cache(p,v):
    B,Bs,Bss=b.profile(p,np.asarray(v));return B,Bs,Bss

def ring(t,s,u,pars,profile,shape):
    # Degrees of freedom in the genuine reference, the terminal world shape, and the common periodic chart.
    p,a,e,phase=shape
    delta,ori,sw,turn,differ,x0,x1,m1,m2,roll,yaw=pars
    v=(s+C/2)/C;B,Bs,Bss=profile;R=1+B
    waves=wave(v);(a0,a0s,a0ss),(a1,a1s,a1ss)=waves
    z=(1-t)*x0+t*x1
    X=s+z*a0;Xs=1+z*a0s;Xss=z*a0ss
    ch,chp,chpp=f.twist(s)
    vv=u+t*(delta+(f.ANG-2*delta)*ch+m1*a0+m2*a1)
    vs=t*((f.ANG-2*delta)*chp+m1*a0s+m2*a1s)
    vss=t*((f.ANG-2*delta)*chpp+m1*a0ss+m2*a1ss)
    # The two harmonic orientations can rotate differently; their axial winding is an actual spatial field.
    def co(n,mag,theta,rate):
        exp=mag*np.exp(-1j*n*theta)
        return exp*B,exp*(Bs-1j*n*rate*B),exp*(Bss-2j*n*rate*Bs-(n*rate)**2*B)
    psi=ori+sw*(v-.5)+t*(turn+differ*(v-.5))
    rate=(sw+t*differ)/C
    c1,c1s,c1ss=co(1,a,psi+phase,rate);c2,c2s,c2ss=co(2,e,psi,rate)
    d=c2/R;ds=c2s/R-c2*Bs/R**2;dss=c2ss/R-2*c2s*Bs/R**2+c2*(2*Bs**2/R**3-Bss/R**2)
    th=vv.copy()
    for it in range(5):
        T=np.exp(2j*th);th-=(th-1.5*(d*T).imag-vv)/(1-3*(d*T).real)
    E=np.exp(1j*th);T=E**2
    h=R+(c1*E+c2*T).real;ht=(1j*c1*E+2j*c2*T).real
    hs=Bs+(c1s*E+c2s*T).real;hst=(1j*c1s*E+2j*c2s*T).real
    hss=Bss+(c1ss*E+c2ss*T).real;hsst=(1j*c1ss*E+2j*c2ss*T).real
    rho=R-3*(c2*T).real;rhos=Bs-3*(c2s*T).real;rhot=6*(c2*T).imag
    lt=rho/R;lst=-3*(ds*T).real;ltt=6*(d*T).imag
    au=1/lt;ass=(vs+1.5*(ds*T).imag)/lt
    auu=-ltt*au*au/lt;asu=-(lst*au+ltt*ass*au)/lt
    ass2=(vss+1.5*(dss*T).imag-2*lst*ass-ltt*ass**2)/lt
    # Every material hoop lies in its own moving plane. Rz(alpha) Ry(beta) preserves
    # its true arclength and gives the axial world coordinate a genuine u dependence.
    al=(.16+.09*t)*a0+(2*t-1)*roll*a1;als=(.16+.09*t)*a0s+(2*t-1)*roll*a1s
    alss=(.16+.09*t)*a0ss+(2*t-1)*roll*a1ss
    be=t*yaw*a0+.11*a1;bes=t*yaw*a0s+.11*a1s;bess=t*yaw*a0ss+.11*a1ss
    ca,sa,cb,sb=np.cos(al),np.sin(al),np.cos(be),np.sin(be)
    def vec(x,y,z):return np.stack(np.broadcast_arrays(x,y,z),-1)
    def sc(x,Y):return x[...,None]*Y
    def dot(A,B):return np.sum(A*B,axis=-1)
    ux=vec(ca*cb,-sa,ca*sb);n=vec(0.,E.real,E.imag);eu=vec(0.,-E.imag,E.real)
    omega=vec(-sb*als,bes,cb*als)
    om1=vec(-cb*bes*als-sb*alss,bess,-sb*bes*als+cb*alss)
    Z=sc(h,n)+sc(ht,eu);Zs=sc(hs,n)+sc(hst,eu);Zss=sc(hss,n)+sc(hsst,eu)
    wu=sc(rho,eu);oss=np.cross(omega,Z);raw=sc(Xs,ux)+Zs+oss
    qss=sc(Xss,ux)+Zss+2*np.cross(omega,Zs)+np.cross(om1,Z)+np.cross(omega,oss)
    qsu=sc(rhos,eu)+np.cross(omega,wu);quu=sc(rhot,eu)-sc(rho,n)
    ax=dot(raw,eu);Wn=np.cross(eu,raw);w=np.linalg.norm(Wn,axis=-1);Wn/=w[...,None]
    shear=ax+rho*ass
    ii0=-dot(Wn,qss);ii1=-dot(Wn,qsu)/rho;E2=-dot(Wn,quu)/rho**2
    F2=(ii1-ax*E2)/w;G2=(ii0-2*ax*ii1+ax**2*E2)/w**2
    kd=np.hypot(E2-G2,2*F2)
    return locals()

def sample(q):
    def rotate(A):
        y=A[...,1];x=q['cb']*A[...,0]+q['sb']*A[...,2]
        z=-q['sb']*A[...,0]+q['cb']*A[...,2]
        return np.stack([q['ca']*x-q['sa']*y,q['sa']*x+q['ca']*y,z],axis=-1)
    su=q['ass'][...,None];uu=q['au'][...,None];Q=q['wu'];D=q['quu'];B=q['qsu']
    X=rotate(q['Z']);X[...,0]+=q['X']
    W=np.stack([X,rotate(q['raw']+su*Q),rotate(uu*Q),rotate(q['qss']+2*su*B+su**2*D+q['ass2'][...,None]*Q),
                rotate(uu*B+su*uu*D+q['asu'][...,None]*Q),rotate(uu**2*D+q['auu'][...,None]*Q)],axis=-2)
    return W,rotate(q['Wn'])

def native(t,s,u,pars,shape):
    s,u=np.broadcast_arrays(s,u);grid=s.shape;s=s.ravel();u=u.ravel()
    W,N,_=f.native(t,s,u-np.sign(s)*t*(pars[0]-f.DEL));J=np.abs(s)<=C/2
    if np.any(J):W[J],N[J]=sample(ring(t,s[J],u[J],pars,cache(shape[0],(s[J]+C/2)/C),shape))
    return W.reshape(grid+(6,3)),N.reshape(grid+(3,))

def peak(ring_data):
    a,b0=ring_data[0],ring_data[-1];k=(a['shear']+b0['shear'])/2
    d=(a['w']**2+b0['w']**2)/2+(a['shear']-b0['shear'])**2/4
    out=[]
    for q in ring_data:
        off=(q['shear']-k)/np.sqrt(d);j=(q['w']**2/d+off**2-1)
        out.append(np.max((abs(j)+np.hypot(j,2*off))/2))
    return max(out)
def scores(pars,shape,s,u,prof,times):
    rr=[ring(t,s,u,pars,prof,shape) for t in times]
    err=max(peak(rr),np.tanh(2*np.arcsinh(np.sin(abs(pars[0])/2)/np.sqrt(3))))
    k=max(float(np.max((abs(q['E2']+q['G2'])+q['kd'])/2)) for q in rr)
    rank=min(np.min(q['Xs']) for q in rr)
    return float(err),float(k),float(rank)

def optimize():
    ss,uu=np.meshgrid(np.unique(np.r_[np.linspace(-C/2,C/2,24),-C/2+f.TW,C/2-f.TW]),(np.arange(23)+.173)*2*np.pi/23,indexing='ij')
    # The three truly different collars all have a nonzero centroid displacement and a nonzero oval component.
    shapes=[(.44,.52,.044,0.),(.52,.29,.063,np.pi/2),(.59,.18,.066,np.pi/3)]
    bounds=[(.10,.24),(-3.15,3.15),(-3,3),(-1.85,1.85),(-2.5,2.5),(-.35,.35),(-.35,.35),(-.14,.14),(-.16,.16),(.16,.48),(.14,.53)]
    out=[]
    for j,shape in enumerate(shapes):
        prof=cache(shape[0],(ss+C/2)/C);its=0
        def fun(p):
            nonlocal its
            its+=1;err,k,rank=scores(p,shape,ss,uu,prof,(0,.5,1))
            return err+2*max(0,k-1.0000)+max(0,.5-rank)
        init=np.array([.163,.25,-.5,.45,-.3,-.09,.08,0.,.04,.22,.23]);base=fun(init)
        sol=minimize(fun,init,method='Powell',bounds=bounds,options={'maxiter':12,'maxfev':890,'xtol':.0007,'ftol':1e-5})
        rr=list(scores(sol.x,shape,ss,uu,prof,(0,.25,.5,.75,1)));out.append(dict(shape=list(shape),parameters=sol.x.tolist(),initial_value=base,fit=rr,evaluations=its))
        print('MATERIAL_PERIMETER_TRUE_PHYSICAL_TRIAL',j,base,rr,sol.x.tolist(),its,flush=True)
    return out

def passage(t,p,shape):
    x,wt,_=b.quadrature(14);s=C*(x-.5);bc=cache(shape[0],x)
    modes=np.arange(1,6);basis=np.sin(np.pi*x[:,None]*modes);dbasis=np.pi*modes*np.cos(np.pi*x[:,None]*modes)/C
    initial=-t*p[0];turn=f.INITIAL+2*t*p[0]
    def val(c):
        v=initial+turn*x+basis@c;q=ring(t,s,v,p,bc,shape)
        return float(wt@np.hypot(q['w'],q['shear']+q['R']*(turn/C+dbasis@c)))
    sol=minimize(val,np.zeros(5),method='BFGS',tol=1e-9)
    ss,uu=np.meshgrid(s,2*np.pi*(np.arange(120)+.314)/120,indexing='ij');pr=cache(shape[0],(ss+C/2)/C)
    q=ring(t,ss,uu,p,pr,shape);w=q['w']*q['R'];det=q['E2']*q['G2']-q['F2']**2
    return dict(t=float(t),material_span=turn,central_path_trial=val(sol.x),path_coefficients=sol.x.tolist(),
                sampled_axial_projection_price=float(wt@q['w'].min(1)),area=float(2*np.pi*(wt@w.mean(1))),
                integrated_negative_curvature=float(2*np.pi*(wt@(np.maximum(0,-det)*w).mean(1))))

def full(candidate,folder):
    shape=candidate['shape'];p=candidate['parameters']
    st=np.unique(np.r_[np.linspace(-f.POLE+.01,f.POLE-.01,172),np.linspace(-C/2,C/2,91),
        [-C/2+C*z for z in b.BR],
        [sg*(C/2+j*f.EL/3) for sg in (-1,1) for j in range(5)],
        [sg*(C/2+f.BEND-j*f.EL/3) for sg in (-1,1) for j in range(5)]])
    u=2*np.pi*(np.arange(111)+.47)/111;ss,uu=np.meshgrid(st,u,indexing='ij');tvals=np.linspace(0,1,17)
    data=[];normal=[];rows=[]
    for t in tvals:
        W,N=native(t,ss,uu,p,shape);data.append(W);normal.append(N)
    W=np.asarray(data);N=np.asarray(normal);T=W[...,1:3,:];gram=T@T.swapaxes(-1,-2);g=(gram[0]+gram[-1])/2;L=np.linalg.inv(np.linalg.cholesky(g))
    ee=np.linalg.eigvalsh(L[None]@gram@L.swapaxes(-1,-2)[None]);rc=.9978
    for j,t in enumerate(tvals):
        n=N[j].reshape(-1,3);x=W[j,...,0,:].reshape(-1,3)
        II=-np.einsum('...j,...kj->...k',N[j],W[j,...,3:,:]);ii=np.stack([II[...,0],II[...,1],II[...,1],II[...,2]],-1).reshape(g.shape)
        Ks=np.linalg.eigvals(np.linalg.solve(gram[j],ii)).real
        pp=np.stack([f.polar(t,sg,np.zeros((1,2)))[0][0,0] for sg in (-1,1)])
        nd=np.stack([f.polar(t,sg,np.zeros((1,2)))[1][0] for sg in (-1,1)])
        x=np.vstack([x,pp]);n=np.vstack([n,nd]);tree=cKDTree(x)
        gaps=[float(tree.query(x+sig*rc*n)[0].min()-rc) for sig in (-1,1)]
        gaps.append(float(cKDTree(x-rc*n).query(x+rc*n)[0].min()-2*rc))
        rows.append(dict(t=float(t),minimum_eigen=float(ee[j].min()),maximum_eigen=float(ee[j].max()),max_error=float(abs(ee[j]-1).max()),
                    curvature=[float(Ks.min()),float(Ks.max())],ball_clearance=gaps,radius=rc,diameter=b.far(x) if j in (0,16) else None,pole_chord=float(np.linalg.norm(pp[0]-pp[1]))))
    sf=np.array([-1.59,-.91,-.33,.13,.42,1.21,1.61]);uf=np.array([.11,.43,.91,1.48,2.78,4.26,5.91]);ds=1.4e-5
    fd=[]
    for t in (.09,.49,.91):
        w=native(t,sf,uf,p,shape)[0]
        for a,ij in ((0,[(0,1),(1,3),(2,4)]),(1,[(0,2),(1,4),(2,5)])):
            wp=native(t,sf+ds*(a==0),uf+ds*(a==1),p,shape)[0];wm=native(t,sf-ds*(a==0),uf-ds*(a==1),p,shape)[0]
            fd.extend([np.max(abs((wp[:,i]-wm[:,i])/(2*ds)-w[:,j])) for i,j in ij])
    cs=np.abs(st)<=C/2;B=cache(shape[0],(st[cs]+C/2)/C)[0];ang=np.max(abs(gram[:,:, :,1,1][:,cs]-(1+B[None,:,None])**2))
    assert ang<2e-12 and max(fd)<1e-7,(ang,fd)
    np.savez_compressed(folder/'whole-latitude-registered-displaced-sleeve-closed-sphere.npz',s=st,u=u[::3],t=tvals[::2],six=W[::2,: ,::3],outward=N[::2,:,::3],comparison_metric=g[:,::3],parameters=p,shape=shape)
    return dict(rows=rows,nonparallel_reason='The material hoop planes are Rz(alpha)Ry(beta) of a fixed normal plane, with actual axial u dependence and exact curvature/Jacobian evaluation.',independent_cartesian_jet_error=float(max(fd)),all_latitude_component_error=float(ang),
                peak=float(abs(ee-1).max()),all_curvature=[min(r['curvature'][0] for r in rows),max(r['curvature'][1] for r in rows)],
                passages=[passage(t,p,shape) for t in (0.,.5,1.)],signed_minimum_ball=float(min(min(r['ball_clearance']) for r in rows)))
def main():
    toc=time.monotonic();out=Path('result');out.mkdir(exist_ok=True);cc=optimize()
    # The common score compares independent full physical inputs, retaining geometric first and second derivatives.
    best=min(cc,key=lambda q:q['fit'][0]+2*max(0,q['fit'][1]-1));detail=full(best,out)
    rec=dict(candidates=cc,chosen=best,whole=detail,runtime=time.monotonic()-toc)
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('EXACT_LATITUDE_WHOLE_CLOSED_COST',json.dumps(rec),flush=True)
if __name__=='__main__':main()
