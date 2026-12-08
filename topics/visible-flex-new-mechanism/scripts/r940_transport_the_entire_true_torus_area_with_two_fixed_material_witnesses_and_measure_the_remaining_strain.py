"""Evaluate the triangular area maps, a determinant-one horizontal shear, and
their inverse on both complete torus periods. All Hessian terms are retained."""
import gc,json,pathlib
import numpy as np
from scipy.ndimage import spline_filter
import r940_relabel_the_five_step_physical_torus_by_local_periodic_fields_under_all_time_relative_spectral_constraints as reg
import r940_register_the_five_step_torus_by_its_two_harmonic_coordinates_with_two_exactly_fixed_material_points as spc
import r940_price_the_intrinsic_periods_and_normalize_the_area_of_the_five_step_torus_before_relabeling_it as src
TWO=2*np.pi;Q=2**34;nodes=np.arange(-1,3);weights=np.array([1,11,11,1],float)/24
def primitive(t):
    return np.stack(((1-(1-t)**4)/24,(.75*t**4-2*t**3+4*t)/6,
                     (-.75*t**4+t**3+1.5*t**2+t)/6,t**4/24),axis=1)
def indices(t,n):
    z=t*n;i=np.floor(z).astype(np.int64)
    return i%n,z-i,(i[:,None]+nodes)%n
class Chart:
    def __init__(self,c):
        self.c=c;self.n,self.m=c.shape;self.r=c.mean(axis=1);self.area=c.mean()
        assert c.min()>0
        cy=sum(w*np.roll(c,-k,axis=1) for k,w in zip(nodes,weights))/self.m
        self.py=np.concatenate([np.zeros((self.n,1)),cy.cumsum(axis=1)[:,:-1]],axis=1)
        cx=sum(w*np.roll(self.r,-k) for k,w in zip(nodes,weights))/self.n
        self.px=np.r_[0.,cx.cumsum()[:-1]]
    def marginal(self,x):
        i,t,k=indices(x,self.n);a=self.r[k];w=spc.cubic(t)
        return np.floor(x)+(self.px[i]+np.einsum('pi,pi->p',primitive(t),a)/self.n)/self.area,np.einsum('pi,pi->p',w,a)
    def val(self,x,y,need=False):
        n,m=self.n,self.m;i,s,k=indices(x,n);j,t,l=indices(y,m)
        U,V=spc.cubic(s),spc.cubic(t);D=spc.derivatives(s)*n
        K=self.c[k[:,:,None],l[:,None,:]];r=self.r[k]
        uy=self.py[k,j[:,None]]+np.einsum('pj,pij->pi',primitive(t),K)/m
        f=lambda a,b:np.einsum('pi,pi->p',a,b)
        g=lambda a,b:np.einsum('pi,pj,pij->p',a,b,K,optimize=True)
        rr=f(U,r);M=np.floor(x)+(self.px[i]+f(primitive(s),r)/n)/self.area
        C=f(U,uy)/rr;rho=g(U,V)
        om=TWO*(x-1/8)
        W=np.stack((M,np.floor(y)+C+(1-np.cos(om))/4),axis=1)
        if not need:return W,rho/rr
        rp=f(D,r);rpp=f(spc.seconds(s)*n*n,r)
        cx=(f(D,uy)-C*rp)/rr;cy=rho/rr
        cxx=(f(spc.seconds(s)*n*n,uy)-C*rpp-2*cx*rp)/rr
        cxy=(g(D,V)-cy*rp)/rr;cyy=g(U,spc.derivatives(t)*m)/rr
        J=np.zeros((len(x),2,2));JJ=np.zeros((len(x),3,2))
        J[:,0,0]=rr/self.area;J[:,0,1]=cx+TWO*np.sin(om)/4;J[:,1,1]=cy
        JJ[:,0,0]=rp/self.area;JJ[:,0,1]=cxx+TWO*TWO*np.cos(om)/4
        JJ[:,1,1]=cxy;JJ[:,2,1]=cyy
        return W,J,JJ
    def invert(self,Z):
        # The torus lifts have degree one in each individual monotone variable.
        lo=np.floor(Z[:,0]);hi=lo+1;s=Z[:,0].copy()
        for _ in range(15):
            w,rho=self.marginal(s);err=Z[:,0]-w
            lo=np.where(err>=0,s,lo);hi=np.where(err<=0,s,hi)
            v=s+err/(rho/self.area);s=np.where((v>=lo)&(v<=hi),v,(lo+hi)/2)
        if np.max(abs(self.marginal(s)[0]-Z[:,0]))>3e-11:
            for _ in range(38):
                s=(lo+hi)/2;v=self.marginal(s)[0]
                lo=np.where(v<=Z[:,0],s,lo);hi=np.where(v>=Z[:,0],s,hi)
            s=(lo+hi)/2
        y0=Z[:,1]-(1-np.cos(TWO*(s-1/8)))/4
        lo=np.floor(y0);hi=lo+1;y=y0.copy()
        for _ in range(15):
            w,dy=self.val(s,y);err=Z[:,1]-w[:,1]
            lo=np.where(err>=0,y,lo);hi=np.where(err<=0,y,hi)
            v=y+err/dy;y=np.where((v>=lo)&(v<=hi),v,(lo+hi)/2)
        if np.max(abs(self.val(s,y)[0][:,1]-Z[:,1]))>3e-11:
            for _ in range(38):
                y=(lo+hi)/2;w=self.val(s,y)[0][:,1]
                lo=np.where(w<=Z[:,1],y,lo);hi=np.where(w>=Z[:,1],y,hi)
            y=(lo+hi)/2
        return np.stack((s,y),axis=1)
def material(ch0,ch,x):
    z,J,H=ch0.val(*x.T,need=True);d=ch.marginal(spc.marks[:,0])[0]-ch0.marginal(spc.marks[:,0])[0]
    phi=TWO*z[:,1];a=d[0]-d[1];z[:,0]+=d[1]+a*(1+np.cos(phi))/2
    fd=-np.pi*a*np.sin(phi);fdd=-2*np.pi**2*a*np.cos(phi)
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):H[:,k,0]+=fd*H[:,k,1]+fdd*J[:,i,1]*J[:,j,1]
    J[:,:,0]+=fd[:,None]*J[:,:,1]
    y=ch.invert(z);v,A,B=ch.val(*y.T,need=True);inv=np.linalg.inv(A)
    D=J@inv;HS=[]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        a,b=D[:,i,0],D[:,i,1];c,d=D[:,j,0],D[:,j,1]
        h=H[:,k]-(a*c)[:,None]*B[:,0]-(a*d+b*c)[:,None]*B[:,1]-(b*d)[:,None]*B[:,2]
        HS.append(np.einsum('pi,pij->pj',h,inv))
    return y,D,np.stack(HS,axis=1),float(np.max(abs(z-v)))
def six(scene,h,y,D,H,factor):
    L=np.array([scene.L,TWO]);z=y*L
    W=factor*np.concatenate([scene.six(h,z[k:k+3072,0],z[k:k+3072,1]) for k in range(0,len(z),3072)])
    node=D*L[None,None,:]/L[None,:,None];F=node@W[:,1:3]
    out=[W[:,0],F[:,0],F[:,1]]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1))):
        a,b=node[:,i,0],node[:,i,1];u,v=node[:,j,0],node[:,j,1]
        acceleration=H[:,k]*L[None,:]/(L[i]*L[j])
        out.append((a*u)[:,None]*W[:,3]+(a*v+b*u)[:,None]*W[:,4]+(b*v)[:,None]*W[:,5]+np.einsum('pi,pij->pj',acceleration,W[:,1:3]))
    return np.stack(out,axis=1)
def common_centers(fields):
    # H has unit determinant. Its Lorentz lift has unit positive norm, with
    # dot(H,K)=cosh(operator norm of the relative logarithm).
    import itertools
    from scipy.spatial import ConvexHull,QhullError
    fields=np.asarray(fields)
    H=fields/np.sqrt(fields[...,0]*fields[...,2]-fields[...,1]**2)[...,None]
    Y=np.stack(((H[...,0]+H[...,2])/2,(H[...,0]-H[...,2])/2,H[...,1]),axis=-1)
    flip=np.array([1.,-1.,-1.]);upper=[];lower=[];chosen=[]
    for gs,p in zip(fields.swapaxes(0,1),Y.swapaxes(0,1)):
        G=gs[:,[0,1,1,2]].reshape(-1,2,2);dirs=p*flip;D=dirs@p.T;i,j=np.unravel_index(D.argmax(),D.shape)
        pair=p[i]+p[j];pair=pair/np.sqrt(pair@(flip*pair))
        if (dirs@pair).max()<=np.sqrt((1+D[i,j])/2)+2e-12:
            c=pair
        else:
            xy=p[:,1:]/p[:,:1]
            try:kept=ConvexHull(xy).vertices
            except QhullError:kept=np.arange(len(p))
            pp=p[kept];pairs=np.array(list(itertools.combinations(range(len(pp)),2)))
            triangles=np.array(list(itertools.combinations(range(len(pp)),3)),dtype=int).reshape(-1,3)
            cs=[pair[None]]
            if len(pairs):
                v=pp[pairs[:,0]]+pp[pairs[:,1]];v/=np.sqrt(np.sum(v*v*flip,axis=1))[:,None];cs.append(v)
            if len(triangles):
                x,y,z=pp[triangles[:,0]],pp[triangles[:,1]],pp[triangles[:,2]]
                v=np.cross((x-y)*flip,(x-z)*flip);norm=np.sum(v*v*flip,axis=1)
                ok=norm>1e-22;v=v[ok]/np.sqrt(norm[ok])[:,None]
                if len(v):cs.append(v*np.sign(v[:,:1]))
            v=np.vstack(cs);c=v[np.argmin((v@dirs.T).max(axis=1))]
        C=np.array([[c[0]+c[1],c[2]],[c[2],c[0]-c[1]]]);ic=np.linalg.inv(np.linalg.cholesky(C))
        v=np.linalg.eigvalsh(ic@G@ic.T);l=v.min();u=v.max();chosen.append(C*(u+l)/2);upper.append((u-l)/(u+l))
        iv=np.linalg.inv(np.linalg.cholesky(G));e=np.linalg.eigvalsh(iv[:,None]@G[None]@iv[:,None].swapaxes(-1,-2));k=e.max();lower.append((k-1)/(k+1))
    return np.array(chosen),np.asarray(lower),np.asarray(upper)
def check_jets():
    n,m=12,8;s,t=np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij')
    c0=Chart(1+.17*np.cos(TWO*s)+.08*np.sin(TWO*t)+.03*np.cos(TWO*(s+t)))
    c1=Chart(1+.21*np.sin(TWO*s)-.13*np.cos(TWO*t)-.05*np.sin(TWO*(s-2*t)))
    p=np.array([[.1941,.1863],[.3485,.6723],[.6891,.3721],[.9023,.7322]])
    y,D,H,e0=material(c0,c1,p);d=1e-5;first=[];second=[]
    for j in range(2):
        q=np.zeros(2);q[j]=d
        a,ad,_x,_y=material(c0,c1,p+q);b,bd,_x,_y=material(c0,c1,p-q)
        first.append(np.max(abs((a-b)/(2*d)-D[:,j])))
        for k in range(2):
            idx=0 if j+k==0 else 2 if j+k==2 else 1
            second.append(np.max(abs((ad[:,k]-bd[:,k])/(2*d)-H[:,idx])))
    J0=c0.val(*p.T,need=True)[1];J1=c1.val(*y.T,need=True)[1]
    determinant=float(np.max(abs(np.linalg.det(D)*np.linalg.det(J1)-np.linalg.det(J0))))
    assert max(first)<2e-6 and max(second)<2e-5 and determinant<1e-11
    return dict(first=float(max(first)),second=float(max(second)),determinant=determinant)
def main():
    derivative_test=check_jets()
    print('INDEPENDENT JETS',derivative_test,flush=True)
    b=np.load(next(pathlib.Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    P=reg.pa.bsh.prep(384,12288);scene=reg.Scene(b,P);hs=np.linspace(0,.7,29);checks=[];fin={}
    for n,m in ((64,32),(128,64)):
        x=spc.grid(110,43);allg=[];errs=[];jacmin=1.;arr=[];Ws=[];target=[];init=None
        for j,h in enumerate(hs):
            W=src.data(scene,h,n,m)
            g=W[:,:,1:3]@W[:,:,1:3].swapaxes(-1,-2)
            rho=scene.L*TWO*np.sqrt(np.linalg.det(g));filtered=spline_filter(rho,order=3,mode='grid-wrap')
            w=1.
            while np.min(rho+w*(filtered-rho))<rho.min()/4:w*=.5
            ctrl=np.rint((rho+w*(filtered-rho))*Q).astype(np.int64)
            # Positive controls fix a complete positive spatial density. Their interpolation
            # in time by the continuous convex quintic preserves this lower bound.
            assert np.min(ctrl)>0;ch=Chart(ctrl/Q);arr.append(ctrl);area=ch.area
            if j==0:init=ch
            scale=np.sqrt(init.area/area)
            y,D,H,err=material(init,ch,x);jlo=np.linalg.det(D).min();jacmin=min(jacmin,float(jlo))
            eps=float(np.max(abs(material(init,ch,spc.marks)[0]-spc.marks)))
            true=six(scene,h,y,D,H,scale);G=true[:,1:3]@true[:,1:3].swapaxes(-1,-2)
            if j==0:d0=np.linalg.det(G)
            errs.append([float(np.max(abs(np.linalg.det(G)/d0-1))),err,eps])
            allg.append(G[:,(0,0,1),(0,1,1)])
            if n==128 and j in (0,len(hs)//2,len(hs)-1):Ws.append(true)
        log,_=reg.pa.pair_extrema(np.array(allg));centers,lo_cert,hi_cert=common_centers(allg)
        checks.append(dict(independent_derivative_test=derivative_test,quad=[n,m],sample=[110,43],times=len(hs),finite_best_common_relative_bracket=[float(lo_cert.max()),float(hi_cert.max())],
            pairwise_log=float(log.max()),minimum_jac=jacmin,
            maximum_det_relative_error=float(np.max(np.array(errs)[:,0])),maximum_inverse_error=float(np.max(np.array(errs)[:,1])),
            maximum_mark_error=float(np.max(np.array(errs)[:,2])),min_control=int(np.min(arr))))
        print('DENSITY',checks[-1],flush=True)
        if n==128:fin=dict(integer_controls=np.asarray(arr),three_spatial_six=np.asarray(Ws),material_coordinates=x,unit=Q,phase=hs,
                           true_finite_centers=centers,finite_lower=lo_cert,finite_upper=hi_cert)
    np.savez_compressed('two-mark-triangular-area-map-on-the-entire-five-step-physical-torus.npz',**fin)
    with open('area-transport-with-two-fixed-marks-and-the-remaining-gram-error.json','w') as fp:json.dump(checks,fp)
    print('RESULT '+json.dumps(checks,separators=(',',':')))
if __name__=='__main__':main()
