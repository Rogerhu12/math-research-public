"""Build actual torus diffeomorphisms by positive degree-one cubic charts.
Choose continuous chart translations while retaining an actual material chord
witness. Compare all metric components directly at the shifted true world point."""
import json,pathlib
from functools import lru_cache
import numpy as np
from scipy.spatial.distance import pdist
from scipy.ndimage import spline_filter
import r940_take_complete_world_steps_on_the_five_step_torus_using_its_periods_and_full_pushforward_area_pressure as pr
import r940_register_the_five_step_torus_by_its_two_harmonic_coordinates_with_two_exactly_fixed_material_points as cub
TWO=pr.TWO;reg=pr.reg;adj=pr.adj;Q=2**26

def grid(n,m):
    return np.stack(np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij'),axis=-1).reshape(-1,2)

class Current:
    def __init__(self,base,new):
        assert np.array_equal(base['final'],new['original_world'])
        self.base=reg.Scene(base,reg.pa.bsh.prep(384,12288))
        self.L=self.base.L;self.new=new;self.scale=np.array([self.L,TWO])
    @lru_cache(65)
    def field(self,h):
        p=self.new['site'];center=self.base.six(h,p[:,0]*self.L,p[:,1]*TWO)[:,0]
        return center,np.tensordot(pr.clock(h),self.new['controls'],axes=1)
    def six(self,h,x):
        C,cf=self.field(float(h));out=[]
        for a in range(0,len(x),2048):
            p=x[a:a+2048]*self.scale
            w=self.base.six(h,p[:,0],p[:,1]);z=pr.world.composed_six(w,cf,C,self.new['width'])
            z[:,1]*=self.L;z[:,2]*=TWO;z[:,3]*=self.L**2;z[:,4]*=self.L*TWO;z[:,5]*=TWO**2;out.append(z)
        return np.concatenate(out)

def fields(scene,n,m,nt):
    x=grid(n,m);out=[];md=[];pdm=[]
    for h in np.linspace(0,.7,nt):
        v=scene.six(h,x)[:,1:3].reshape(n,m,2,3)
        obj=adj.Periods(v);P=obj.U-x.reshape(n,m,2)-[1/8,0]
        out.append(np.rint(cub.matspline(P.transpose(2,0,1))*Q).astype(np.int64))
        md.append(float(np.min(np.linalg.det(obj.D))))
        pdm.append(obj.H)
    return np.array(out),md,np.array(pdm)

def derivative_ranges(c):
    n,m=c.shape[:2];dx=(np.roll(c,-1,axis=0)-c)*n;dy=(np.roll(c,-1,axis=1)-c)*m
    dxs=[np.roll(dx,(-i,-j),axis=(0,1)) for i in (-1,0,1) for j in (-1,0,1,2)]
    dys=[np.roll(dy,(-i,-j),axis=(0,1)) for i in (-1,0,1,2) for j in (-1,0,1)]
    return np.stack((np.min(dxs,axis=0),np.min(dys,axis=0)),axis=-2),np.stack((np.max(dxs,axis=0),np.max(dys,axis=0)),axis=-2)

def integral_det(c):
    ranges=[derivative_ranges(k) for k in c];worst=10**30
    for (a,b),(d,e) in zip(ranges,ranges[1:]):
        lo=np.minimum(a,d);hi=np.maximum(b,e)
        for axis in (0,1):lo[...,axis,axis]+=Q;hi[...,axis,axis]+=Q
        if max(int(np.max(abs(lo))),int(np.max(abs(hi))))>=1500000000:
            lo=lo.astype(object);hi=hi.astype(object)
        def prod(a,b,c,d):
            p=[a*c,b*c,a*d,b*d];return np.minimum.reduce(p),np.maximum.reduce(p)
        x,_=prod(lo[...,0,0],hi[...,0,0],lo[...,1,1],hi[...,1,1])
        _,y=prod(lo[...,0,1],hi[...,0,1],lo[...,1,0],hi[...,1,0])
        worst=min(worst,int(np.min(x-y)))
    return worst

def positive(c):
    records=[]
    for a in (1024,1008,976,928,864,768,640,512,384):
        # The retained dyadic tables, including any global attenuation, are
        # the exact definition. No distortion conclusion uses rounded samples.
        cc=(c*a+512)//1024;z=integral_det(cc);records.append([a,z])
        if z>0:return cc,records
    raise ArithmeticError('did not get a degree-one positive map')

def blend(C,h):
    t=np.clip(h/.7,0,1)*(len(C)-1);j=min(int(t),len(C)-2);s=t-j
    w=s**3*(10+s*(-15+6*s))
    return (1-w)*C[j]+w*C[j+1]

def chart(c,x,second=False):
    p,J,*H=cub.spline(c,x,second)
    return (x+p,J+np.eye(2),*H)

def inverse(c,y):
    x=y.copy()
    for j in range(22):
        v,J=chart(c,x);e=y-v
        if np.max(abs(e))<3e-13:break
        d=np.linalg.solve(J.swapaxes(1,2),e[...,None])[...,0]
        x+=d*np.minimum(1.,.14/np.maximum(np.linalg.norm(d,axis=1),1e-18))[:,None]
    err=float(np.max(abs(chart(c,x)[0]-y)))
    if err>2e-8:raise ArithmeticError('actual inverse residual '+str(err))
    return x,err

def resix(scene,h,c,y,full=True):
    x,err=inverse(c,y);w=scene.six(h,x);out=[w[:,0]]
    if full:
        _,J,B=chart(c,x,True)
    else:
        _,J=chart(c,x)
    A=np.linalg.inv(J);T=A@w[:,1:3];out.extend([T[:,0],T[:,1]])
    if full:
        for i,j in ((0,0),(0,1),(1,1)):
            a=A[:,i,0]*A[:,j,0];b=A[:,i,0]*A[:,j,1]+A[:,i,1]*A[:,j,0];d=A[:,i,1]*A[:,j,1]
            q=a[:,None]*B[:,0]+b[:,None]*B[:,1]+d[:,None]*B[:,2]
            out.append(a[:,None]*w[:,3]+b[:,None]*w[:,4]+d[:,None]*w[:,5]-np.einsum('pi,pij->pj',q,T))
    return np.stack(out,1),err

def relative(G,ref):
    inv=np.linalg.inv(np.linalg.cholesky(ref))
    e=np.linalg.eigvalsh(inv[None]@G@inv.swapaxes(-1,-2)[None])
    return dict(relative=float(np.max(abs(e-1))),log=float(np.max(abs(np.log(e)))),
                rms=float(np.sqrt(np.mean((e-1)**2))))
def spectral_center(G):
    # One fixed determinant-one tensor shape, with an independent best scalar
    # at each material point. Trace powers avoid eigenvector choices when the
    # two generalized eigenvalues agree.
    mats=G/np.sqrt(np.linalg.det(G))[...,None,None];M=mats.mean((0,1));M/=np.sqrt(np.linalg.det(M))
    L=np.linalg.inv(np.linalg.cholesky(M))
    V=np.linalg.eigvalsh(L[None,None]@G@L.T[None,None])
    l=V.min(axis=(0,2));u=V.max(axis=(0,2));optimal=(u-l)/(u+l)
    k=80.
    # Stable sums of the positive- and inverse-power traces.
    U=u*np.sum((V/u[None,:,None])**k,axis=(0,2))**(1/k)
    B=l/np.sum((l[None,:,None]/V)**k,axis=(0,2))**(1/k)
    rho=(B+U)/2
    return dict(max_optimal_scalar_error=float(optimal.max()),min_fixed_scalar=float(rho.min()),
        examined_smooth_relative_error=float(np.max(abs(V/rho[None,:,None]-1))),
        guaranteed_layout_relative_envelope=float(np.max((U-B)/(U+B))),matrix=M.tolist())

def two_time(G):
    z=G[:,:,(0,0,1),(0,1,1)]
    return float(reg.pa.pair_extrema(z)[0].max())

def translations(scene,c,ns=64,nu=32):
    hs=np.linspace(0,.7,len(c));y=grid(ns,nu);rows=[];samp=[];inv=[]
    for h,cc in zip(hs,c):
        w,e=resix(scene,h,cc,y,False);inv.append(e);samp.append(w[:,0].reshape(ns,nu,3))
        r=np.linalg.norm(np.cross(w[:,1],w[:,2]),axis=1)
        rows.append(np.log(r).reshape(ns,nu))
    root=rows[0];fft=np.fft.fft2(root);shape=(ns,nu)
    energy=[]
    for f in rows:
        cross=np.fft.ifft2(np.conj(fft)*np.fft.fft2(f)).real/(ns*nu)
        energy.append(np.maximum(0.,np.mean(root**2)+np.mean(f**2)-2*cross))
    gridmarks=np.indices((16,4)).reshape(2,-1).T*[ns//16,nu//4]
    i,j=gridmarks.T;d0=pdist(samp[0][i,j]);macro=np.empty(shape)
    for a in range(ns):
        for b in range(nu):
            de=pdist(samp[-1][(i+a)%ns,(j+b)%nu]);macro[a,b]=abs(de-d0).max()/2
    moves=np.array([(a,b) for a in range(-2,3) for b in range(-2,3)])
    costs=np.full(shape,np.inf);costs[0,0]=0.;path=[]
    for energy_h in energy[1:]:
        stack=np.stack([np.roll(costs,(a,b),axis=(0,1))+.06*((a/ns)**2+(b/nu)**2) for a,b in moves])
        best=stack.argmin(0);path.append(best);costs=np.min(stack,axis=0)+energy_h
    records=[];out=[]
    for price in (False,True):
        feasible=macro>2.86 if price else np.ones(shape,bool)
        if not feasible.any():continue
        ix=np.unravel_index(np.argmin(np.where(feasible,costs,np.inf)),shape)
        z=np.array(ix);back=[]
        for b in path[::-1]:
            move=moves[b[tuple(z)]];back.append(move);z=(z-move)%np.array(shape)
        assert list(z)==[0,0]
        route=np.r_[np.zeros((1,2)),np.cumsum(back[::-1],axis=0)/np.array(shape)]
        # All translations are exact dyadics on this grid. These 64 canonical
        # points are genuine fixed material labels once chart zero is fixed.
        out.append(route);records.append(dict(price_macro=price,endpoint=list(map(int,ix)),
             macro=float(macro[ix]),path_cost=float(costs[ix]),max_component=float(abs(route).max())))
    return [np.zeros((len(c),2))]+out,records,max(inv)

def audit(scene,c,routes,n,m,nt):
    y=grid(n,m);hs=np.linspace(0,.7,nt);fees=[]
    for r in routes:
        gg=[];er=0
        for h in hs:
            w,e=resix(scene,h,blend(c,h),y+blend(r,h),False);t=w[:,1:3];gg.append(t@t.swapaxes(1,2));er=max(er,e)
        g=np.asarray(gg);mu=g[::2].mean(0)
        fees.append(dict(two_time=two_time(g),reference_initial=relative(g,g[0]),reference_mean=relative(g,mu),fixed_shape_center=spectral_center(g),
                         max_inverse_residual=er))
    baseline=[]
    for h in hs:
        t=scene.six(h,y)[:,1:3];baseline.append(t@t.swapaxes(1,2))
    return fees,two_time(np.asarray(baseline))

def main():
    def read(n):return np.load(next(pathlib.Path('.').rglob(n)))
    z=read('repaired-whole-torus-after-strict-localized-world-fields.npz')
    f=read('whole-torus-coupled-period-pressure-and-rolling-update.npz');scene=Current(z,f)
    report=[];final=None
    for n,m,nt in ((65,33,17),(97,49,33)):
        ci,md,H=fields(scene,n,m,nt);ci,proof=positive(ci);cf=ci/Q
        routes,screen,ie=translations(scene,cf)
        if len(routes)>2 and np.array_equal(routes[1],routes[2]):
            routes=routes[:2];screen[1]['same_path_as_unconstrained']=True
        fees,raw_log=audit(scene,cf,routes,104,43,2*nt-1)
        measured=[]
        for route in routes:
            yy=grid(16,4);w0,_=resix(scene,0,cf[0],yy,False);wt,_=resix(scene,.7,cf[-1],yy+route[-1],False)
            i0,i1=np.triu_indices(len(yy),1);dd=abs(pdist(wt[:,0])-pdist(w0[:,0]))/2;k=dd.argmax()
            measured.append(dict(value=float(dd[k]),material=[yy[i0[k]].tolist(),yy[i1[k]].tolist()]))
        ids=[j for j in range(len(routes)) if measured[j]['value']>2.86]
        pick=min(ids,key=lambda i:fees[i]['two_time']) if ids else 0
        report.append(dict(chart=[n,m,nt],det_integer_unit=Q**2,positive_attempts=proof,
            original_harmonic_min_jac=min(md),translation_options=screen,material_values=measured,
            residuals=fees,unaltered_material_log=raw_log,chosen=pick,lift_inverse_error=ie,period_range=(H.max(0)-H.min(0)).tolist()))
        print('CHART '+json.dumps(report[-1],separators=(',',':')),flush=True)
        final=(ci,routes[pick])
    ci,r=final;cf=ci/Q;hs=np.linspace(0,.7,57);y=grid(96,32);six=[]
    for h in hs:
        w,_=resix(scene,h,blend(cf,h),y+blend(r,h))
        six.append(w.reshape(96,32,6,3))
    # Verify the true inverse-composed Hessian against finite differences of
    # the actual positioned embedding at a nongrid material/time station.
    h=.393;cc=blend(cf,h);yy=np.array([[.32451,.76721]])+blend(r,h)
    w,_=resix(scene,h,cc,yy);fd=[]
    for step in (.001,.00035,.00012):
        dirs=np.array([[1.,0.],[0.,1.],[1.,1.]])
        a,_=resix(scene,h,cc,yy+step*dirs,False);b,_=resix(scene,h,cc,yy-step*dirs,False)
        target=np.array([w[0,3],w[0,5],w[0,3]+2*w[0,4]+w[0,5]])
        fd.append([step,float(np.max(abs((a[:,0]+b[:,0]-2*w[0,0])/step**2-target)))])
    np.savez_compressed('complete-positive-harmonic-chart-material-movie.npz',world_six=np.asarray(six),
        phase=hs,canonical_labels=y,chart_integer=ci,chart_unit=Q,shift=r,report_fd=np.asarray(fd))
    with open('whole-positive-charts-and-physical-macro.json','w') as fp:json.dump(dict(layouts=report,fd=fd),fp)
    print('RESULT '+json.dumps(dict(layouts=report,fd=fd),separators=(',',':')))
if __name__=='__main__':main()
