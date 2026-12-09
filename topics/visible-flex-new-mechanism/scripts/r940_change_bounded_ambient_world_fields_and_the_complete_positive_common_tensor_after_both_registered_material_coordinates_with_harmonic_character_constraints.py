"""Jointly move the world torus and one global positive tensor after the
independent two-chart registration. The explicit world scale is already
included in the six jets. Time zero and the registered terminal mark budget
are retained. A harmonic character and both periods have physical derivatives.
"""
from pathlib import Path
import numpy as np
from fractions import Fraction
from scipy.sparse import csr_matrix,hstack
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from complete_registered_tensor import Base,Controls,spatial,denmat,SY
from coupled_broad_physical_world_and_density import broad_patch
from moving_quadratic_world_recovery import Slice,frame,bowl
from registered_period_return import mix,chart,lift_inverse
from wide_physical_endpoints import time_pair
from canonical_joint_normal import material,report
from exact_periods import Periods,gradient

RADIUS=2632816509409/10**13
CAP=2.632816509409
class FixedGauge(Slice):
    def eval(self,c,active=False,return_active_indices=False):
        W=self.value(c);X=W[:,0];T=W[:,1:3];N,rho,g,k,U=frame(W)
        ar=rho[:self.n].mean();s=1.;F=k*RADIUS/s
        S=self.Q@T;eut,vec=np.linalg.eigh(S@S.transpose(0,2,1));mg=eut*s*s
        tree=cKDTree(X);ball=[];pairs=[]
        for sign in (-1,1):
            _,near=tree.query(X+sign*RADIUS/s*N,k=18)
            d=X[near]-X[:,None];d2=np.sum(d*d,axis=2)
            val=sign*2*np.sum(d*N[:,None],axis=2)/np.maximum(d2,1e-21)*RADIUS/s
            val[d2<1e-11]=-np.inf;j=np.argmax(val,axis=1);ball.append(val[np.arange(len(X)),j]);pairs.append(near[np.arange(len(X)),j])
        ball=np.stack(ball,axis=1);pairs=np.stack(pairs,axis=1)
        met=float(np.max(abs(mg-1)));stats=[s,met,float(np.max(abs(F))),float(np.max(ball))]
        im=np.unravel_index(np.argmax(abs(F)),F.shape);ib=np.unravel_index(np.argmax(ball),ball.shape)
        feet=[*self.q[im[0]],*self.q[ib[0]],*self.q[pairs[ib]]]
        if not active:return stats,s*X[self.mark_ids],feet
        rows=[];types=[];values=[];dof=len(c)
        for branch,sg in ((0,-1),(1,1)):
            for kind,v in (('focal',sg*F[:,branch]),('ball',ball[:,branch]),('metric',sg*(mg[:,branch]-1))):
                ids=np.argsort(v)[-8:]
                rows.extend(zip([kind]*len(ids),ids,[branch]*len(ids),[sg]*len(ids)))
                types.extend([kind]*len(ids));values.extend(v[ids])
        part=np.zeros((len(rows),dof));allids=np.asarray([r[1] for r in rows]);alljs=np.array([pairs[i,k] if v=='ball' else i for v,i,k,sg in rows])
        keep=np.unique(np.r_[allids,alljs]);pos={k:j for j,k in enumerate(keep)}
        iv=np.linalg.inv(g);dual=iv@T
        for l,(ids,f,n) in enumerate(self.dr):
            ii=ids[ids<self.n];ff=f[ids<self.n]
            radial=(np.einsum('nik,k->ni',dual[ii],n)*ff[:,1:3]).sum(axis=1)
            ds=0.
            dW=np.zeros((len(keep),6,3));a,si,sj=np.intersect1d(keep,ids,return_indices=True)
            dW[si]=f[sj,:,None]*n
            for j,(kind,i,k0,sg) in enumerate(rows):
                dW0=dW[pos[i]];dT=dW0[1:3];dN=-(dT@N[i])@dual[i]
                if kind=='focal':
                    v=U[i,:,k0];h=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
                    dcur=h@(dW0[3:]@N[i]+W[i,3:]@dN)-k[i,k0]*2*((v@dT)@(v@T[i]))
                    part[j,l]=sg*RADIUS/s*dcur-values[j]*ds
                elif kind=='ball':
                    j0=pairs[i,k0];dx=X[j0]-X[i];dy=dW[pos[j0],0]-dW0[0];d2=dx@dx
                    kval=2*(N[i]@dx)/d2
                    part[j,l]=sg*2*RADIUS/(s*d2)*(dN@dx+N[i]@dy-kval*(dx@dy))-values[j]*ds
                else:
                    v=vec[i,:,k0]@self.Q[i]
                    part[j,l]=sg*(2*s*s*((v@dT)@(v@T[i]))+2*mg[i,k0]*ds)
        answer=(stats,s*X[self.mark_ids],feet,part,np.asarray(values),np.asarray(types))
        return (*answer,rows) if return_active_indices else answer

def tanh_jet(W,j):
    u=np.tanh(W[:,0,j]);der=1-u*u;T=W[:,1:3,j]
    return np.column_stack((u,der[:,None]*T,der[:,None]*(W[:,3:,j]-2*u[:,None]*T[:,[0,0,1]]*T[:,[0,1,1]])))

def pull(response,sites,rows):
    out=[]
    for ids,f,d in rows:
        keep=ids<sites
        out.append(np.einsum('pij,pi,j->',response[ids[keep]],f[keep,1:3],d))
    return np.array(out)

def measured_intrinsic(T,shape,basis,derivative):
    """The normalized squared harmonic character is independent of the
    additive constants in both real lifts. Its first variation includes
    both the changing area and two harmonic Poisson equations."""
    n=len(T);o=Periods(T.reshape(*shape,2,3));rho=o.density;iv=o.inverse;D=o.D;area=rho.mean()
    freq=np.array([2.,-2.])*np.pi;z=np.exp(1j*(o.U@freq));mom=(z*rho).mean()/area
    vals=np.r_[o.H[0],abs(mom)**2,area]
    if not derivative:return vals
    response=[];zz=iv@D
    for j in (0,1):
        prod=(D[...,0]*zz[...,j]).sum(axis=-1);P=zz[...,0,None]*zz[...,None,:,j]
        a=rho[...,None,None]*(prod[...,None,None]*iv-P-P.swapaxes(-1,-2))@o.T/n
        response.append(pull(a.reshape(n,2,3),n,basis))
    lam=2*np.conj(mom)
    value=(lam*(z-mom)).real/area
    rhs=-(lam*z).imag[...,None]*rho[...,None]*freq/area
    qc=np.stack([gradient(o.solve(rhs[...,i]),o.k,o.l) for i in range(2)],axis=-1)
    Q=qc@D.swapaxes(-1,-2);A=-(Q+Q.swapaxes(-1,-2))/2
    a=rho*value+(A*o.C).sum(axis=(-2,-1))
    S=.5*a[...,None,None]*iv-rho[...,None,None]*(iv@A@iv)
    response.append(pull((2*S@o.T/n).reshape(n,2,3),n,basis))
    response.append(pull((rho[...,None,None]*(iv@o.T)/n).reshape(n,2,3),n,basis))
    return vals,np.array(response)

class Station(FixedGauge):
    def __init__(self,env,t,grid,offset,extra):
        self.t=t;self.shape=grid;w=env.w
        base=material(grid,offset);self.n=len(base)
        B=mix(t,w.f.tp,w.f.R);off=mix(t,w.f.tp,w.f.offset)
        marks=lift_inverse(w.at['anchors']+off,B)[0] if t in (0.,1.) else np.empty((0,2))
        self.q=np.vstack((base,extra,marks));self.mark_ids=np.arange(len(self.q)-len(marks),len(self.q))
        self.W=w.scale(t)*w.raw(t,self.q)
        u,J0=chart(self.q,B);u=(u-off)%1
        V,Vx,Vy=spatial(u,env.cs.shape);C=mix(t,env.cs.tem,env.C)
        self.z=(u+V@C)%1;J=(np.eye(2)+np.stack((Vx@C,Vy@C),axis=-1))@J0
        self.J=J;self.B=spatial(self.z,env.cs.tshape,False);self.S=w.root;self.ell=np.exp(w.scalar(self.z)[0])
        self.dr=[];tree=cKDTree(self.W[:,0])
        for kind,c,n,d,h,ax in env.spec:
            if kind==0:
                ix=np.arange(len(self.q));F=tanh_jet(self.W,ax)
            else:
                ix=np.asarray(tree.query_ball_point(c,h),int)
                F=broad_patch(self.W[ix],c,h) if kind==1 else bowl(self.W[ix],c,d,h)
            self.dr.append((ix,F,n))
    def tensor(self,P):
        h=(self.S@(np.eye(2)+denmat(self.B,P))@self.S)*self.ell[:,None,None]
        self.Q=np.linalg.inv(np.linalg.cholesky(self.J.transpose(0,2,1)@h@self.J))
    def compute(self,c,P,grad):
        self.tensor(P);ret=self.eval(c,grad,grad)
        if not grad:return ret
        stat,ex,ft,X,v,k,indices=ret
        W=self.value(c);T=W[:,1:3];A=self.Q@T
        ev,vec=np.linalg.eigh(A@A.transpose(0,2,1))
        Y=np.zeros((len(v),P.size))
        for l,(kind,i,b,sg) in enumerate(indices):
            if kind=='metric':
                va=vec[i,:,b]@self.Q[i];z=self.S@self.J[i]@va
                a=np.array([z[0]**2,2*z[0]*z[1],z[1]**2])
                Y[l]=(-sg*ev[i,b]*self.ell[i]*self.B[i,:,None]*a).ravel()
        return stat,ex,ft,X,Y,v,k

def spec_at_point(w,t,q):
    W=w.scale(t)*w.raw(t,np.asarray(q).reshape(-1,2));N,rho,G,k,U=frame(W)
    d=U[0,:,np.argmax(abs(k[0]))]@W[0,1:3];d/=np.linalg.norm(d)
    return W[0,0].copy(),N[0].copy(),d

class Env:
    def __init__(self,p):
        self.w=Base(p);self.r=np.load(p/'complete_three_component_common_field_and_positive_two_coordinate_registration_with_exact_terminal_anchor_elimination.npz')
        self.w.extra_scale=float(self.r['extra_physical_scale'])
        self.cs=Controls(self.w.at['anchors'],tuple(self.r['material_shape']),tuple(self.r['target_shape']),len(self.r['time']))
        if not np.array_equal(self.cs.piv,self.r['terminal_pivots']):raise ArithmeticError('rational pivot choice changed')
        self.C,self.P=self.cs.fields(self.r['free_coefficients'])
        geom=np.load(p/'independent_new_physical_time_scale_and_normal_contacts_before_the_free_registration.npz')['rows']
        extra=np.vstack((geom[:,5:7],geom[:,7:9],geom[:,9:11]))
        self.extra=np.unique(np.round(extra%1,11),axis=0);self.kt=np.linspace(0.,1.,9)
        self.spec=[];zero=np.zeros(3);eye=np.eye(3)
        for j in range(3):
            for n in eye:self.spec.append((0,zero,n,zero,1.,j))
        centers=[]
        # Six-jet curvature rows provide independent spatial directions at the
        # strongest omitted contacts. Centers and axes are then held in world
        # space, including between the material sampling stations.
        for r in geom[np.argsort(-geom[:,3])]:
            c,n,d=spec_at_point(self.w,r[0],r[5:7])
            if any(np.linalg.norm(c-b)<.17 for b in centers):continue
            centers.append(c)
            for h,e in ((.22,d),(.35,np.cross(n,d))):self.spec.append((2,c,n,e,h,0))
            if len(centers)>=12:break
        for t in (0.,.55,1.):
            for q in material((3,5),.413)[::2]:
                c,n,d=spec_at_point(self.w,t,q)
                if any(np.linalg.norm(c-v[1])<.24 for v in self.spec if v[0]==1):continue
                self.spec.append((1,c,n,zero,.75,0))
        self.valbound=np.array([1.001*(h*h/2 if k==2 else 1) for k,c,n,d,h,j in self.spec])
        self.jbound=np.array([1.001*(1 if k==0 else 2./h if k==1 else 5*h) for k,c,n,d,h,j in self.spec])
        self.wsize=len(self.kt)*len(self.spec)
    def price(self,C,P):
        floor=np.linalg.eigvalsh(np.eye(2)+np.einsum('nc,cij->nij',P,SY)).min()
        return float(floor),float((abs(C)@self.jbound).max()),float(abs(C[-1])@self.valbound)
    def store(self,out,C,P,table):
        data={k:np.asarray(v) for k,v in zip(('kind','center','direction','quadratic_axis','width','axis'),zip(*self.spec))}
        np.savez_compressed(out/'bounded_ambient_world_and_the_complete_common_tensor_after_registered_material_elimination.npz',knots=self.kt,world=C,common=P,
            target_shape=self.cs.tshape,terminal_world_budget=.004,full_independent=table,**data)

class Bank:
    def __init__(self,env,t,sh,offset,add):
        self.e=env;self.st=[Station(env,float(u),sh,offset,add) for u in t]
        self.initial=None
    def prices(self,C,P,grad=False,period=True):
        n=C.shape[1];m=C.size+P.size;vals=[];ft=[];intr=[];mat=[];rhs=[]
        for j,s in enumerate(self.st):
            i,h=time_pair(s.t,self.e.kt);c=(1-h)*C[i]+h*C[i+1];a=s.compute(c,P,grad)
            vals.append([s.t,*a[0]]);ft.append([s.t,*a[2]])
            full=period and (j%5==0 or j==len(self.st)-1)
            if full:
                dat=measured_intrinsic(s.value(c)[:s.n,1:3],s.shape,s.dr,grad)
                z,dz=dat if grad else (dat,None);intr.append([s.t,*z])
            if not grad:continue
            D,V,v,kind=a[3:];L=np.zeros((len(D),m+1))
            L[:,i*n:(i+1)*n]=(1-h)*D;L[:,(i+1)*n:(i+2)*n]=h*D
            L[:,C.size:-1]=V;L[kind=='metric',-1]=-1;mat.extend(L)
            rhs.extend(np.where(kind=='metric',0,.99993)-v)
            if full:
                if self.initial is None:raise ArithmeticError('missing actual intrinsic parent')
                ref=self.initial[0,1:];old=self.initial[int(np.argmin(abs(self.initial[:,0]-s.t))),1:];bands=np.maximum(abs(old-ref),[.000010,.000010,.0000004,.000015])+[.000003,.000003,.0000003,.000002]
                for k in range(4):
                    r=np.zeros(m+1);r[i*n:(i+1)*n]=dz[k]*(1-h);r[(i+1)*n:(i+2)*n]=dz[k]*h
                    mat.extend([r,-r]);rhs.extend([ref[k]+bands[k]-z[k],z[k]-ref[k]+bands[k]])
        return tuple(np.array(z) for z in (vals,ft,intr,mat,rhs))

def peaks(x):return x[0][:,2:].max(axis=0)
def debts(x):
    z=x[2]
    return abs(z[:,1:]-z[0,1:]).max(axis=0)

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);e=Env(p)
    C=np.zeros((len(e.kt),len(e.spec)));P=e.P.copy();trust=1.;history=[]
    ts=np.unique(np.r_[np.linspace(0,1,23),(np.arange(11)+.471)/11,e.r['independent'][np.argsort(-e.r['independent'][:,2])[:4],0]])
    tr=Bank(e,ts,(39,47),.211,e.extra);start=tr.prices(C,P);tr.initial=start[2]
    ft=start[1];extra=np.unique(np.round(np.vstack((e.extra,ft[:,1:3],ft[:,3:5],ft[:,5:7]))%1,11),axis=0)
    ho=Bank(e,np.unique(np.r_[0,1,(np.arange(43)+.673)/43]),(51,57),.461,extra);hs=ho.prices(C,P);ho.initial=hs[2]
    st=tr.st[len(tr.st)//2];c=np.zeros(C.shape[1]);w=st.value(c)[:st.n,1:3]
    v,J=measured_intrinsic(w,st.shape,st.dr,True)
    dc=np.random.default_rng(7321772).normal(size=len(c));dc/=np.linalg.norm(dc);h=2**-16
    def test(z):return measured_intrinsic(st.value(z)[:st.n,1:3],st.shape,st.dr,False)
    err=max(abs((test(h*dc)-test(-h*dc))/(2*h)-J@dc))
    if err>2e-5:raise ArithmeticError(('Hodge-area-character derivative',err))
    for it in range(6):
        a=tr.prices(C,P,True);initial=peaks(a);back=ho.prices(C,P);old=peaks(back)
        mat=a[3];rhs=a[4];M=csr_matrix(mat[:,:-1]);LP=hstack((M,-M,csr_matrix(mat[:,-1:])),format='csr')
        limits=trust*np.r_[np.tile([.013 if s[0]==0 else .018 if s[0]==1 else .11 for s in e.spec],len(e.kt)),np.full(P.size,.016)];limits[:len(e.spec)]=0
        reg=np.r_[np.tile(np.where(e.jbound>1,.001,.003),len(e.kt)),np.full(P.size,.001)]
        rows=[];bb=[]
        for j,state in enumerate(C):
            u=np.zeros(len(limits));u[j*len(state):(j+1)*len(state)]=e.jbound
            rows.append(np.r_[u,u,0]);bb.append(.40-sum(abs(state)*e.jbound))
        u=np.zeros(len(limits));u[C.size-C.shape[1]:C.size]=e.valbound
        rows.append(np.r_[u,u,0]);bb.append(.004-sum(abs(C[-1])*e.valbound))
        from scipy.sparse import vstack
        z=linprog(np.r_[reg,reg,1.],A_ub=vstack((LP,csr_matrix(rows))),b_ub=np.r_[rhs,bb],
            bounds=[(0,h) for h in np.r_[limits,limits]]+[(0,.62)],method='highs')
        if not z.success:history.append(dict(step=it,status=z.message));break
        dw=z.x[:len(limits)]-z.x[len(limits):-1];hit=False;attempt=[]
        for step in (1.,.5,.25,.125,.0625,.03125,.015625):
            Cz=np.rint((C+step*dw[:C.size].reshape(C.shape))*2**40)/2**40;Pz=np.rint((P+step*dw[C.size:].reshape(P.shape))*2**40)/2**40
            floor,L,disp=e.price(Cz,Pz)
            if floor<.475 or L>=.405 or disp>.004001 or max(abs(Cz-C).ravel())<1e-8:continue
            d=tr.prices(Cz,Pz);pd=peaks(d);dd=debts(d)
            if pd[0]>=initial[0]-5e-7 or pd[1:].max()>=1:attempt.append([step,*pd]);continue
            b=ho.prices(Cz,Pz);pb=peaks(b);bd=debts(b)
            hd0=debts(hs);td0=debts(start)
            bounds=np.array([8e-6,8e-6,1.5e-6,1.0e-4])
            attempt.append([step,*pd,*pb,*bd]);ok=(pb[0]<old[0]-5e-7 and pb[1:].max()<1 and all(dd<=td0+bounds) and all(bd<=hd0+bounds))
            if ok:C,P=Cz,Pz;hit=True;break
        history.append(dict(step=it,accepted=hit,trials=attempt))
        if not hit:trust*=.46
        if trust<.045:break
    a=tr.prices(C,P);b=ho.prices(C,P);foot=np.vstack((a[1],b[1]));del tr,ho
    independent=Bank(e,np.unique(np.r_[0,1,(np.arange(65)+.527)/65]),(63,73),.847,np.vstack((extra,foot[:,1:3],foot[:,3:5],foot[:,5:7])))
    independent.initial=None;before=independent.prices(0*C,e.P);after=independent.prices(C,P)
    world_only=independent.prices(C,e.P,period=False);target_only=independent.prices(0*C,P,period=False)
    e.store(out,C,P,after[0]);floor,L,disp=e.price(C,P)
    np.savez_compressed(out/'actual_independent_harmonic_character_periods_and_focal_normal_feet_after_the_registered_joint_world_step.npz',
        before=before[0],actual=after[0],feet=after[1],old_invariants=before[2],invariants=after[2])
    summ=dict(iterations=history,world_dimensions=C.size,common_dimensions=P.size,physical_time_knots=len(e.kt),poisson_shape_derivative_fd=err,
        world_coefficient_norm=float(abs(C).max()),common_change=float(abs(P-e.P).max()),training=peaks(a).tolist(),held=peaks(b).tolist(),
        independent_parent=peaks(before).tolist(),independent_actual=peaks(after).tolist(),independent_world_only=peaks(world_only).tolist(),
        independent_target_only=peaks(target_only).tolist(),old_invariant_debts=debts(before).tolist(),actual_invariant_debts=debts(after).tolist(),
        actual_cap=CAP,sufficient_radius=RADIUS,target_relative_floor=floor,all_ambient_lip=L,terminal_displacement_bound=disp,
        material_marks_and_comparison_registration='the existing positive two-coordinate registration is retained; terminal interpolation fixed')
    report(out,'real_bounded_world_and_full_common_tensor_update_on_one_registered_closed_torus.json',summ)
    print('world, full tensor, periods and harmonic character',summ,flush=True)
if __name__=='__main__':main()
