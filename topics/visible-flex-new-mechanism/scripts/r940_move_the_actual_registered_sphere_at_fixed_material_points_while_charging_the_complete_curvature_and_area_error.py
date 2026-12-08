"""Change actual world coefficients at fixed complete ordered material maps and reduce the true cap area discrepancy."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy import sparse
import clarabel
from whole_ray_connector import Ring
from joined_material import member
from geodesic_step import sphere_controls
from focal_exchange import bank,focal_rows
from original_mass_vectors import WholePhysicalMass,Target,optimize


def full_area_response(W,n,order):
    u=2*np.pi*np.arange(n)/n
    nodes,weights=np.polynomial.legendre.leggauss(order)
    area=0.;grad=np.zeros_like(W.delta)
    breaks=np.unique(np.r_[0.,W.breaks,1.])
    for a,b in zip(breaks,breaks[1:]):
        for xi,wi in zip(nodes,weights):
            r=(a+b)/2+xi*(b-a)/2
            er,eh,*_=W.jets(r,u);eu=r*eh
            C=np.cross(er,eu);dn=np.linalg.norm(C,axis=1);N=C/dn[:,None]
            _,br,bh,*_=W.design(r,u)
            weight=wi*(b-a)*np.pi/n
            area+=weight*dn.sum()
            grad+=weight*(br.T@np.cross(eu,N)+r*bh.T@np.cross(N,er))
    return float(area),grad.ravel()


class FixedMap:
    def __init__(self,T,x):
        H=T.physical;W=H.R.W
        _,data=T.fields(x)
        J,gam,ac,bc,dac,dbc,val,h,s,duu,k,daa,C,rad,dr,rr,ang,du,ddu=data
        a=T.e(x)
        M=a[:,None]+T.B(a)[:,None]*T.base_shift+rad@T.coeff@du.T
        M=np.minimum(M,H.tot)
        rt=np.sqrt(M)
        B=np.stack([p(M[:,i]) for i,p in enumerate(H.bvec)],axis=1)/rt[:,:,None]
        U=np.stack([p(M[:,i]) for i,p in enumerate(H.cvec)],axis=1)*rt[:,:,None]
        D=(U+B*duu[:,:,None])/k[:,:,None]
        self.E=(B*k[:,:,None]-D*daa[:,:,None])*(J*gam)[:,:,None]
        self.V=D/J[:,:,None];self.x=x;self.weight=J*k*np.gradient(x)[:,None]
        self.flat=(x>T.join+1e-5)
        in_cap=M<H.cap_end_mass
        mc=np.minimum(M,H.cap_end_mass)
        rho=np.column_stack([f(mc[:,i]) for i,f in enumerate(H.cap_t)])
        density=np.column_stack([f(mc[:,i]) for i,f in enumerate(H.cap_density)])
        mu=np.column_stack([f(mc[:,i]) for i,f in enumerate(H.cap_mu)])
        freq=W.mode
        y=np.c_[np.ones(len(H.omega)),np.cos(np.outer(H.omega,freq)),np.sin(np.outer(H.omega,freq))]
        yu=np.c_[np.zeros(len(H.omega)),-np.sin(np.outer(H.omega,freq))*freq,np.cos(np.outer(H.omega,freq))*freq]
        rad=W.bf(np.clip(rho,0,1))[:,:,3:-3]*in_cap[:,:,None]
        drad=W.bf(np.clip(rho,0,1),1)[:,:,3:-3]*in_cap[:,:,None]
        self.bk=(drad/density[:,:,None]).astype(np.float64)
        self.rb=rad;self.y=y;self.yu=yu
        self.mu=mu;self.duu=duu;self.k=k;self.daa=daa;self.J=J;self.gam=gam
        self.parent=W.delta.copy()

    def vectors(self):
        b=(self.bk[:,:,:,None]*self.y[None,:,None,:]).reshape(*self.k.shape,-1)
        c=(self.rb[:,:,:,None]*self.yu[None,:,None,:]).reshape(*self.k.shape,-1)-b*self.mu[:,:,None]
        v=(c+b*self.duu[:,:,None])/self.k[:,:,None]
        e=(b*self.k[:,:,None]-v*self.daa[:,:,None])*(self.J*self.gam)[:,:,None]
        return e,v/self.J[:,:,None]

    def current(self,coeff,need_jac=False):
        dc=coeff-self.parent
        e,v=self.vectors()
        E=self.E+e@dc;V=self.V+v@dc
        g=np.stack([(E*E).sum(-1),np.sqrt(2)*(E*V).sum(-1),(V*V).sum(-1)],axis=2)
        if not need_jac:return g
        grad=np.stack([2*e[:,:,:,None]*E[:,:,None,:],
                       np.sqrt(2)*(e[:,:,:,None]*V[:,:,None,:]+v[:,:,:,None]*E[:,:,None,:]),
                       2*v[:,:,:,None]*V[:,:,None,:]],axis=2)
        return g,grad.reshape(*g.shape,-1)

    def report(self,coeff):
        # Evaluate in meridional slices so the dense physical station bank never
        # materializes all 525 derivative columns at once.
        d=coeff-self.parent
        br=(self.bk@d.reshape(self.bk.shape[-1],-1)).reshape(*self.k.shape,self.y.shape[1],3)
        bu=(self.rb@d.reshape(self.rb.shape[-1],-1)).reshape(*self.k.shape,self.y.shape[1],3)
        b=np.einsum('xujd,uj->xud',br,self.y)
        u=np.einsum('xujd,uj->xud',bu,self.yu)
        v=(u+b*(self.duu-self.mu)[:,:,None])/self.k[:,:,None]
        E=self.E+(b*self.k[:,:,None]-v*self.daa[:,:,None])*(self.J*self.gam)[:,:,None]
        V=self.V+v/self.J[:,:,None]
        p=(E*E).sum(2);s=(V*V).sum(2);q=(E*V).sum(2)
        vhi=.5*(p+s+np.hypot(p-s,2*q));vlo=(p*s-q*q)/vhi
        log=np.maximum(abs(np.log(np.maximum(vlo,1e-30))),abs(np.log(vhi)))
        return dict(log=float(log.max()),rms=float((np.sum(self.weight*log*log)/self.weight.sum())**.5),
                    gram=[float(vlo.min()),float(vhi.max())],collar=float(log[self.flat].max()))


def solve_full(sc,g,D,fa,fe,ar,debt,weight):
    nv=len(sc);res=g.copy();res[:,:,0]-=1;res[:,:,2]-=1
    size=np.linalg.norm(res,axis=2).ravel();ids=np.unique(np.r_[np.arange(0,len(size),3),np.argsort(size)[-320:]])
    vv=res.reshape(-1,3)[ids].ravel()/np.sqrt(len(ids))
    M=D.reshape(-1,3,nv)[ids].reshape(-1,nv)*sc/np.sqrt(len(ids))
    # Independent physical total-area derivative: coordinate changes cannot account for this scalar.
    M=np.vstack([M,15*ar*sc]);vv=np.r_[vv,15*debt]
    G=g.reshape(-1,3);tensor=np.empty((len(G),2,2))
    tensor[:,0,0]=G[:,0];tensor[:,1,1]=G[:,2];tensor[:,0,1]=tensor[:,1,0]=G[:,1]/np.sqrt(2)
    ev,vec=np.linalg.eigh(tensor);logs=np.log(ev)
    ii,jj=np.unravel_index(np.unique(np.r_[np.argsort(abs(logs).ravel())[-540:],np.arange(0,logs.size,61)]),logs.shape)
    v=vec[ii,:,jj];cf=np.stack([v[:,0]**2,np.sqrt(2)*v[:,0]*v[:,1],v[:,1]**2],axis=1)
    dh=np.einsum('ij,ijv->iv',cf,D.reshape(-1,3,nv)[ii])*(np.sign(logs[ii,jj])/ev[ii,jj])[:,None]
    P=sparse.block_diag((sparse.csc_matrix(M.T@M+5e-7*np.eye(nv)),sparse.diags([weight,1.5])),format='csc')
    no=len(fe);ng=len(ii)
    cons=sparse.csc_matrix(np.r_[np.c_[fa*sc,-np.ones(no),np.zeros(no)],np.c_[dh*sc,np.zeros(ng),-np.ones(ng)],np.c_[np.zeros((2,nv)),-np.eye(2)]])
    rhs=np.r_[-fe,-abs(logs[ii,jj]),0.,0.]
    st=clarabel.DefaultSettings();st.verbose=False;st.max_iter=120;st.tol_feas=st.tol_gap_abs=st.tol_gap_rel=2e-8
    sol=clarabel.DefaultSolver(sparse.triu(P).tocsc(),np.r_[M.T@vv,0.,0.],cons,rhs,[clarabel.NonnegativeConeT(len(rhs))],st).solve()
    if sol.x is None:return None
    z=np.asarray(sol.x);violation=float((cons@z-rhs).max())
    if violation>2e-6:return None
    return (sc*z[:-2]).reshape(-1,3),dict(status=str(sol.status),epigraph=z[-2:].tolist(),violation=violation)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as f:data={k:f[k] for k in f}
    R=Ring(data,root,4096);R.initialize_chart(root);W=R.W
    if 'native_mass_reference_world_delta' in data:
        final=data['new_ray_world_coefficients'].copy()
        W.delta=data['native_mass_reference_world_delta'].copy()
    else:
        final=W.delta.copy()
        data['native_mass_reference_world_delta']=final.copy()
    n=cfg.get('training_angles',128);H=WholePhysicalMass(R,n,7);T=Target(H)
    HH=WholePhysicalMass(R,320,12);Tf=Target(HH)
    if 'native_mass_generating_function' in data:
        T.coeff=data['native_mass_generating_function'].copy()
    elif cfg.get('registration_archive'):
        with np.load(member(root/str(cfg['registration_archive']),'full-native-material-generating-function-320.npz')) as f:T.coeff[:]=f['coeff']
    else:optimize(T,5)
    Tf.coeff[:]=T.coeff;data['native_mass_generating_function']=T.coeff.copy()
    x=np.unique(np.r_[np.linspace(.045,T.L,61),np.linspace(3.0,T.join,24),T.join])
    fine=np.unique(np.r_[np.linspace(.012,T.L,503),np.linspace(T.join-.40,T.join+.03,45)])
    train=FixedMap(T,x);held=FixedMap(Tf,fine);W.delta=final.copy()
    A=np.array(cfg['actual_support_diagonal']);ct,geo=bank(W,data,4096,A)
    physical_fixed=sum(HH.parts[1:]);target=2*np.pi*(Tf.ae-Tf.mass_defect);soft=2*np.pi*Tf.soft_mass
    report=held.report(W.delta);history=[];logs=[]
    for it in range(cfg['iterations']):
        z0=W.delta.copy();current,ar=full_area_response(W,256,5);current+=physical_fixed;debt=(current-target)/soft
        g,D=train.current(z0,True);fa,fe=focal_rows(W,ct);_,_,sc=sphere_controls(W,data)
        print('NATIVE_FULL_WORLD_PARENT',it+1,json.dumps(dict(metric=report,curvature=geo['curvature'],area=current,target=target,soft_debt=debt)),flush=True)
        if it==0:
            v=np.random.default_rng(1926).normal(size=W.delta.shape);v/=np.linalg.norm(v)
            l=[]
            for sign in (1,-1):
                W.delta=z0+sign*1e-6*v
                l.append(full_area_response(W,256,5)[0])
            W.delta=z0.copy();observed=(l[0]-l[1])/2e-6
            print('SIGNED_TOTAL_AREA_AND_TRUE_WORLD_COFRAME_DERIVATIVES',json.dumps(dict(area_observed=observed,
                  area_prediction=float(ar@v.ravel()),metric_rms=float(np.mean(((train.current(z0+1e-6*v)-train.current(z0-1e-6*v))/2e-6-D@v.ravel())**2)**.5))),flush=True)
        cand=[];seen=[]
        for weight in (.7,3.,13.):
            sol=solve_full(sc,g,D,fa,fe,ar/soft,debt,weight)
            if sol is None:continue
            dv,info=sol
            for fac in (1.,.5,.25,.125,.0625):
                W.delta=z0+fac*dv
                st=held.report(W.delta)
                if st['log']>=report['log'] or st['rms']>=report['rms']:continue
                q=full_area_response(W,128,3)[0]+physical_fixed
                if abs(q-target)>=abs(current-target):continue
                _,gg=bank(W,data,256,A)
                row=dict(metric=st,cap_curvature=gg['curvature'],area=q,factor=fac,weight=weight,cone=info)
                seen.append(row)
                if gg['twice_radius']>=9.61 or gg['support'][0]<=.008 or gg['area_min']<.35 or gg['curvature']>=geo['curvature']+.01:continue
                score=st['log']/report['log']+.35*abs(q-target)/max(.02,abs(current-target))+.5*max(0,.955*gg['curvature']-1)/max(.025,.955*geo['curvature']-1)
                cand.append((score,W.delta.copy(),row))
        del D
        logs.append(seen);accepted=False
        for _,coef,row in sorted(cand,key=lambda z:z[0])[:8]:
            W.delta=coef;cn,gg=bank(W,data,4096,A);q=full_area_response(W,384,8)[0]+physical_fixed
            if gg['curvature']>=geo['curvature'] or gg['twice_radius']>=9.61 or gg['support'][0]<=.008 or gg['area_min']<.35 or abs(q-target)>=abs(current-target):continue
            report=held.report(coef)
            item=dict(iteration=it+1,full_registered_metric=report,true_geometry=gg,physical_area=q,
                      area_target=target,relative_soft_area_error=(q-target)/soft,selected=row)
            history.append(item);geo,ct=gg,cn;accepted=True
            print('NEW_PHYSICAL_SPHERE_REDUCES_COMPLETE_STRAIN_CURVATURE_AND_AREA_DISCREPANCY',json.dumps(item),flush=True)
            data['new_ray_world_coefficients']=coef.copy()
            np.savez_compressed(out/cfg['parent_member'],**data)
            break
        if not accepted:
            W.delta=z0;print('NO_NEW_ACCEPTED_ACTUAL_PHYSICAL_MAP',it+1,json.dumps(seen),flush=True);break
    (out/'native-physical-sphere-target-area-and-strain-history.json').write_text(json.dumps(dict(physical=history,trials=logs)))


if __name__=='__main__':main()
