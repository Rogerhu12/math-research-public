"""Finite two-phase Cartesian motion on the reflected Hermite spheres.

One physical body comprises exact polar polynomials, a quintic meridian
interpolant and its reflected lower half. The metric reference is its actual
initial Gram. All geometry is priced after the seam has been closed.
"""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import make_interp_spline
from hermite_mirror_cubic_jets import Background, J, m, ij, initial, central
from hermite_mirror_multiple_jets import Assembly, fftv, inv, prod

OUT=Path("finite_mirror_native")
OUT.mkdir(exist_ok=True)
RIM=np.array([2,5])
Q=96
QT=2*np.pi*np.arange(Q)/Q


def circ(v,n=Q):
    return np.fft.irfft(v,n=n,axis=-1)*n


def polar_coeff(polys,r,j):
    """Return Fourier coefficients in (er, etheta, ez) of the j-th r derivative."""
    # Convert Cartesian monomials before the radial derivatives; the azimuth
    # basis is constant in r. Negative harmonics re-enter via bivariate words.
    modes=np.arange(J+1)
    q0=2*np.pi*np.arange(64)/64
    fields=[]
    for pol in polys:
        data=np.zeros(q0.shape,complex)
        for (i,k),v in pol.items():
            n=i+k
            if n<j:continue
            fact=1 if j==0 else n if j==1 else n*(n-1)
            data+=v*fact*r**(n-j)*np.exp(1j*(i-k)*q0)
        fields.append(data.real)
    x,y,z=fields
    return np.fft.rfft([x*np.cos(q0)+y*np.sin(q0),-x*np.sin(q0)+y*np.cos(q0),z],axis=-1)[:,modes]/64


def meridian(bg,asm,sub):
    endpoints=[]
    for a,b,fn in bg.parts:
        pts=np.linspace(a,b,sub+1)
        if not endpoints:endpoints.append(fn(a))
        endpoints.extend(fn(t) for t in pts[1:])
    geo=np.array(endpoints)
    lengths=asm.geom[:,:,4].mean(axis=1)
    heights=(asm.geom[:,:,2]*asm.geom[:,:,4]).mean(axis=1)
    s=np.r_[0.,np.cumsum(lengths)]
    z=np.r_[0.,np.cumsum(heights)]
    return s,geo,z-z[-1]


def half(bg,asm,fac,geo,h):
    r,p,c,km,_=[x[:,:,None] for x in asm.geom.transpose(2,0,1)]
    roots=np.array([.5*bg.famp[0],.5*bg.famp[1]*np.exp(1j*h)])
    f1=np.zeros(J+1,complex);f1[RIM]=roots
    indices=({2,5},{0,3,4,7,10})
    targets=[];polys=[];nodal=[];cost=[]
    for order,active in enumerate(indices):
        H=f1.copy() if order==0 else np.zeros_like(f1)
        init=initial(bg,targets+[H])[0][-1]
        shape=(asm.e,2,J+1)
        dU=np.zeros(shape,complex);dW=np.zeros(shape,complex)
        if order:
            cc=fftv(-.5*prod(qs,qs)/r)
            cs=fftv((-prod(qs,sqs)-p*inv(cc))/r)
            aa=fftv(-.5*prod(ss,ss));bb=fftv(-prod(ss,qs))
            dU=-ij*bb/r
            dW=aa/c-(p/c)*dU-km*cc/c**2
            dU[:,:,0]=bb[:,:,0]/r[:,:,0]
            dW[:,:,0]=aa[:,:,0]/c[:,:,0]-km[:,:,0]*cc[:,:,0]/c[:,:,0]**2
        Us,Ws,US,WS=[np.zeros(shape,complex) for _ in range(4)]
        ew=np.zeros((asm.e+1,2,J+1),complex)
        for j in sorted(active):
            fixed=order==0
            if (j,fixed) not in fac:fac[j,fixed]=asm.factor(j,fixed)
            stage,dy,ys,free=asm.solve(j,np.stack([dU[:,:,j],dW[:,:,j]],-1),
                                       init[:,j],fixed,fac[j,fixed])
            Us[:,:,j],Ws[:,:,j]=stage[:,:,0],stage[:,:,1]
            US[:,:,j],WS[:,:,j]=dy[:,:,0],dy[:,:,1]
            ew[:,:,j]=ys
            if not fixed:H[j]=free/(2*bg.r0**j) if j else free
        a=ew[:,0].copy();b=np.empty_like(a);b[:,0]=a[:,0]
        b[:,1:]=-a[:,1:]/ij[1:]
        z=ew[:,1].copy();a[:,0]=0
        if order:
            r0,p0,c0=geo[:,:3].T
            cc0=fftv(-.5*prod(qnode,qnode)/r0[:,None])
            a+=cc0;z-=p0[:,None]*cc0/c0[:,None]
        else:
            a0=Us.copy();b0=np.empty_like(a0);b0[:,:,0]=a0[:,:,0]
            b0[:,:,1:]=-a0[:,:,1:]/ij[1:];a0[:,:,0]=0.
            da=US.copy();db=np.empty_like(da);db[:,:,0]=da[:,:,0]
            db[:,:,1:]=-da[:,:,1:]/ij[1:];da[:,:,0]=0.
            ss=inv(np.stack([da,db,WS],axis=-2))
            qs=inv(np.stack([ij*a0-b0,ij*b0+a0,ij*Ws],axis=-2))
            sqs=inv(np.stack([ij*da-db,ij*db+da,ij*WS],axis=-2))
            qnode=inv(np.stack([ij*a-b,ij*b+a,ij*z],axis=-2))
        co=np.stack([a,b,z],axis=1)
        pol,err=central(polys,H,bg.curv)
        cost.append([float(np.max(abs(co[0]-polar_coeff(pol,bg.r0,0)))),
                     float(np.max(abs(co[-1,2]))),float(err)])
        co[0]=polar_coeff(pol,bg.r0,0)
        co[-1,2]=0.
        nodal.append(co);targets.append(H);polys.append(pol)
    return nodal,polys,cost


def spatial(bg,s,geo,z,co,polys,loc,inner,ref=False):
    left_p=geo[0,1];left_c=geo[0,2];left_k=geo[0,3]
    ln=[];pole=[]
    for n in range(3):
        data=polar_coeff(polys,bg.r0,n)
        ln.append(data)
        pole.append(np.stack([polar_coeff(polys,r,n) for r in inner]))
    d1=left_p*ln[1];d2=left_p**2*ln[2]-left_c*left_k*ln[1]
    right1=np.zeros_like(d1);right2=np.zeros_like(d2)
    if ref:right1[2,0]=1.
    sp=make_interp_spline(s,co,k=5,bc_type=([(1,d1),(2,d2)],[(1,right1),(2,right2)]))
    gam=bg.curv;pp=1/np.hypot(1.,gam*inner);cc=gam*inner*pp;kk=gam*pp**3
    pole[2]=pp[:,None,None]**2*pole[2]-(cc*kk)[:,None,None]*pole[1]
    pole[1]=pp[:,None,None]*pole[1]
    return np.array([np.concatenate([b,sp(loc,nu=j)],axis=0) for j,b in enumerate(pole)])


def angular(v):
    return np.stack([ij*v[:,0]-v[:,1],ij*v[:,1]+v[:,0],ij*v[:,2]],axis=1)


def geom(a):
    v,sv,ssv=a
    qv=angular(v);sqv=angular(sv);qqv=angular(qv)
    F,U,V,W,M,T=[circ(k).transpose(0,2,1) for k in [v,sv,qv,ssv,sqv,qqv]]
    X=np.empty_like(F);X[:,:,0]=F[:,:,0]*np.cos(QT)-F[:,:,1]*np.sin(QT)
    X[:,:,1]=F[:,:,0]*np.sin(QT)+F[:,:,1]*np.cos(QT);X[:,:,2]=F[:,:,2]
    N=np.cross(U,V)
    area=np.linalg.norm(N,axis=-1)
    N/=np.maximum(area,1e-30)[:,:,None]
    dot=lambda x,y:np.sum(x*y,axis=-1)
    E,Fm,G=dot(U,U),dot(U,V),dot(V,V)
    L,B,C=dot(N,W),dot(N,M),dot(N,T)
    mean=(G*L-2*Fm*B+E*C)/(2*np.maximum(area**2,1e-60))
    K=(L*C-B**2)/np.maximum(area**2,1e-60)
    cur=abs(mean)+np.sqrt(np.maximum(0.,mean**2-K))
    return X,np.stack([E,Fm,G]),float(np.max(cur)),float(np.min(-dot(F,N)))


def gram(I,g):
    e,f,k=g
    a,b,c=I-g
    de=e*k-f*f
    tr=(a*k+c*e-2*b*f)/de
    det=(a*c-b*b)/de
    return np.array([np.max(abs(a/e)),np.max(abs(b)/np.sqrt(e*k)),
                     np.max(abs(c/k)),np.max(.5*abs(tr)+np.sqrt(np.maximum(0.,.25*tr**2-det)))])


def material(x,y):
    # Each selected material latitude and its actual mirror jointly.
    sx=np.array([1,1,-1])
    x=np.concatenate([x,x*sx],axis=1);y=np.concatenate([y,y*sx],axis=1)
    x-=x.mean(axis=1,keepdims=True);y-=y.mean(axis=1,keepdims=True)
    cov=np.einsum('rqi,rqj->rij',x,y)/x.shape[1]
    d=np.mean(np.sum(x*x+y*y,axis=-1),axis=1)-2*np.linalg.svd(cov,compute_uv=False).sum(axis=1)
    return float(np.sqrt(np.maximum(d.max(),0.)))


def run(row,sub):
    bg=Background(row,row['source'])
    asm=Assembly(bg,sub,.12);fac={};s,geo,z=meridian(bg,asm,sub)
    # The exact pole is a separate Cartesian chart and will be tested separately.
    inner=bg.r0*np.r_[1.e-4,np.linspace(.025,.975,20)]
    loc=np.sort(np.r_[s,.5*(s[:-1]+s[1:])])
    ref=np.zeros((len(s),3,J+1),complex);ref[:,0,0]=geo[:,0];ref[:,2,0]=z
    z0=z[0]-.5*bg.curv*bg.r0**2
    pol0=[{(1,0):.5,(0,1):.5},{(1,0):-.5j,(0,1):.5j},
          {(1,1):.5*bg.curv,(0,0):z0}]
    base=spatial(bg,s,geo,z,ref,pol0,loc,inner,True)
    # Five anchors determine every correction exactly in time harmonics <=2.
    times=2*np.pi*np.arange(5)/5
    anchors=[];traces=[];polejets=[]
    from hermite_mirror_cubic_jets import der
    def origin(P):
        def h(v):return np.array([float(w.get((0,0),0.).real) for w in v])
        x=[der(w,0) for w in P];y=[der(w,1) for w in P]
        return np.array([h(P),h(x),h(y),h([der(w,0) for w in x]),h([der(w,1) for w in x]),h([der(w,1) for w in y])])
    polebase=origin(pol0)
    for t in times:
        co,pol,cost=half(bg,asm,fac,geo,t)
        anchors.append([spatial(bg,s,geo,z,c,u,loc,inner) for c,u in zip(co,pol)])
        traces.append(cost);polejets.append([origin(u) for u in pol])
    anchors=np.array(anchors);polejets=np.array(polejets)
    def word(h):
        t=h-times;return (1+2*np.cos(t)+2*np.cos(2*t))/5
    _,gref,cref,sref=geom(base)
    for eps in [0.,.0002,.001,.003,.008,.02,.05,.12,.22]:
        maxima=np.zeros(4);cmax=0.;support=np.inf;disp=0.;sampleD=0.
        capPole=0.;poleG=0.;basePole=None
        for h in 2*np.pi*np.arange(25)/25:
            weights=word(h);p=weights@polejets.reshape(5,-1)
            p=p.reshape(2,6,3);p=polebase+eps*p[0]+eps**2*p[1]
            i=p[1:3]@p[1:3].T
            if basePole is None:basePole=i
            n=np.cross(p[1],p[2]);n/=np.linalg.norm(n)
            II=np.array([[p[3]@n,p[4]@n],[p[4]@n,p[5]@n]])
            capPole=max(capPole,float(np.max(abs(np.linalg.eigvals(np.linalg.solve(i,II))))))
            poleG=max(poleG,float(np.max(abs(np.linalg.eigvals(np.linalg.solve(basePole,i-basePole))))))
            extra=(weights@anchors.reshape(5,-1)).reshape(anchors.shape[1:])
            x,I,cur,sup=geom(base+eps*extra[0]+eps**2*extra[1])
            if h==0.:x0=x.copy();g0=I.copy();sampleD=2*float(np.linalg.norm(x,axis=-1).max())
            maxima=np.maximum(maxima,gram(I,g0));disp=max(disp,material(x0,x))
            cmax=max(cmax,cur);support=min(support,sup)
        rec=dict(height=bg.height,width=bg.width,sub=sub,eps=eps,gram=maxima.tolist(),
                 sampledC=max(cmax,capPole),sampleTwoRadius=sampleD,sampledCD=max(cmax,capPole)*sampleD,
                 sampleMarkOverTwoRadius=disp/sampleD,poleGram=poleG,poleC=capPole,
                 orientedMin=support,referenceCurvature=cref,largestSeamCorrection=float(np.max(np.array(traces)[:,:,:2])))
        yield rec


def main():
    parent=json.loads(Path("mirror_parent/records.json").read_text())
    rows=[]
    for height,width in [(.45,1.25),(.85,.65)]:
        rec=next(r for r in parent if r['height']==height and r['width']==width and r['ease']==.06)
        for sub in (20,40):
            for ans in run(rec,sub):
                rows.append(ans)
                (OUT/'results.json').write_text(json.dumps(rows,allow_nan=False))
                print('FINITE_MIRROR '+json.dumps(ans,allow_nan=False),flush=True)
    print('ALL_FINITE_MIRROR',len(rows),flush=True)


if __name__=='__main__':main()
