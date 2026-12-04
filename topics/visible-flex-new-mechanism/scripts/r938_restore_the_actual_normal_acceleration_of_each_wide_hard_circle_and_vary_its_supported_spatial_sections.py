"""Change the true normal curvature on two rolling circles, and add supported elliptic sections in their common interior."""
import numpy as np
import r938_solve_for_one_spatial_support_between_the_two_wide_gauss_rims_in_homogeneous_longitude_coordinates as S
import r938_keep_the_two_registered_support_rims_by_a_continuous_angular_maximum_and_invert_the_actual_spatial_height as C
import r938_restore_the_actual_two_transverse_jets_on_a_thick_wide_support_using_a_positive_boundary_register_and_two_moments as J

def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.linalg.norm(a,axis=-1)
def unit(a):return a/np.maximum(norm(a),1e-18)[:,None]
def fjet(q,x):
    d=x-x.val()
    return S.Jet.scalar(q(x.val()))+d*q(x.val(),nu=1)+d*d*(q(x.val(),nu=2)/2)
def combine(six):
    X,T,U,A,M,D=six;V=unit(np.cross(U,T));E=dot(T,T);F=dot(T,U);G=dot(U,U)
    det=np.maximum(norm(np.cross(U,T))**2,1e-30)
    a,m,b=(-dot(V,j) for j in (A,M,D));h=(a*G-2*m*F+b*E)/(2*det);k=(a*b-m*m)/det
    root=np.sqrt(np.maximum(0,h*h-k))
    return V,h-root,h+root
class RimNormal:
    def __init__(self,curve,co,r,n,width,rr):
        self.curve=curve;self.r=r;self.w=width
        u=S.tau*np.arange(n)/n;parts=[]
        for i in range(0,n,256):parts.append(S.sample(co,u[i:i+256]))
        P,T,U,A,M,D=np.concatenate(parts,axis=1);N=unit(np.cross(U,T))
        raw=np.cross(D,T)+np.cross(U,M)
        Nu=(raw-dot(raw,N)[:,None]*N)/norm(np.cross(U,T))[:,None]
        Cu=U-r*Nu;B=np.cross(unit(Cu),N)
        jac=np.stack((U,r*B),axis=-1);k,b=np.einsum('nij,nj->ni',np.linalg.pinv(jac),T).T
        if np.min(abs(b))<.02 or np.max(norm(T-jac[:,:,0]*k[:,None]-jac[:,:,1]*b[:,None]))>2e-6:raise ValueError('Degenerate canal parameter at original rim')
        acu=(dot(N,A)-k*k*dot(N,D)+2*r*k*b*dot(Nu,B)+r*b*b)/(b*b)
        self.frame=[S.interp(u,z) for z in B.T];self.ac=S.interp(u,acu)
        core=object.__new__(J.Splice);core.width=width;core.ratio=rr
        from numpy.polynomial import Polynomial
        z=Polynomial([0.,1.]);v=Polynomial([1.]);p=z**3*(v-z)**3
        core.chi=v-10*z**3+15*z**4-6*z**5;core.bump=[p,p*z]
        moment=lambda f,k:(f*z**k).integ()(1.)
        mat=np.array([[moment(f,k) for f in core.bump] for k in (0,1)])
        core.ctrl=np.linalg.solve(mat,-np.array([rr**(k+1)*moment(core.chi,k) for k in (0,1)]))
        core.returning=sum((a*f for a,f in zip(core.ctrl,core.bump)),Polynomial([0.]))
        self.core=core
        self.info=dict(minimum_absolute_canal_speed=float(abs(b).min()),normal_acceleration_per_squared_canal_speed=[float(acu.min()),float(acu.max())],
                       normal_collar_width=width,relative_core=rr)
    def qjet(self,N):
        curve=self.curve;n=C.vals(N);ix=curve.peaks(n)[0];q=curve.maximize(n,ix)
        U,A,B=[curve.field(q,nu=i) for i in (1,2,3)];den=dot(n,A);d0=C.vals(N,1,0);d1=C.vals(N,0,1)
        dq=[-dot(v,U)/np.minimum(den,-1e-14) for v in (d0,d1)]
        data={(0,0):q,(1,0):dq[0],(0,1):dq[1]}
        for a,b,power in [(0,0,(2,0)),(0,1,(1,1)),(1,1,(0,2))]:
            phi=dot(C.vals(N,*power),U)+dot((d0,d1)[a],A)*dq[b]+dot((d0,d1)[b],A)*dq[a]+dot(n,B)*dq[a]*dq[b]
            data[power]=-phi/np.minimum(den,-1e-14)/(2 if a==b else 1)
        return S.Jet(data)
    def correction(self,N):
        q=self.qjet(N);B=[fjet(s,q) for s in self.frame];v=C.dotj(B,N);vx=v.val()
        t=np.abs(vx)/self.w
        # Even extension is C2; the first derivative vanishes at the hard circle.
        val=self.core.kernel(t,0);dv=np.sign(vx)*self.core.kernel(t,1);dd=self.core.kernel(t,2)
        j=v-vx
        return (S.Jet.scalar(val)+j*dv+j*j*(dd/2))*fjet(self.ac,q)
class Crown(C.Model):
    def __init__(self,base,ends,curves,opt,recipe):
        super().__init__(base,curves,recipe);self.corner=[RimNormal(c,v,self.r,opt['normal_angles'],opt['canal_width'],opt['canal_core_fraction']) for c,v in zip(curves,ends)]
        self.normal_coefficients=None;self.windows=opt['direction_windows'];self.modes=opt['direction_modes']
        self.fixed=bool(recipe.get('normal_restore',True));self.info.update(normal_corrections=[c.info for c in self.corner])
        u=S.tau*np.arange(opt['section_hard_angles'])/opt['section_hard_angles'];orig=[]
        for co in ends:
            X,T,U,*_=S.sample(co,u);N=unit(np.cross(U,T));orig.append((X-self.r*N,N))
        self.sections=[]
        for z,ratio,size in recipe.get('sections',[]):
            b=recipe['section_width'];bound=[]
            for center,N in orig:
                foot=np.hypot(ratio*N[:,0],N[:,1])
                bound.append(np.min((dot(N,center)-z*N[:,2]-2.2*b)/np.maximum(foot,1e-12)))
            bound.append(np.sqrt(max(0.,opt['center_limit']**2-z**2))/max(1.,ratio))
            rad=size*min(bound)
            if rad<=0:continue
            self.sections.append([float(z),float(ratio*rad),float(rad),float(b)])
        self.info['inserted_horizontal_sections']=self.sections
    def block(self,x,a):
        _,_,six=super().block(x,a);N,_=self.normal(x,a)
        Xj=J.vector_jet(six);Cj=[j-self.r*b for j,b in zip(Xj,N)];xt=S.Jet({(0,0):x,(1,0):np.ones_like(x)})
        for z,rx,ry,b in self.sections:
            den=(rx*rx*N[0]*N[0]+ry*ry*N[1]*N[1])**.5
            sec=[N[0]*(rx*rx)*(den**-1),N[1]*(ry*ry)*(den**-1),S.Jet.scalar(z+np.zeros(len(x)))]
            Cj,_=C.mix(Cj,sec,N,b)
        Xj=[v+self.r*n for v,n in zip(Cj,N)]
        if self.fixed:
            w=S.Jet.scalar(np.zeros(len(x)))
            for side,body in enumerate(self.corner):
                d=xt if side==0 else 1-xt
                mask=d.val()<.19
                if np.any(mask):
                    sub=tuple(S.Jet({k:np.broadcast_to(v,x.shape)[mask] for k,v in n.c.items()}) for n in N)
                    short=body.correction(sub);delta={}
                    for k,v in short.c.items():
                        y=np.zeros(len(x));y[mask]=v;delta[k]=y
                    z=(d-.09)*10;t=C.select(z.val()<=0,0.,C.select(z.val()>=1,1.,z))
                    chi=1-t**3*(10-15*t+6*t*t)
                    w=w+S.Jet(delta)*chi
            Xj=[q+w*n for q,n in zip(Xj,N)]
        if self.normal_coefficients is not None:
            displacement=S.Jet.scalar(np.zeros(len(x)))
            for (lo,hi),row in zip(self.windows,self.normal_coefficients,strict=True):
                t=(xt-lo)*(1/(hi-lo));t=C.select(t.val()<=0,0.,C.select(t.val()>=1,1.,t))
                window=64*t**3*(1-t)**3
                for m,coef in zip(self.modes,row,strict=True):
                    displacement=displacement+window*S.trig_jet(a,m)*coef
            Xj=[q+displacement*n for q,n in zip(Xj,N)]
        out=J.arr(Xj)
        V,l,h=combine(out);center=out[0]-self.r*V
        Q=np.zeros((len(x),2,2))
        for i,k in enumerate((l,h)):
            good=abs(k)>1e-12;Q[:,i,i]=np.where(good,1/np.where(good,k,1)-self.r,np.nan)
        return Q,center,out
    def fast_height(self,x,a,t0,dt):
        # Inverting the old chart is enough to register a different image, but the true-height chart requires the same whole field.
        if self.normal_coefficients is not None:return self.geometry(x,a)[2][0,:,2]
        if not self.sections and not self.fixed:return super().fast_height(x,a,t0,dt)
        th=t0+dt*x;ct=np.cos(th);n=np.stack((ct*np.cos(a),ct*np.sin(a),np.sin(th)),axis=1);vals=[];ids=[]
        for curve in self.circles:
            q,k,gap=curve.peaks(n);u=curve.maximize(n,q);p=curve.field(u);close=gap<1.15*self.within+5e-4
            if close.any() and self.within>0:
                b=curve.fast(n[close],k[close]);p[close]=C.fastmix(p[close],b,n[close],self.within)
            vals.append(p);ids.append(u)
        A=C.fastmix(vals[0],vals[1],n,self.width)
        for z,rx,ry,b in self.sections:
            h=np.hypot(rx*n[:,0],ry*n[:,1])
            P=np.column_stack((rx*rx*n[:,0]/h,ry*ry*n[:,1]/h,np.zeros(len(x))+z))
            A=C.fastmix(A,P,n,b)
        height=A[:,2]+self.r*n[:,2]
        if self.fixed:
            for i,body in enumerate(self.corner):
                d=x if i==0 else 1-x;good=d<.19
                if not good.any():continue
                q=ids[i][good];nn=n[good];v=dot(nn,np.column_stack([s(q) for s in body.frame]))
                t=np.clip((d[good]-.09)*10,0,1);chi=1-t**3*(10-15*t+6*t*t)
                height[good]+=body.ac(q)*body.core.kernel(abs(v)/body.w,0)*chi*nn[:,2]
        return height

def normal_direction(model,data,regularity):
    """Project the measured derivative of a same-rim log energy ratio onto true normal shape changes."""
    import r938_construct_the_full_wide_annulus_from_its_vertical_or_horizontal_spatial_support_and_check_the_actual_offset_tube as world
    s,u=data['s'],data['u']
    a=world.linear_material(model,s,u)[0]
    nn=C.vals(model.normal(s,a)[0]);orient=dot(nn,data['N'])
    basis=[];cost=[]
    for lo,hi in model.windows:
        t=np.clip((s-lo)/(hi-lo),0,1);w=64*(t*(1-t))**3
        for m in model.modes:
            basis.append(w*np.cos(m*a)*orient)
            cost.append((1+m*m+1/(hi-lo)**2)**2)
    V=np.column_stack(basis);weight=data['weight']/data['weight'].sum()
    derivative=V.T@data['slope']
    matrix=(V.T*weight)@V+regularity*np.diag(cost)
    result=-np.linalg.solve(matrix,derivative);result/=max(np.sum(abs(result)),1e-20)
    return result.reshape(len(model.windows),len(model.modes)),float(derivative@result)
