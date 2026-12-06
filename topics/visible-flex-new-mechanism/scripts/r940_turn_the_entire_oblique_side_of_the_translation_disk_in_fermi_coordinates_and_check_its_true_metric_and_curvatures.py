"""A finite turning shoulder on a complete curved side with one phase-independent reference metric."""
import json
import sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.optimize import brentq
from scipy.spatial import cKDTree, ConvexHull
from scipy.spatial.distance import cdist
import r940_evaluate_a_whole_flat_outer_annulus_and_four_planar_open_seats_on_a_finitely_bending_mixed_curvature_translation_disk as disk

P = np.tanh(.99*3.2)
M = 1/np.cosh(.99*3.2)
NODES, WEIGHTS = np.polynomial.legendre.leggauss(20)

def envelope():
    # Scalar inequalities on entire phase, full spatial rectangle, both turn signs.
    Q=lambda x:F(str(x))
    # 0.083 < sech(3.168) < .085 from positive cosh-series and geometric remainder.
    x=Q(3.168); terms=[F(1)]
    for j in range(1,15): terms.append(terms[-1]*x*x/((2*j-1)*2*j))
    remainder=terms[-1]*x*x/(29*30)/(1-x*x/(31*32))
    assert 1/sum(terms)<Q(.085) and 1/(sum(terms)+remainder)>Q(.083)
    # g <= .86 since g'<=1 in the first half of the .02 clip, then g'<=0.
    # tanh(.258)<.25575 via exp(.516) Taylor with geometric positive tail.
    u=Q(.516); exp_terms=[F(1)]
    for j in range(1,15):exp_terms.append(exp_terms[-1]*u/j)
    exp_hi=sum(exp_terms)+exp_terms[-1]*u/15/(1-u/16)
    q=Q(.00341); qp=Q(.004)
    assert Q(.004)/Q(.3)*(exp_hi-1)/(exp_hi+1)<q
    p=Q(.99999); b=Q(.985)
    assert p*p<1-q*q and b*b<1-2500*q*q
    amin=Q(.0016)
    assert Q(.083)/50*b>amin
    aa=Q(.085)**2*q*(qp/p)/(1-q*q)**2
    aw=aa/amin
    qww=(qp*(225+Q(.6)))/p**2+q*qp**2/p**4
    daa=Q(.085)**2*(((qp/p)**2+q*qww)/(1-q*q)**2+4*q**2*(qp/p)**2/(1-q*q)**3)
    aww=(daa+aw*aw)/amin
    k=50*qp/(b*p**3)
    k1=Q(.085)*qp/(b*p**3)
    k1w=Q(.085)*((qp*(225+Q(.6)))/(b*p**3)+q*qp**2/(b**3*p**3)+3*q*qp**2/(b*p**5))/p
    theta=Q(.8904)
    fs=Q(.779); c=Q(.628)
    assert theta-theta**3/6+theta**5/120<fs and 1-theta**2/2+theta**4/24-theta**6/720>c
    f=Q(.84)*Q(1.12)**2/2
    I=Q(1.12)*fs**2/c
    J=Q(1.12)*fs**4/c**3
    cross=aa*f*fs # monotone |F'| and nonincreasing c give 0 <= F F'-c I <= F F'.
    normal_trans=fs*aa*I+aw*f
    r=1-k1*f
    gram=cross/r+(cross**2+normal_trans**2)/r**2
    assert gram<Q('4.4e-8')
    sw=aw*fs/c+fs*k*normal_trans/r
    ww=(daa*I+aa**2*J)*fs+aww*f+k*(1+k1*f)+(k1w*f+k*aw*f)*normal_trans/r
    lower_eigen=r*r*(1-gram)
    curvature=max(Q(.84)+sw,ww+sw)/lower_eigen
    assert curvature<Q(.842)
    return {k:str(v) for k,v in dict(gram=gram,curvature=curvature,aw=aw,aww=aww,lower_metric_eigenvalue=lower_eigen).items()}

def phase(s,sign):
    v=np.clip(s/.12,0,1)
    theta=sign*.84*(.12*(v**3-v**4/2)+np.maximum(s-.12,0))
    return np.sin(theta),np.cos(theta),sign*.84*v*v*(3-2*v)

def quadrature(s,a,sign):
    F0=np.zeros_like(s); G=F0.copy(); I=F0.copy(); J=F0.copy()
    for left, width in [(0.,np.minimum(s,.12)),(.12,np.maximum(0,s-.12))]:
        h=width/2
        sites=left+h[...,None]*(1+NODES)
        fp,_,_=phase(sites,sign)
        c=np.sqrt(1-(a[...,None]*fp)**2)
        for dest,val in [(F0,fp),(G,c),(I,fp**2/c),(J,fp**4/c**3)]:
            dest+=h*np.sum(val*WEIGHTS,axis=-1)
    return F0,G,I,J

def source(y,lam):
    u,chi,t=disk.clip_parameter(y,.85)
    v=np.where(t<=.5,2*t,2*t-1)
    g2=np.sign(y)*np.where(t<=.5,-150.,50.)*(6*v*(1-v))
    g2=np.where((np.abs(y)>.85)&(np.abs(y)<.87),g2,0.)
    tan=np.tanh(.3*u)
    q=.004/.3*tan
    dy=.004*(1-tan*tan)
    qp=dy*chi
    qpp=dy*(g2-.6*tan*chi*chi)
    p=np.sqrt(1-(P*q)**2); b=np.sqrt(1-(q/lam)**2)
    qw=qp/p; qww=qpp/p**2+P**2*q*qp**2/p**4
    m=np.sqrt(lam**-2-P**2); a=M/m*b/np.sqrt(1-q*q)
    ratio=M**2*(1-lam**-2)/(lam**-2-P**2)
    aa=ratio*q*qw/(1-q*q)**2
    daa=ratio*((qw**2+q*qww)/(1-q*q)**2+4*q*q*qw*qw/(1-q*q)**3)
    aw=aa/a; aww=(daa-aw*aw)/a
    k=m*qp/(b*p**3); b1=np.sqrt(1-q*q)
    k1=M*qp/(b1*p**3)
    k1w=M*(qpp/(b1*p**3)+q*qp**2/(b1**3*p**3)+3*P**2*q*qp**2/(b1*p**5))/p
    by,scaled,*_=disk.planar_generator(y,.85,.3,.004/(.3*lam))
    ax,az,co,si,*_=disk.planar_generator(np.array(3.27),3.2,.99,lam)
    L=np.array([co,0,si]); n0=np.array([-si,0,co]); ey=np.array([0.,1.,0.])
    B=np.array([ax,0.,az])+by[...,None]*ey+(m*lam*scaled)[...,None]*n0
    T=(b[...,None]*ey+(m*q)[...,None]*n0)/p[...,None]
    N=(b[...,None]*n0-(m*q)[...,None]*ey)/p[...,None]
    return B,L,T,N,a,aa,daa,aw,aww,k,k1,k1w,p

def jets(s,y,lam,sign):
    s,y=np.broadcast_arrays(np.asarray(s,dtype=float),np.asarray(y,dtype=float))
    B,L,T,N,a,aa,daa,aw,aww,k,k1,k1w,p=source(y,lam)
    fv,G,I,J=quadrature(s,a,sign); fp,co,dtheta=phase(s,sign)
    c=np.sqrt(1-(a*fp)**2)
    def mul(x,Y):return x[...,None]*Y
    V=mul(c,L)+mul(a*fp,N); n=mul(-a*fp,L)+mul(c,N)
    r=1-k1*fv; gw=-aa*I; gww=-daa*I-aa*aa*J
    out=[B+mul(G,L)+mul(a*fv,N),V,mul(gw,L)+mul(r,T)+mul(aw*fv,N),
         mul(a*co*dtheta/c,n),mul(aw*fp/c,n)-mul(a*fp*k,T),
         mul(gww,L)+mul(aww*fv+k*r,N)+mul(-k1w*fv-k*aw*fv,T)]
    W=np.stack(out,axis=-2)
    nn=np.cross(W[...,1,:],W[...,2,:]);nn/=np.linalg.norm(nn,axis=-1,keepdims=True)
    return W,-nn,r,p

def products(W,n,r):
    T=W[...,1:3,:]
    G=T@np.swapaxes(T,-1,-2)
    L=np.linalg.inv(np.linalg.cholesky(G))
    b=-np.einsum('...a,...ia->...i',n,W[...,3:,:])
    II=b[...,[0,1,1,2]].reshape(*r.shape,2,2)
    K=np.linalg.eigvalsh(L@II@np.swapaxes(L,-1,-2))
    C=G.copy();C[...,0,1]/=r;C[...,1,0]/=r;C[...,1,1]/=r*r
    return K,np.linalg.eigvalsh(C)-1

def mirror(X,N):
    X=X.copy();N=N.copy();X[:,2]=2*disk.HEIGHT-X[:,2];N[:,2]*=-1
    return X,N

def pair(A,B):
    X,N=A;Y,_=B
    tr=cKDTree(Y)
    out=[]
    for d in [1.,-1.]:
        v,ids=tr.query(X+d*N)
        i=int(np.argmin(v));j=int(ids[i])
        out.append(dict(sign=int(d),excess=float(1-v[i]**2),source=X[i].tolist(),target=Y[j].tolist(),
                        chord=float(np.linalg.norm(X[i]-Y[j]))))
    return out

def diameter(parts):
    cloud=np.concatenate([q[0] for q in parts])
    hull=cloud[ConvexHull(cloud).vertices]
    m=0.
    for a in range(0,len(hull),320):m=max(m,float(cdist(hull[a:a+320],hull).max()))
    return m

def measure(sign,lam,cfg,out):
    f=lambda y: disk.planar_generator(np.array(y),.85,.3,.004/.3)[1]
    xmax=lambda y:3.27-P*f(y)
    end=brentq(lambda y:(xmax(y)/3.3)**128+y**128-1,.97,1.)
    # Only the true original half-disk left of the oblique interface is retained.
    y1=np.unique(np.r_[np.linspace(-1,1,119),np.linspace(.85,.87,21),np.linspace(-.87,-.85,21)])
    maxx=3.3*np.maximum(0.,1-y1**128)**(1/128)
    x=(-maxx[:,None]+(maxx+np.minimum(maxx,xmax(y1)))[:,None]*np.linspace(0,1,185))
    native,n0=disk.cartesian(x,np.broadcast_to(y1[:,None],x.shape),lam)
    old=(native[...,0,:].reshape(-1,3),n0.reshape(-1,3))
    s=np.unique(np.r_[np.linspace(0,1.12,93),.12])
    y=np.unique(np.r_[np.linspace(-end,end,135),np.linspace(.85,.87,47),np.linspace(-.87,-.85,47)])
    W,N,r,p=jets(s[:,None],y[None,:],lam,sign)
    K,err=products(W,N,r)
    new=(W[...,0,:].reshape(-1,3),N.reshape(-1,3))
    os=mirror(*old);ns=mirror(*new)
    cs=np.linspace(-.2,.2,13)[:,None];ct=np.linspace(0,2*np.pi,181,endpoint=False)[None,:]
    cyl,cn=disk.cylinder(cs,ct);receiver=(cyl[...,0,:].reshape(-1,3),cn.reshape(-1,3))
    pairs={name:pair(A,B) for name,A,B in [('new-to-new',new,new),('new-to-old',new,old),('old-to-new',old,new),
       ('new-to-mirror-old',new,os),('old-to-mirror-new',old,ns),('new-to-mirror-new',new,ns),
       ('new-to-cylinder',new,receiver),('cylinder-to-new',receiver,new)]}
    seam,_=disk.cartesian(xmax(y),y,lam)
    mismatch=float(abs(W[0,:,0]-seam[...,0,:]).max())
    assert mismatch<1e-12
    row=dict(sign=sign,lam=lam,reference_error=float(abs(err).max()),principal_range=[float(K.min()),float(K.max())],
        original_rim_y_limit=float(end),seam_position_error=mismatch,points=int(np.prod(W.shape[:-2])),
        diameter_sample=diameter([old,new,os,ns,receiver]) if lam==1 else None,
        pairs=pairs)
    np.savez_compressed(out/f'fermi-{lam}-{sign}.npz',s=s,y=y,W=W,N=N,reference_scale=r,curvatures=K,
                        gram_errors=err,seam_x=xmax(y))
    return row

def main(cfg,out):
    out.mkdir(exist_ok=True);res={'exact_scalar_bounds':envelope(),'fields':[]}
    print('FERMI_ENVELOPE', {k:float(F(v)) for k,v in res['exact_scalar_bounds'].items()},flush=True)
    for lam in cfg['phases']:
        for sign in [1,-1]:
            row=measure(sign,lam,cfg,out);res['fields'].append(row)
            (out/'summary.json').write_text(json.dumps(res)+'\n')
            print('FERMI_ACTUAL',json.dumps({**{k:v for k,v in row.items() if k!='pairs'},
                'pair_maxima':{k:max(a['excess'] for a in v) for k,v in row['pairs'].items()}}),flush=True)

if __name__=='__main__':
    main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[3]))
