"""Change a wide annulus using a cylindrical level function and the Hessian along cross-height chords."""
import numpy as np
from scipy.optimize import linprog
import r938_change_the_full_horizontal_curvature_numerator_and_the_two_true_spatial_bends_of_the_same_ring_fifty_wide_annulus as paid
from r938_bound_the_complete_wide_surface_by_an_origin_ball_with_a_positive_horizontal_radius_and_two_unchanged_hard_rims import Controls,cartesian,cylindrical,function,inverse,product
P=paid.P

class LevelSurface:
    """At fixed height and azimuth the new radius is A/H. Both A and H are affine in the unknowns."""
    def __init__(self,parent,control,options):
        self.parent=parent;self.control=control;self.world=parent.world
        self.controls=Controls(options['level_knots'],options['level_degree'])
        self.size=self.controls.size+2
    def prepare(self,x,phi):
        x,phi=np.broadcast_arrays(x,phi)
        radius,z,er,et=cylindrical(self.parent.out(x,phi,self.control),phi)
        q=inverse(radius);one=np.zeros_like(q);one[0]=1
        t=np.tanh(z[0]-.7);p=1-t*t
        g=function(z,t,p,-2*t*p)
        gauge=np.stack((g,product(g,g)))
        fields=np.concatenate((self.controls.columns(x,phi),gauge))
        h=np.moveaxis(product(q[:,None,:],np.moveaxis(fields,1,0)),0,1)
        return q,h,gauge,z,er,et
    def evaluate(self,data,c,der=False):
        q,cols,gauge,z,er,et=data
        if np.max(abs(c[:-2]))>.381 or np.max(abs(c[-2:]))>.181:
            raise ValueError('The positive denominator control box was crossed')
        a=np.tensordot(c[-2:],gauge,axes=1);a[0]+=1
        inv=inverse(q+np.tensordot(c,cols,axes=1));r=product(a,inv)
        X=cartesian(r,er,et);X[:,:,2]=z
        if not der:return X
        dc=-np.moveaxis(product(product(r,inv)[:,None,:],np.moveaxis(cols,1,0)),0,1)
        dc[-2:]+=np.moveaxis(product(inv[:,None,:],np.moveaxis(gauge,1,0)),0,1)
        return X,cartesian(dc,er,et)
    def out(self,x,u,c):return self.evaluate(self.prepare(x,u),c)

def fixed(v,z):
    """Return value, z, phi, zz, zphi and phiphi in the independent physical variables."""
    if np.min(z[1])<=0:raise ValueError('Height is not strictly increasing')
    a=-z[2]/z[1];az2=-(z[5]+2*a*z[4]+a*a*z[3])/z[1]
    vz=v[...,1,:]/z[1]
    return np.stack((v[...,0,:],vz,v[...,2,:]+a*v[...,1,:],
         (v[...,3,:]-vz*z[3])/z[1]**2,
         (v[...,4,:]+a*v[...,3,:]-vz*(z[4]+a*z[3]))/z[1],
         v[...,5,:]+2*a*v[...,4,:]+a*a*v[...,3,:]+az2*v[...,1,:]),axis=-2)

def level_coefficients(fit,x,phi):
    HH=[];AA=[]
    for group in np.array_split(np.arange(len(x)),max(1,(len(x)+31)//32)):
        q,h,gauge,z,_,_=fit.prepare(x[group],phi[group])
        h=np.concatenate((q[None],h));a=np.zeros_like(h);a[0,0]=1;a[-2:]=gauge
        HH.append(fixed(h,z));AA.append(fixed(a,z))
    return np.concatenate(HH,axis=-1),np.concatenate(AA,axis=-1)

class Chords:
    def __init__(self,fit,c,radius,options,offset):
        self.fit=fit
        ns,na,keep=options['chord_mesh'];xs=np.linspace(.015,.985,ns)
        angles=2*np.pi*(np.arange(na)+offset)/na
        f=np.stack([fit.out(np.full_like(angles,x),angles,c) for x in xs],axis=1).reshape(6,-1,3)
        normal=np.cross(f[2],f[1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        X=f[0];phi=np.tile(angles,ns);xall=np.repeat(xs,na)
        picked=[]
        for i,origin in enumerate(X):
            diff=X-origin;d2=np.sum(diff*diff,axis=1)
            ids=np.where((d2>.025**2)&(d2<(2*radius)**2)&(abs(diff[:,2])>.04))[0]
            if not len(ids):continue
            score=abs(diff[ids]@normal[i])/d2[ids]
            picked.extend((i,j) for j in ids[np.argsort(score)[-keep:]])
        if not picked:raise ValueError('No cross-height short chords')
        i,j=np.array(picked).T;t=np.array([.2,.5,.8])
        mid=X[i,None,:]*(1-t[None,:,None])+X[j,None,:]*t[None,:,None]
        rr=np.linalg.norm(mid[:,:,:2],axis=2);theta=np.arctan2(mid[:,:,1],mid[:,:,0]).ravel()
        # Only the height traces are needed to invert this coordinate, before developing the selected jets.
        groups=np.array_split(theta,max(1,(len(theta)+95)//96))
        zs=np.concatenate([fit.world.P.read(arg)[0][0] for arg in groups])
        ze=np.concatenate([fit.world.Q.read(arg)[0][0] for arg in groups])
        xx=((mid[:,:,2].ravel()-zs)/(ze-zs)).reshape(-1,len(t))
        use=np.all((xx>=0)&(xx<=1),axis=1);self.skipped=int(np.count_nonzero(~use))
        i=i[use];j=j[use];xx=xx[use];theta=theta.reshape(-1,len(t))[use];rr=rr[use]
        if not len(i):raise ValueError('No interior cross-height chords')
        ids,source=np.unique(i,return_inverse=True)
        self.Hs,self.As=level_coefficients(fit,xall[ids],phi[ids])
        self.rs=np.linalg.norm(X[ids,:2],axis=1)
        hh,aa=level_coefficients(fit,xx.ravel(),theta.ravel());self.src=np.repeat(source,len(t))
        self.i=i;self.j=j;self.theta=theta;self.xx=xx;self.X=X
        pad=options['radial_box'];self.rsrange=[self.rs-pad,self.rs+pad]
        self.profile=[]
        for radial in ((rr-pad).ravel(),(rr+pad).ravel()):
            for denom in ((rr-pad).ravel(),(rr+pad).ravel()):
                if min(radial.min(),denom.min())<=0:raise ValueError('A short chord hits the axis')
                # Only these four distinct entries of the symmetric 3x3 matrix are nonzero.
                self.profile.append(np.stack((hh[:,1],(hh[:,0]+hh[:,5])/denom,hh[:,4],radial*hh[:,3]-aa[:,3]),axis=-1))
    def gradients(self,rs):
        return np.stack((self.Hs[:,0],self.Hs[:,2],rs*self.Hs[:,1]-self.As[:,1]),axis=-1)
    def assess(self,c,radius,columns=False):
        k=np.r_[1.,c];center=np.einsum('i,inj->nj',k,self.gradients(self.rs))
        ref=center/np.linalg.norm(center,axis=1)[:,None]
        G=np.stack([np.einsum('inc,nc->in',self.gradients(r),ref) for r in self.rsrange])
        gval=np.einsum('i,bin->bn',k,G);choice=gval.argmin(axis=0)
        lin=G[choice,:,np.arange(len(choice))].T
        m=lin.T@k
        if m.min()<=0:raise ValueError('The oriented source gradient lower plane became nonpositive')
        src=self.src;allv=[];allj=[]
        for coeff in self.profile:
            z=np.einsum('i,inj->nj',k,coeff);M=np.zeros((len(z),3,3))
            M[:,0,2]=M[:,2,0]=z[:,0];M[:,1,1]=z[:,1];M[:,1,2]=M[:,2,1]=z[:,2];M[:,2,2]=z[:,3]
            eig,V=np.linalg.eigh(M)
            for sign,index in ((-1,0),(1,2)):
                value=radius*sign*eig[:,index]/m[src];allv.append(value)
                if columns:
                    take=np.argsort(-value)[:70];a,b,d=V[take,:,index].T
                    ray=np.stack((2*a*d,b*b,2*b*d,d*d),axis=-1)
                    mat=np.einsum('inj,nj->in',coeff[1:,take],ray)
                    # Both source-radius endpoints contribute affine cuts with fixed current normalization.
                    for gb,gv in zip(G,gval):
                        slope=(radius*sign*mat-gb[1:,src[take]])/m[src[take]]
                        residual=1+(radius*sign*eig[take,index]-gv[src[take]])/m[src[take]]
                        allj.extend(zip(residual,slope.T))
        return dict(maximum=float(np.max(allv)),minimum_gradient_bound=float(m.min()),cross_height_pairs=len(self.i),
                    outside_pairs=self.skipped,chord_sites=len(self.src),radius_box_corners=4),allj

def direction(c,site,mark,hard,k0,prof,state,chords,opts):
    _,sp=P.old.stats(site,c,hard,k0,True);_,mr=P.old.metric(mark,c,prof,state,True)
    f,g,rows,balls,rad=sp;n=len(c);num=n+4;A=[];b=[]
    def ep(values,grad,family):
        mat=np.zeros((len(values),num));mat[:,:n]=grad;mat[:,n+family]=-1;A.append(mat);b.append(-np.array(values))
    vals,grads=zip(*rows);ep(vals,np.stack(grads),0)
    if balls:
        vals,grads=zip(*balls);ep(1+6*np.asarray(vals),6*np.stack(grads),1)
    e,J=mr
    for sign in (-1,1):
        v=sign*e.ravel();ix=np.argsort(-v)[:420];ep(v[ix],sign*J.reshape(-1,n)[ix],2)
    actual,planes=chords.assess(c,rad,True)
    vals,grads=zip(*planes);ep(vals,np.stack(grads),3)
    tr=P.diam.trust_rows(f,g,opts['trust'],opts['trust_rows'])
    tr=np.pad(tr,((0,0),(0,4)));A.extend((tr,-tr));b.extend((np.ones(len(tr)),np.ones(len(tr))))
    limit=opts['limit'];cap=np.r_[np.full(n-2,.38),.18,.18]
    lower=np.maximum(-limit,-cap-c);upper=np.minimum(limit,cap-c)
    sol=linprog(np.r_[np.zeros(n),opts['weights']],A_ub=np.vstack(A),b_ub=np.concatenate(b),
                bounds=list(zip(lower,upper))+[(0,None),(1,None),(0,None),(0,None)],method='highs')
    if not sol.success:raise ValueError(sol.message)
    ds=sol.x[:n];jets,fraction=P.diam.fit.trust(f,np.tensordot(ds,g,axes=1),opts['trust'])
    return ds*fraction,dict(chords=actual,rows=sum(map(len,b)),columns=n,epigraph=sol.x[n:].tolist(),
                            trust_scale=float(fraction),jet=jets)
