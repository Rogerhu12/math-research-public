"""Allow all three components of one comparison tensor and both coordinates
of the global material registration. Eliminate the endpoint interpolation
constraints at the exact binary positions of the seventeen material marks."""
from pathlib import Path
from fractions import Fraction
import json
import numpy as np
from scipy.linalg import qr
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,hstack
from scipy.spatial import cKDTree
from actual_bowl_harmonic_atlas import LocalWorld
from coupled_broad_physical_world_and_density import Fields,broad_patch,density_basis
from moving_quadratic_world_recovery import bowl
from registered_period_return import lift_inverse,patches,spline,mix
from wide_physical_endpoints import time_pair
from canonical_joint_normal import material,report
from period_focal_repair import CAP


def cardinal(q,n):
    x=(q%1)*n;i=np.floor(x).astype(int);u=x-i
    val=np.array([(1-u)**3,3*u**3-6*u*u+4,-3*u**3+3*u*u+3*u+1,u**3]).T/6
    der=np.array([-3*(1-u)**2,9*u*u-12*u,-9*u*u+6*u+3,3*u*u]).T*n/6
    return (i[:,None]+np.arange(-1,3))%n,val,der


def spatial(u,sh,need_grad=True):
    n,m=sh;ix,ax,dx=cardinal(u[:,0],n);iy,ay,dy=cardinal(u[:,1],m)
    idx=(ix[:,:,None]*m+iy[:,None,:]).reshape(-1,16)
    def expand(x,y):
        z=np.zeros((len(u),n*m))
        np.put_along_axis(z,idx,(x[:,:,None]*y[:,None,:]).reshape(-1,16),axis=1)
        return z
    return (expand(ax,ay),expand(dx,ay),expand(ax,dy)) if need_grad else expand(ax,ay)


def rational_values(x,n):
    q=Fraction(float(x))%1*n;i=q.numerator//q.denominator;v=q-i
    return [((i+j-1)%n,w/6) for j,w in enumerate(((1-v)**3,3*v**3-6*v*v+4,-3*v**3+3*v*v+3*v+1,v**3))]


def exact_elimination(points,shape):
    n,m=shape;a=[]
    for x,y in points:
        row=[Fraction(0)]*(n*m)
        for i,u in rational_values(x,n):
            for j,v in rational_values(y,m):row[i*m+j]=u*v
        a.append(row)
    _,_,order=qr(np.array(a,float),pivoting=True,mode='economic')
    pivot=order[:len(a)];free=order[len(a):]
    M=[[row[i] for i in pivot]+[-row[i] for i in free] for row in a]
    for j in range(len(a)):
        k=next((i for i in range(j,len(a)) if M[i][j]),None)
        if k is None:raise ArithmeticError('terminal material rank')
        M[j],M[k]=M[k],M[j];scale=M[j][j];M[j]=[v/scale for v in M[j]]
        for k in range(len(a)):
            if k==j or not M[k][j]:continue
            d=M[k][j];M[k]=[x-d*y for x,y in zip(M[k],M[j])]
    Z=[row[len(a):] for row in M]
    if any(row[free[j]]+sum(row[i]*v[j] for i,v in zip(pivot,Z)) for row in a for j in range(len(free))):
        raise ArithmeticError('exact endpoint interpolation')
    E=np.zeros((n*m,len(free)));E[free,np.arange(len(free))]=1;E[pivot]=np.asarray(Z,float)
    return E,pivot,free,Z


def physical(f,t,x,c):
    W=f.world.physical(t,x);Y=W.copy();kd=cKDTree(W[:,0]);a=f.world.physical(t,np.vstack((f.broad,f.contact)))
    e=a[:,1].copy();e/=np.linalg.norm(e,axis=1)[:,None];n=np.cross(a[:,1],a[:,2]);n/=np.linalg.norm(n,axis=1)[:,None];v=np.cross(n,e);j=0
    for i,p in enumerate(a[:,0]):
        choices=[(.45,None),(.91,None)] if i<len(f.broad) else [(.19,e[i]),(.19,v[i]),(.19,(e[i]+v[i])/np.sqrt(2))]
        for h,d in choices:
            k=c[j];j+=1
            if not k:continue
            ids=np.asarray(kd.query_ball_point(p,h),int)
            y=broad_patch(W[ids],p,h) if d is None else bowl(W[ids],p,d,h)
            Y[ids]+=k*y[:,:,None]*n[i]
    return Y


class Base:
    def __init__(self,p):
        self.f=Fields.__new__(Fields);self.f.world=LocalWorld(p)
        self.shape=np.load(p/'broad_moving_world_fields_and_the_registered_common_positive_density_after_contact_recovery.npz')
        d=self.shape;self.f.world.parent.correction=lambda t:mix(float(t),d['affine_times'],d['affine'])
        self.f.broad,self.f.contact=d['broad_centers'],d['contact_centers']
        self.at=np.load(p/'actual_period_corrected_torus_harmonic_material_charts_and_one_positive_density.npz')
        self.f.R=patches(self.at['integer_periodic_quintic_controls'].astype(float))/(14400*2**32)
        self.f.tp,self.f.offset=self.at['times'],self.at['translations']
        self.S=patches(self.at['target_log_control'])/14400;self.B=self.at['base_tensor']
        lam,U=np.linalg.eigh(self.B);self.root=(U*np.sqrt(lam))@U.T
        self.repairfile=p/'localized_actual_focal_repair_after_the_broad_world_density_return.npz'
        self.fix=np.load(self.repairfile) if self.repairfile.exists() else None;self.fixframes={}
        sf=p/'explicit_whole_torus_similarity_and_common_scale_after_all_measured_raw_metric_and_tube_constraints.npz'
        self.sim=np.load(sf) if sf.exists() else None;self.extra_scale=0.
        if self.fix is not None and self.sim is not None:raise ArithmeticError('two different physical parents were mixed')
        self.d=d['density'];self.ka=np.array([(i,j) for i in range(4) for j in range(-3,4)
                        if 0<i*i+j*j<=10 and (i>0 or j>0)],dtype=float)*2*np.pi
        self.f.codes,self.f.weights=self.at['extra_material_coordinates'],self.at['extra_weights']
        self.f.sign=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['measures']
    def scalar(self,p):
        l,g=spline(p,self.S);th=p@self.ka.T
        co=self.d[1:len(self.ka)+1];si=self.d[len(self.ka)+1:]
        return l[:,0]+density_basis(p)@self.d+(np.log(float(self.sim['common_scale'])) if self.sim is not None else 0.),g[:,0,:]+(-np.sin(th)*co+np.cos(th)*si)@self.ka
    def taper(self,t):
        u=min(1.,max(0.,t/.026));v=min(1.,max(0.,(1-t)/.026))
        return (u*u*(3-2*u))*(v*v*(3-2*v))
    def scale(self,t):
        return float(mix(t,self.sim['time'],self.sim['scale']))+self.extra_scale*self.taper(t)
    def raw(self,t,x):
        c=mix(t,self.shape['times'],self.shape['control'])
        W=physical(self.f,t,x,c)
        if self.fix is None:return W
        if t not in self.fixframes:
            P=physical(self.f,t,self.fix['centers'],c)
            N=np.cross(P[:,1],P[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
            E=P[:,1]/np.linalg.norm(P[:,1],axis=1)[:,None];G=np.cross(N,E);angles=self.fix['angles']
            T=np.cos(angles)[:,None]*E+np.sin(angles)[:,None]*G;U=np.cross(N,T)
            w=mix(t,self.fix['time'],self.fix['control']).reshape(-1,4)
            self.fixframes[t]=[(X[0],n,h,d,k) for X,n,v,u,aa in zip(P,N,T,U,w) for h,d,k in
                zip((.14,.22,.17,.27),(v,v,u,(v+u)/np.sqrt(2)),aa) if k]
        Y=W.copy();kd=cKDTree(W[:,0])
        for P,n,h,d,k in self.fixframes[t]:
            ids=np.array(kd.query_ball_point(P,h),int)
            Y[ids]+=k*bowl(W[ids],P,d,h)[:,:,None]*n
        return Y
    def at_time(self,t,u):
        B=mix(t,self.f.tp,self.f.R);off=mix(t,self.f.tp,self.f.offset)
        x,J=lift_inverse(u+off,B)
        W=self.raw(t,x)
        T=np.linalg.solve(J.transpose(0,2,1),W[:,1:3]);return W[:,0],T@T.transpose(0,2,1)


SY=np.array([[[1.,0],[0,0]],[[0,1],[1,0]],[[0,0],[0,1]]])
def denmat(w,C):
    return np.einsum('nk,kc,cij->nij',w,C,SY)

class Site:
    def __init__(self,w,t,u,n,matsh,tgtsh,aff,A0):
        self.w=w;self.t=t;self.u=u;self.n=n;self.matsh=matsh;self.tgtsh=tgtsh;self.aff=aff
        X,G=w.at_time(t,u);area=np.mean(np.sqrt(np.linalg.det(G[:n])))
        self.A=area;self.s=w.scale(t) if w.sim is not None else (np.sqrt(A0/area) if A0 is not None else 1.)
        self.G=self.s**2*G;self.X=X*self.s
    def evaluate(self,c,P,der=False,fixed=None):
        W,Wx,Wy=self.aff;p=self.u+W@c
        J=np.eye(2)+np.stack((Wx@c,Wy@c),axis=-1)
        B,Bx,By=spatial(p,self.tgtsh)
        M=np.eye(2)+denmat(B,P);R=self.w.root
        ell,ell_d=self.w.scalar(p);l=np.exp(ell)
        h=(R@M@R)*l[:,None,None]
        A=J.transpose(0,2,1)@h@J
        if np.any(np.linalg.det(A)<=0):raise ArithmeticError('nonpositive target')
        whiten=np.linalg.inv(np.linalg.cholesky(A))
        ev,V=np.linalg.eigh(whiten@self.G@whiten.transpose(0,2,1));V=whiten.transpose(0,2,1)@V
        low=float(ev[:,0].min());hi=float(ev[:,1].max());det=float(np.linalg.det(J).min())
        if not der:return [self.t,low,hi,det]
        dh=np.stack([h*ell_d[:,ax,None,None]+(R@denmat(b,P)@R)*l[:,None,None] for ax,b in enumerate((Bx,By))],axis=1)
        dm=[];dt=[];val=[];self.last_active=[]
        for k,sg in ((0,-1),(1,1)):
            peak=sg*(ev[:,k]-1);idx=np.argsort(peak)[-14:] if fixed is None else fixed[k]
            self.last_active.append(idx)
            for i in idx:
                v=V[i,:,k];z=J[i]@v;hz=h[i]@z;dv=Wx[i]*v[0]+Wy[i]*v[1]
                scale=-sg*ev[i,k];dmat=W[i,:,None]*np.einsum('i,kij,j->k',z,dh[i],z)[None,:]+2*dv[:,None]*hz[None,:]
                zz=R@z;dtarget=B[i,:,None]*np.array([zz[0]**2,2*zz[0]*zz[1],zz[1]**2])*l[i]
                dm.append(scale*dmat);dt.append(scale*dtarget);val.append(peak[i])
        return [self.t,low,hi,det],np.array(dm),np.array(dt),np.array(val)


class Controls:
    def __init__(self,marks,shape,tshape,nt):
        self.shape=shape;self.tshape=tshape;self.n=np.prod(shape);self.tem=np.linspace(0.,1.,nt)
        self.E,self.piv,self.free,self.Z=exact_elimination(marks,shape)
        self.sizes=[0]+[self.n*2]*(nt-2)+[self.E.shape[1]*2]
        self.starts=np.cumsum([0]+self.sizes)
        self.nm=self.starts[-1];self.size=self.nm+3*np.prod(tshape)
    def fields(self,x):
        C=[np.zeros((self.n,2))]
        for a,b in zip(self.starts[1:-1],self.starts[2:]):C.append(x[a:b].reshape(-1,2))
        C[-1]=self.E@C[-1]
        return np.stack(C),x[self.nm:].reshape(-1,3)
    def lip(self,C):
        n,m=self.shape;c=C.reshape(len(C),n,m,2)
        return float(n*np.linalg.norm(c-np.roll(c,1,1),axis=-1).max()+m*np.linalg.norm(c-np.roll(c,1,2),axis=-1).max())
    def bound(self,x):
        C,P=self.fields(x)
        return self.lip(C),float(np.linalg.eigvalsh(np.eye(2)+np.einsum('nc,cij->nij',P,SY)).min())
    def exact_bounds(self,x):
        # The coefficients are dyadic except for the rationally reconstructed
        # terminal pivots. A matrix equality on the marks holds over Q.
        y=[Fraction(float(z)) for z in x]
        n,m=self.shape;C,_=self.fields(x)
        fx=[[list(map(Fraction,row)) for row in state] for state in C]
        free=[fx[-1][j] for j in self.free]
        for i,weights in zip(self.piv,self.Z):
            fx[-1][i]=[sum(w*row[k] for w,row in zip(weights,free)) for k in (0,1)]
        maxima=[Fraction(0),Fraction(0)]
        for state in fx:
            for i in range(n):
                for j in range(m):
                    a=state[i*m+j]
                    for k,index in enumerate((((i+1)%n)*m+j,i*m+(j+1)%m)):
                        b=state[index];v=sum((a[z]-b[z])**2 for z in (0,1))
                        maxima[k]=max(maxima[k],v)
        from math import isqrt
        D=2**40
        g=[Fraction(isqrt((a.numerator*D**2+a.denominator-1)//a.denominator)+1,D) for a in maxima]
        L=n*g[0]+m*g[1];lower=Fraction(47,100)
        for q in range(self.nm,len(y),3):
            a,b,c=y[q:q+3];a+=1-lower;c+=1-lower
            if not (a>0 and c>0 and a*c>b*b):raise ArithmeticError('exact common target minor')
        if not L<Fraction(3,4):raise ArithmeticError(('exact material derivative bound',float(L)))
        return str(L),float(L),str(lower)
    def place(self,j,grad):
        if j==0:return np.empty((len(grad),0))
        if j==len(self.tem)-1:return np.einsum('pkc,kl->plc',grad,self.E).reshape(len(grad),-1)
        return grad.reshape(len(grad),-1)


class Dataset:
    def __init__(self,w,ctrl,times,sh,offset,extras):
        base=material(sh,offset);u=np.vstack((base,extras));A0=None
        aff=spatial(u,ctrl.shape);self.s=[];self.ctrl=ctrl
        for t in times:
            st=Site(w,float(t),u,len(base),ctrl.shape,ctrl.tshape,aff,A0);self.s.append(st)
            if A0 is None:A0=st.A
        self.n=len(base)
    def price(self,x,grad=False):
        C,P=self.ctrl.fields(x);rows=[];rhs=[];summary=[]
        for st in self.s:
            i,h=time_pair(st.t,self.ctrl.tem);c=(1-h)*C[i]+h*C[i+1]
            a=st.evaluate(c,P,grad)
            if not grad:summary.append(a);continue
            s,m,p,v=a;summary.append(s)
            M=np.zeros((len(v),self.ctrl.size+1))
            for j,g in ((i,1-h),(i+1,h)):
                M[:,self.ctrl.starts[j]:self.ctrl.starts[j+1]]=self.ctrl.place(j,m)*g
            M[:,self.ctrl.nm:-1]=p.reshape(len(v),-1);M[:,-1]=-1;rows.extend(M);rhs.extend(-v)
        return np.asarray(summary),np.asarray(rows),np.asarray(rhs)

def peak(table):return float(max(1-table[:,1].min(),table[:,2].max()-1))

def curvature_screen(world,P,shape,n=233):
    """Coordinate-invariant Gaussian curvature of the chosen target, estimated
    on a full grid. Centered differences are used only as a diagnostic."""
    xx=np.indices((n,n)).reshape(2,-1).T/n
    def tensor(x):
        ell=world.scalar(x)[0];S=world.root;M=np.eye(2)+denmat(spatial(x,shape,False),P)
        return np.exp(ell)[:,None,None]*(S@M@S)
    g=np.concatenate([tensor(z) for z in np.array_split(xx,18)]).reshape(n,n,2,2)
    def d(a,i):return .5*n*(np.roll(a,-1,i)-np.roll(a,1,i))
    def dd(a,i):return n*n*(np.roll(a,-1,i)+np.roll(a,1,i)-2*a)
    dg=[d(g,i) for i in (0,1)]
    def gamma(i,j):
        return .5*np.stack([dg[i][:,:,j,k]+dg[j][:,:,i,k]-dg[k][:,:,i,j] for k in (0,1)],axis=-1)
    I=np.linalg.inv(g);v=gamma(0,1);lhs=gamma(0,0);rhs=gamma(1,1)
    det=np.linalg.det(g)
    K=(d(d(g[:,:,0,1],0),1)-.5*(dd(g[:,:,0,0],1)+dd(g[:,:,1,1],0))+
        np.einsum('...i,...ij,...j->...',v,I,v)-np.einsum('...i,...ij,...j->...',lhs,I,rhs))/det
    return [n,float(K.min()),float(K.max()),float(np.mean(np.maximum(0,K)*np.sqrt(det))),float(np.mean(K*np.sqrt(det)))]


def verify_new_similarity(world):
    from raw_similarity_common_metric_scale import Reader
    from period_focal_repair import RAD
    rr=(2632816509409/10**12/10)/RAD;sim=world.sim
    foot=np.vstack((sim['working'],sim['first_exchange'],sim['independent']))
    extra=np.vstack((foot[:,5:7],foot[:,7:9],foot[:,9:11],foot[:,11:13],foot[:,13:15]))
    tc=np.unique(np.r_[0,1,(np.arange(48)+.813)/48,sim['time'][np.argsort(sim['scale'])[:10]]]);start=Reader(world,(57,67),.311,extra).prices(tc)
    def ratios(d):return np.max(d[:,3:5]*rr/np.array([world.scale(t) for t in d[:,0]])[:,None],axis=0)
    original=ratios(start)
    if max(original)>1:
        for row in start:
            t=row[0];h=world.taper(t)
            if h>0:world.extra_scale=max(world.extra_scale,(rr*max(row[3:5])/.9997-float(mix(t,sim['time'],sim['scale'])))/h)
    if world.extra_scale>.025:return False,dict(raw_minimum_widening=world.extra_scale),start
    te=np.unique(np.r_[0,1,(np.arange(46)+.429)/46])
    final=Reader(world,(67,79),.715,np.vstack((extra,start[:,5:7],start[:,7:9],start[:,9:11]))).prices(te)
    end=ratios(final);keep=ratios(start)
    return max(keep.max(),end.max())<1,dict(older_gauge_independent=original.tolist(),training_actual=keep.tolist(),independent_actual=end.tolist(),
        endpoint_preserving_scale_addition=world.extra_scale,sufficient_radius=rr*RAD),np.vstack((start,final))
def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);world=Base(p);marks=world.at['anchors'];geometric={}
    if world.sim is None and world.fix is None:raise ArithmeticError('explicit physical parent missing')
    if world.sim is not None:
        ok,geometric,foot=verify_new_similarity(world)
        np.savez_compressed(out/'independent_new_physical_time_scale_and_normal_contacts_before_the_free_registration.npz',rows=foot,extra=world.extra_scale)
        if not ok:
            report(out,'unresolved_independent_physical_geometry_before_material_fitting.json',geometric)
            print('unresolved positive-gauge geometry before the registered solve',geometric,flush=True);return
    cs=Controls(marks,(7,9),(7,9),9);x=np.zeros(cs.size)
    times=np.unique(np.r_[np.linspace(0,1,33),(np.arange(15)+.437)/15])
    extras=np.vstack((world.at['anchors'],world.at['extra_material_coordinates']))
    train=Dataset(world,cs,times,(41,47),.327,extras)
    check=Dataset(world,cs,np.unique(np.r_[0,1,(np.arange(39)+.645)/39]),(49,57),.711,extras)
    original=train.price(x)[0];other=check.price(x)[0];history=[];trust=1.
    st=train.s[len(train.s)//2];i,h=time_pair(st.t,cs.tem)
    rng=np.random.default_rng(722601);dc=rng.normal(size=(cs.n,2))*.003;dp=rng.normal(size=(np.prod(cs.tshape),3))*.015
    l,wm,wp,v=st.evaluate(0*dc,0*dp,True)
    direct=np.einsum('nij,ij->n',wm,dc)+np.einsum('nij,ij->n',wp,dp);eh=2**-20
    fixed=st.last_active
    dv=(st.evaluate(eh*dc,eh*dp,True,fixed)[-1]-st.evaluate(-eh*dc,-eh*dp,True,fixed)[-1])/(2*eh)
    ferr=float(np.max(abs(direct-dv)))
    if ferr>2e-5:raise ArithmeticError(('registered tensor derivative failed',ferr))
    for it in range(10):
        q,A,rhs=train.price(x,True);g=peak(q);v=peak(check.price(x)[0])
        M=csr_matrix(A[:,:-1]);mat=hstack((M,-M,csr_matrix(A[:,-1:])),format='csr')
        limits=trust*np.r_[np.full(cs.nm,.0018),np.full(cs.size-cs.nm,.023)]
        reg=np.r_[np.full(cs.nm,.025),np.full(cs.size-cs.nm,.004)]
        sol=linprog(np.r_[reg,reg,1.],A_ub=mat,b_ub=rhs,bounds=[(0,b) for b in np.r_[limits,limits]]+[(0,.6)],method='highs')
        if not sol.success:
            history.append(dict(it=it,failure=sol.message));break
        dx=sol.x[:cs.size]-sol.x[cs.size:-1];good=False;attempt=[]
        for h in (1.,.5,.25,.125,.0625,.03125):
            y=np.rint((x+h*dx)*2**40)/2**40;L,gmin=cs.bound(y)
            if L>.70 or gmin<.48:continue
            a=peak(train.price(y)[0]);b=peak(check.price(y)[0]);attempt.append([h,a,b])
            if a<g-5e-7 and b<v-5e-7:x=y;good=True;break
        history.append(dict(step=it,accepted=good,attempt=attempt))
        if not good:trust*=.46
        if trust<.04:break
    independent=Dataset(world,cs,np.unique(np.r_[np.linspace(0,1,17),(.193+np.arange(56))/56]),(61,71),.531,extras)
    f=independent.price(x)[0];zero=independent.price(x*0)[0];C,P=cs.fields(x)
    material=independent.price(np.r_[x[:cs.nm],np.zeros(cs.size-cs.nm)])[0]
    target=independent.price(np.r_[np.zeros(cs.nm),x[cs.nm:]])[0];L,gmin=cs.bound(x)
    ends=[st.X[-len(extras)+len(marks):] for st in (independent.s[0],independent.s[-1])]
    screens=[curvature_screen(world,q,cs.tshape,n) for q in (P*0,P) for n in (151,233,307)]
    info=dict(independent_physical_geometry_before_material_fit=geometric,target_gaussian_curvature_diagnostics=screens,chosen_radius_gauss_magnitude_upper=(10/CAP)**2,necessary_exact_gauss_magnitude_upper=(10/2.63131654)**2,exact_positive_certificate=cs.exact_bounds(x),material_and_target_fd_error=ferr,unknowns=[int(cs.nm),int(cs.size-cs.nm)],accepted=history,working_initial=peak(original),held_initial=peak(other),
        independent_before=peak(zero),independent_after=peak(f),material_only=peak(material),target_only=peak(target),
        fixed_mark_residual=float(abs(spatial(marks,cs.shape,False)@C[-1]).max()),endpoint_pivot=cs.piv.tolist(),
        uniform_displacement_lipschitz_estimate=L,uniform_relative_control_target_floor=gmin,
        working_tensor_range=[float(f[:,1].min()),float(f[:,2].max())],sampled_material_det=float(f[:,3].min()),unchanged_witness_lower=world.f.signed(ends).tolist(),
        initial_diameter_upper=CAP,independent_points=len(independent.s[0].u),independent_times=len(independent.s))
    # Store full flat-reference spectral intervals at the actual post-map sites.
    # These are sufficient to price a curvature-constrained scalar comparison
    # without integrating the physical family or solving the harmonic fields again.
    flat=np.linalg.inv(np.linalg.cholesky(world.B));registered=[]
    for st in independent.s:
        c=mix(st.t,cs.tem,C);B0,Bx,By=st.aff
        J=np.eye(2)+np.stack((Bx@c,By@c),axis=-1);I=np.linalg.inv(J)
        G=I.transpose(0,2,1)@st.G@I
        lam=np.linalg.eigvalsh(flat@G@flat.T)
        registered.append(np.column_stack(((st.u+B0@c)%1,lam)))
    np.savez_compressed(out/'saved_positive_flat_comparison_spectrum_at_every_new_material_site_for_curvature_constrained_density_design.npz',
        data=np.stack(registered),times=f[:,0],physical_scale=np.array([st.s for st in independent.s]),base_tensor=world.B,parent_area=independent.s[0].A,material_count=independent.n)
    np.savez_compressed(out/'complete_three_component_common_field_and_positive_two_coordinate_registration_with_exact_terminal_anchor_elimination.npz',
        time=cs.tem,material_shape=cs.shape,target_shape=cs.tshape,free_coefficients=x,terminal_pivots=cs.piv,terminal_free=cs.free,reference_marks=marks,
        physical_parent_times=world.shape['times'],extra_physical_scale=world.extra_scale,independent=f,independent_before=zero,target_only=target,material_only=material)
    report(out,'full-gram-fit-to-the-same-moving-physical-torus-with-positive-material-registration-and-exact-anchor-elimination.json',info)
    print('complete positive harmonic registration and tensor',info,flush=True)
if __name__=='__main__':main()
