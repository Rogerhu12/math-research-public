"""Solve the actual two-center cap angular equation and fit its full scalar residual.

The material region is put on the true spherical radial chart of its actual
position. The exterior is exactly round. Cauchy and Beurling convolution use
integrated square cells in free space; no periodic images of the domain are
included. The finite-radius and angular corrections are repriced together.
"""
from r940_divergence_free_round_tensor_moments_and_real_angular_corrections_on_the_complete_calibrated_caps import *
from scipy.interpolate import LinearNDInterpolator,RectBivariateSpline
from scipy.fft import fft2,ifft2,fftfreq
from scipy.sparse.linalg import LinearOperator,lsmr

def physical_grid(Y,model,D,n,T):
    Q=round_data(Y,model,D)
    al=Q['phi'];c=np.cos(al);s=np.sin(al);rr=Q['c']/(1+Q['z'])
    def rect(v):
        a,b,d=v
        return [a*c*c+2*b*c*s+d*s*s,(a-d)*c*s+b*(s*s-c*c),a*s*s-2*b*c*s+d*c*c]
    dux=-c*Q['sr']-s*Q['st'];duy=-s*Q['sr']+c*Q['st']
    ar=rect(Q['delta'])+rect(Q['F']-Q['delta'])+[dux,duy,Q['r']]
    points=np.array([rr*c,rr*s]).reshape(2,-1).T
    vals=np.asarray(ar).reshape(9,-1).T
    interp=LinearNDInterpolator(points,vals,fill_value=0.)
    T=max(T,1.32*float(np.max(rr[0])))
    h=2*T/n;vec=(np.arange(n)+.5-n/2)*h
    xx,yy=np.meshgrid(vec,vec)
    angle=np.arctan2(abs(yy),abs(xx));rho=np.hypot(xx,yy)
    rad=CubicSpline(al[0],rr[0],bc_type=((1,0.),(1,0.)))
    rb=rad(angle)
    ok=rho<=rb
    # Straight triangulation chords can only matter in a thin edge strip.
    # Keep track of any missing physical samples instead of counting them as
    # verified points. The candidate and base are both round in the exterior.
    z=xx+1j*yy
    raw=interp(abs(xx),abs(yy)).transpose(2,0,1)
    raw[[1,4]]*=np.sign(xx*yy)
    raw[6]*=np.sign(xx);raw[7]*=np.sign(yy)
    valid=raw[8]>0
    raw*=ok[None,:,:]
    # A smooth physical radial change supported strictly inside the real rim.
    # Near the pole the cutoff is constant, in the Cartesian stereo chart.
    ratio=rho/rb
    chi,der,_=smooth_cut(ratio,.83,.997)
    rho1=np.maximum(rho,1e-12);dt=rad(angle,1)*np.sign(xx*yy)
    dcx=der*(xx/(rho1*rb)+dt*yy/(rho1*rb**2))
    dcy=der*(yy/(rho1*rb)-dt*xx/(rho1*rb**2))
    return dict(z=z,T=T,dx=h,data=raw,ok=ok,valid=valid,chi=chi,cx=dcx,cy=dcy,
                original_max=float(np.max(abs((Q['delta'][0]+Q['delta'][2])/2)+np.hypot(
                (Q['delta'][0]-Q['delta'][2])/2,Q['delta'][1]))),rim_radius=float(rb.max()))

class Plane:
    def __init__(self,n,h):
        self.n=n
        d=np.r_[np.arange(n),np.arange(-n,0)]
        x,y=np.meshgrid(d,d);z=x+1j*y;z[0,0]=1.
        c=1./z;b=-1./z**2
        corner=np.asarray([.5+.5j,-.5+.5j,.5-.5j,-.5-.5j])
        for k in range(4,69,4):
            v=corner**(k+2)
            moment=(v[0]-v[1]-v[2]+v[3])/(1j*(k+1)*(k+2))
            iv=(1./z)**k
            c+=moment*iv/z;b-=(k+1)*moment*iv/z**2
        c[0,0]=b[0,0]=0.
        self.C=fft2(c*h/np.pi);self.B=fft2(b/np.pi)
    def source(self,f):
        n=self.n;a=np.zeros((2*n,2*n),complex);a[:n,:n]=f;return fft2(a)
    def apply(self,H,K):
        n=self.n;return ifft2(H*K)[:n,:n]
    def both(self,u):
        h=self.source(u)
        return self.apply(h,self.C),self.apply(h,self.B)
    def adj(self,a,b):
        n=self.n
        return ifft2(self.source(a)*self.C.conj()+self.source(b)*self.B.conj())[:n,:n]

def radius_state(P,f,fx,fy,plane,return_displacement=False):
    z=P['z'];rr=P['data']
    A,B,C,N0,N1,N2,ux,uy,_=rr
    # fx,fy in the orthonormal sphere frame along increasing planar x,y.
    h=np.exp(-2*f)
    e=1+A+(h-1)*(1+A+ux*ux)-2*ux*fx-fx*fx
    g=1+C+(h-1)*(1+C+uy*uy)-2*uy*fy-fy*fy
    t=B+(h-1)*(B+ux*uy)-ux*fy-uy*fx-fx*fy
    det=e*g-t*t
    if np.min(det)<=0:raise ArithmeticError('angular metric lost positivity')
    Lam=(e+g+2*np.sqrt(det))*.25
    mu=(e-g+2j*t)/(4*Lam)
    nu=mu.copy()
    for j in range(4):
        bn=plane.apply(plane.source(nu),plane.B);nu=mu*(1+bn)
    cn,bn=plane.both(nu);Z=z+cn
    if return_displacement:return cn
    wd=np.log(Lam)+2*np.log1p(abs(Z)**2)-2*np.log1p(abs(z)**2)-2*np.log(abs(1+bn))
    residual=nu-mu*(1+bn)
    fx=1+bn+nu;fy=1j*(1+bn-nu)
    scale=((1+abs(z)**2)/(1+abs(Z)**2))**2
    gram=scale*np.array([abs(fx)**2,np.real(fx*fy.conj()),abs(fy)**2])
    # The exterior continues by the same free-space Cauchy integral.
    # Bound its far field using the computed piecewise constant density.
    nz=abs(nu)>0.
    radius=(float(abs(z[nz]).max())+P['dx']/np.sqrt(2)) if np.any(nz) else 0.
    gap=P['T']-radius
    mass=np.sum(abs(nu))*P['dx']**2/np.pi
    far=2*mass/gap-2*np.log1p(-mass/gap**2) if gap>0 and mass<gap**2 else 1.e6
    return wd,gram,dict(k=float(abs(mu).max()),beltrami=float(abs(residual).max()),angular=float(abs(cn).max()),
                exterior_tail_ppm=float(far*1.e6))

def true_price(P,f,fx,fy,plane,pix):
    rr=P["data"]
    wd,ang,s=radius_state(P,f,fx,fy,plane)
    # Reconstruct the physical first form before pricing. In the
    # isothermal development the angular tensor is H/exp(wd).
    ux,uy=rr[6],rr[7];dx=ux+fx;dy=uy+fy
    a,b,c=rr[:3]
    h=1/np.exp(wd);k=np.exp(2*f)
    # Target = r0^2 (I + delta + du0 squared), giving numerator
    # (h-1) times target minus changed radial squared.
    A=1+a+ux*ux;B=b+ux*uy;C=1+c+uy*uy
    d0=k*(ang[0]+dx*dx)-A;d1=k*(ang[1]+dx*dy)-B;d2=k*(ang[2]+dy*dy)-C
    r0=d0/A;sk=B/A;M=C-B*sk
    r1=(d1-sk*d0)/np.sqrt(A*M);r2=(d2-2*sk*d1+sk*sk*d0)/M
    pr=abs((r0+r2)*.5)+np.hypot((r0-r2)*.5,r1)
    ok=P['ok']&P['valid']
    s.update(ang_log_ppm=float(abs(wd).max()*1e6),true_grid_ppm=float(pr[ok].max()*1e6),
      rms_ppm=float(np.sqrt(np.mean((pix*wd)**2))*1e6),max_radius=float(abs(f).max()),
      max_grad=float(np.hypot(fx,fy).max()),exterior_ppm=float(np.max(abs(wd[~ok]))*1e6))
    return wd,s


def finer_price(P,coarse,source):
    n=len(coarse);N=len(P['z'])
    k=np.rint(fftfreq(n)*n).astype(int);kk=np.rint(fftfreq(N)*N).astype(int)
    Z=fft2(coarse)/n**2
    Z[n//2,:]=0.;Z[:,n//2]=0.
    phase=np.exp(1j*np.pi*k*(1./N-1./n))
    V=np.zeros((N,N),complex);idx=k%N
    V[np.ix_(idx,idx)]=Z*phase[:,None]*phase[None,:]*N**2
    a=ifft2(V).real
    kx,ky=np.meshgrid(2*np.pi*fftfreq(N,d=P['dx']),2*np.pi*fftfreq(N,d=P['dx']))
    G=.5*(1+abs(P['z'])**2);wt=1/G;wt/=np.sqrt(np.mean(wt**2))
    f=P['chi']*a
    fx=G*(P['cx']*a+P['chi']*ifft2(1j*kx*V).real)
    fy=G*(P['cy']*a+P['chi']*ifft2(1j*ky*V).real)
    plane=Plane(N,P['dx'])
    zero=np.zeros_like(f)
    _,base=true_price(P,zero,zero,zero,plane,.15+.85*wt)
    _,fresh=true_price(P,f,fx,fy,plane,.15+.85*wt)
    return dict(source_grid=n,validation_grid=N,unmodified=base,modified=fresh)

def fit_direct(P,n,smoothing,reg,nits):
    z=P['z'];h=P['dx'];plane=Plane(n,h);rr=P['data']
    G=.5*(1+abs(z)**2);wt=1/G;wt/=np.sqrt(np.mean(wt**2))
    pix=.15+.85*wt;chi=P['chi'];tol=2.5e-7
    A=1+rr[0]+rr[6]**2;C=1+rr[2]+rr[7]**2;B=rr[1]+rr[6]*rr[7]
    ui=2*np.pi*fftfreq(n,d=h);kx,ky=np.meshgrid(ui,ui)
    filter=1/(1+smoothing*smoothing*(kx*kx+ky*ky))**2
    kx[:,n//2]=0;ky[n//2]=0
    sym=lambda a:.25*(a+a[::-1]+a[:,::-1]+a[::-1,::-1])
    def sm(v):
        return sym(ifft2(fft2(sym(v))*filter).real)
    def jets(raw):
        a=sm(raw);H=fft2(a)
        return (chi*a,G*(P['cx']*a+chi*ifft2(1j*kx*H).real),
                      G*(P['cy']*a+chi*ifft2(1j*ky*H).real))
    def score(raw):
        return true_price(P,*jets(raw),plane,pix)
    raw=np.zeros((n,n));prices=[]
    rng=np.random.default_rng(62537)
    for it in range(4):
        wd,stat=score(raw);f,fx,fy=jets(raw)
        if it==3:
            stat.update(stage=it);prices.append(stat)
            break
        em=np.exp(-2*f);ux=rr[6]+fx;uy=rr[7]+fy
        ca=-(A+C)*em;cb=-(A-C+2j*B)*em*.5
        re=-(ux+1j*uy)*.5;cc=4*z.conj()/(1+abs(z)**2)
        # The high-price regions and the genuine round exterior participate
        # in the same response. The differentiated scalar includes both
        # physical derivatives, paid before forming the angular convolution.
        weights=pix*np.sqrt(1+np.minimum(abs(wd)/90.e-6,6.)**(2+it))
        def forward(u):
            p,dx,dy=jets(u)
            dmu=cb*p+re*(dx+1j*dy)
            dc,db=plane.both(dmu)
            return weights*(ca*p-ux*dx-uy*dy+np.real(cc*dc-2*db))
        def adj(v):
            t=weights*v
            u=plane.adj(np.conj(cc)*t,-2*t)
            a=ca*t+np.real(np.conj(cb)*u)
            gx=G*(-ux*t+np.real(np.conj(re)*u))
            gy=G*(-uy*t+np.imag(np.conj(re)*u))
            base=chi*a+P['cx']*gx+P['cy']*gy
            base-=ifft2(1j*kx*fft2(chi*gx)+1j*ky*fft2(chi*gy)).real
            return sm(base)
        op=LinearOperator((n*n,n*n),matvec=lambda v:forward(v.reshape(n,n)).ravel(),
             rmatvec=lambda v:adj(v.reshape(n,n)).ravel(),dtype=float)
        a=rng.normal(size=(n,n));b=rng.normal(size=(n,n))
        err=abs(np.sum(forward(a)*b)-np.sum(adj(b)*a))/(1+np.linalg.norm(a)*np.linalg.norm(b))
        assert err<1e-11,err
        d=lsmr(op,-(weights*wd).ravel(),damp=reg,atol=2e-7,btol=2e-7,
               maxiter=nits)[0].reshape(n,n)
        opts=[]
        for h0 in (0.,.025,.07,.18,.45,.8,1.):
            _,p=score(raw+h0*d)
            opts.append((p['ang_log_ppm']+.4*p['rms_ppm'],h0))
        alpha=min(opts)[1]
        stat.update(stage=it,alpha=alpha,adjoint_error=err);prices.append(stat);raw+=alpha*d
    cn=radius_state(P,*jets(raw),plane,return_displacement=True)
    return prices,sm(raw),cn

def prod(a,b):
    return np.asarray([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
       a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],
       a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
       a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]])

def powj(a,k):
    w=a[0];f=k*w**(k-1);g=k*(k-1)*w**(k-2)
    return np.asarray([w**k,f*a[1],f*a[2],f*a[3]+g*a[1]**2,
                       f*a[4]+g*a[1]*a[2],f*a[5]+g*a[2]**2])

def cutoff(D,lo,hi,pole=False):
    v=D.N.v[:,None]+0.*D.N.phi
    a,d,dd=smooth_cut(1-v if pole else v,lo,hi)
    zero=0.*a;L=D.N.L
    return np.asarray([a,(-d if pole else d)/L,zero,dd/L**2,zero,zero])


def expj(a):
    g=np.exp(a[0])
    return g*np.array([np.ones_like(g),a[1],a[2],a[3]+a[1]*a[1],
                       a[4]+a[1]*a[2],a[5]+a[2]*a[2]])

def compose(V,x,y,coord):
    s=RectBivariateSpline(coord,coord,V.T,kx=3,ky=3,s=0)
    a,b=x[0].ravel(),y[0].ravel()
    g,dx,dy,dxx,dxy,dyy=[s.ev(a,b,dx=i,dy=j).reshape(x[0].shape)
                          for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    def Hess(i,j,k):
        return dx*x[k]+dy*y[k]+dxx*x[i]*x[j]+dxy*(x[i]*y[j]+y[i]*x[j])+dyy*y[i]*y[j]
    return np.array([g,dx*x[1]+dy*y[1],dx*x[2]+dy*y[2],Hess(1,1,3),Hess(1,2,4),Hess(2,2,5)])

def material_checks(Y,target,model,D,P,smoothed,cn):
    x,y,z=Y[:,0],Y[:,1],Y[:,2].copy();z[0]-=.7
    r=powj(prod(x,x)+prod(y,y)+prod(z,z),.5)
    a=prod(x,powj(r+z,-1));b=prod(y,powj(r+z,-1))
    coord=P['z'][0].real
    if max(abs(a[0]).max(),abs(b[0]).max())>=coord[-1]:
        raise ValueError('physical angle outside spline grid')
    one=np.zeros_like(a);one[0]=1.
    # Construct one bona-fide C2 physical cap. The last material cutoff
    # fixes the full open waist strip and both jets, even after interpolation.
    lograd=prod(compose(P['chi']*smoothed,a,b,coord),one-cutoff(D,.001,.025))
    R=prod(r,expj(lograd))
    cn=.25*(cn+np.conj(cn[::-1,:])-np.conj(cn[:,::-1])-cn[::-1,::-1])
    u=compose(cn.real,a,b,coord);v=compose(cn.imag,a,b,coord)
    rows=[]
    for shoulder in (.08,.22,.42):
        c=one-cutoff(D,.001,shoulder)
        for scale in (0.,.5,1.):
            al=a+scale*prod(c,u);be=b+scale*prod(c,v)
            den=prod(al,al)+prod(be,be)
            R0=prod(R,powj(one+den,-1))
            X=np.stack([prod(R0,2*al),prod(R0,2*be),prod(R0,one-den)],axis=1)
            X[0,2]+=.7
            rows.append(dict(shoulder=shoulder,scale=scale,price=shape(X,target,model,D)))
    return rows


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40)
    D=Domain(setup,setup.sites,160,4)
    V=basis(D,old,False)
    shapes={};want={0,32,71,110,142}
    for j,(_,_,Y,_) in enumerate(corrected(D,V,plan,x,2)):
        if j in want:shapes[j]=Y.copy()
    m=int(sys.argv[6])
    rawmid=shapes[142].copy()
    _,input_scale=calibrated(rawmid,shapes[0],D)
    rawmid*=input_scale["scale"]
    X0,data=calibrated(shapes[142],rawmid,D)
    model=raw_model(X0,D)
    all_rows=[];archive={}
    for j in (0,71):
        Y,_=calibrated(shapes[j],rawmid,D)
        for n in (120,184):
            P=physical_grid(Y,model,D,n,3.2)
            validation=physical_grid(Y,model,D,2*n,3.2)
            for smoothing,reg in ((.065,.016),(.032,.023)):
                prices,field,cn=fit_direct(P,n,smoothing,reg,145)
                material=material_checks(Y,X0,model,D,P,field,cn)
                check=finer_price(validation,field,P)
                archive["r_%d_%d_%s"%(j,n,smoothing)]=field
                archive["a_%d_%d_%s"%(j,n,smoothing)]=cn
                rec=dict(node=j,n=n,smoothing=smoothing,reg=reg,prices=prices,
                      rim=P['rim_radius'],missing=int(np.sum(P['ok']&~P['valid'])),
                      input_peak=P['original_max'],independent=check,material=material)
                all_rows.append(rec);print('TRUE_DEVELOPMENT',json.dumps(rec,default=int),flush=True)
    np.savez_compressed('true-cap-angle-and-radius.npz',**archive)
    Path('weak-cap-'+str(m)+'.json').write_text(json.dumps(all_rows,default=int))
if __name__=='__main__':main()
