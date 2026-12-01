"""Fixed H92 metric and curvature extrema and named ordered sphere partners at their actual material loads."""
import numpy as np
from numpy.polynomial.legendre import Legendre
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import Chart,jd,unary
from r935_fourier_cartesian_third_and_fourth_fields_on_the_whole_elliptic_material import append
from r935_oblique_threefold_cartesian_positions_and_directed_endpoint_coefficients import add_phase
from r935_actual_finite_tensors_and_two_material_registrations_on_the_quartic import rows
from r935_the_bounded_high_order_response_of_the_two_actual_secondary_bodies import Piece
from r935_two_conjugate_legs_with_one_actual_moving_initial_diameter import anchor


def native_charts(model,axis,modes,fields,n,w):
    R=np.diag([-1.,-1.,1.])
    def one(n):
        C=Chart(model,n,w,modes)
        u=np.eye(3)[np.argmin(abs(n),axis=1)];u-=n*np.sum(n*u,axis=1)[:,None];u/=np.linalg.norm(u,axis=1)[:,None]
        x,y,z=np.stack((n,u,np.cross(n,u),-n,np.zeros_like(n),-n),axis=1).transpose(2,0,1)
        one=z*0;one[:,0]=1;v=jd(z,z);S=one-v
        b=model['b'];a=model['a'];U=b*one+(1-b)*v+a*jd(v,S)
        bias=model.get('secondary_bias',0.)
        if bias:U+=bias*jd(jd(v,S),2*v-one)
        R0=np.sqrt(U[:,0])
        Rj=unary(U,R0,.5/R0,-.25/R0**3);inv=unary(U,1/R0,-.5/R0**3,.75/R0**5)
        Uv=(1-b+a)*one-2*a*v
        if bias:Uv+=bias*(-one+6*v-6*jd(v,v))
        Rp=jd(jd(z,Uv),inv)
        A0=Legendre(model['A']);at=lambda f:unary(z,f(z[:,0]),f.deriv()(z[:,0]),f.deriv(2)(z[:,0]))
        A=at(A0);Ap=at(A0.deriv());cc=(12*jd(jd(z,Rj),A)-jd(S,jd(Rj,Ap)+8*jd(Rp,A)))/9
        zeta=x+1j*y;z2=jd(zeta,zeta);z3=jd(z2,zeta);z4=jd(z2,z2)
        V=jd(A,z4)/3+2*jd(jd(S,A),z2.conj())/3
        C.X=np.stack((jd(Rj,x),jd(Rj,y),z),axis=-1)*axis
        C.V=np.stack((V.real,V.imag,jd(cc,z3.real)),axis=-1)/axis
        tangent=C.X[:,1:3];C.L=np.linalg.inv(np.linalg.cholesky(tangent@tangent.swapaxes(1,2)))
        for field in fields:append(C,field,axis)
        return C
    return one(n),one(n@R),R


def retrieve(w,held,original,stride):
    raw=[u.copy() for u in held[0].labels[::stride]];weights=list(held[0].weights[::stride])
    key=lambda a:tuple(float(x) for x in a)
    ids={key(z):j for j,z in enumerate(raw)};requests=[];R=held[2]
    def add(z,leg):
        z=np.asarray(z,dtype=float)
        if leg:z=z@R
        k=key(z)
        if k not in ids:ids[k]=len(raw);raw.append(z);weights.append(0.)
        return ids[k]
    for parent,b in enumerate(original['branches']):
        o=b['held'];ts=sorted({q['meridian_load'] for q in o['phases']})
        for n in o['anchor']['diameter_material']:add(n,0)
        for n in o['anchor']['explicit_pair']['material_labels']:add(n,0)
        inputs=[('held',v['physical_leg'],v['meridian_load'],o['radius'],v) for v in o['phases']]
        from fractions import Fraction
        old_full=np.nextafter(float(Fraction(b['endpoint']['diameter_upper'])/10),np.inf)
        for i,legrows in enumerate(b['at_full_upper']):
            if len(legrows)!=len(ts):raise ValueError('inconsistent number of original full-radius phases')
            inputs.extend(('at_full_upper',i,t,old_full,q) for t,q in zip(ts,legrows,strict=True))
        for scope,side,t,tau,r in inputs:
            s,p,q=r['ball_pair']
            requests.append(dict(parent=parent,scope=scope,side=side,load=t,old_tau=tau,
                grams=[(add(v['label'],side),v['spectrum']) for v in r['worst_grams']],
                curvature=add(r['curvature_label'],side),old_curvature_ratio=r['curvature_ratio'],
                sign=int(s),source=add(p,side),target=add(q,side),old_gap=r['ball_gap']))
    n=np.asarray(raw);wt=np.asarray(weights);lookup={key(v):j for j,v in enumerate(held[0].labels)}
    if all(key(z) in lookup for z in raw):
        from copy import copy
        take=[lookup[key(z)] for z in raw]
        def part(c):
            b=copy(c)
            for name in ('labels','X','L','P','V'):setattr(b,name,getattr(c,name)[take])
            b.weights=wt
            return b
        grid=part(held[0]),part(held[1]),R
    else:
        # Evaluate the saved binary labels themselves if a new BLAS or quadrature build changed a node.
        C,B,R=native_charts(w.model,w.axis,w.modes,w.fields,n,wt)
        donor=w.transfer
        D,E,_=native_charts(donor.model,donor.axis,donor.modes,donor.first,n,wt)
        for c,g in ((C,D),(B,E)):
            add_phase(g,donor.model,donor.axis,donor.oblique,donor.bearing)
            c.P=np.concatenate([c.P,*[g.six(p)-g.X for p in donor.end]],axis=2);c.dim+=9*donor.n
        grid=C,B,R
    return grid,requests


def history(grid,requests,p,cor,spec,cfg,order=None,ix=None,whole=None,piece=Piece):
    C,B,R=grid;linear=order is not None
    ends=[piece(c,p,cor,spec,1.,order,ix) for c in (C,B)]
    if linear:
        ax,dD,rs,Q=anchor(*ends,R,None,cfg,True)
        H=Q.T@Q;rhs=-Q.T@rs
    else:ax=anchor(*ends,R,None,cfg,False)
    tau=.1*ax['D'] if whole is None else float(np.nextafter(float(whole/10),np.inf))
    groups={}
    for j,row in enumerate(requests):groups.setdefault((row['side'],row['load']),[]).append((j,row))
    out=[];peak=0.;cur=0.;gap=np.inf
    def equation(v,j):
        nonlocal H,rhs
        H+=np.outer(j,j);rhs-=v*j
    for (side,t),items in groups.items():
        c=ends[side] if t==1 else piece(grid[side],p,cor,spec,t,order,ix)
        Y=c.X;T=Y[:,1:3];Z=Y[:,3:];F=Y[:,0]
        I=T@T.swapaxes(1,2);ii=np.linalg.inv(I);L=np.linalg.inv(np.linalg.cholesky(I))
        n=np.cross(T[:,0],T[:,1]);area=np.linalg.norm(n,axis=1)
        if min(area)<1e-10:raise ValueError('singular current tangent at a historical label')
        n/=area[:,None]
        V=c.L@T;ge,gu=np.linalg.eigh(V@V.swapaxes(1,2))
        J=np.einsum('nkd,nd->nk',Z,n)[:,[0,1,1,2]].reshape(-1,2,2)
        ke,ku=np.linalg.eigh(L@J@L.swapaxes(1,2))
        used_g=set();used_k=set();used_b=set()
        for index,r in items:
            gram=[];i=r['curvature']
            cur=max(cur,tau*max(abs(ke[i])))
            if linear and i not in used_k:
                used_k.add(i)
                for h,kappa in enumerate(ke[i]):
                    if tau*abs(kappa)<=cfg['knee']:continue
                    a=ku[i,:,h]@L[i];coef=np.array([a[0]**2,2*a[0]*a[1],a[1]**2])
                    g=ii[i]@T[i]@(coef@Z[i])
                    d=np.zeros((1,6,3));d[0,3:]=coef[:,None]*n[i]
                    d[0,1:3]=-g[:,None]*n[i]-2*kappa*a[:,None]*(a@T[i])
                    grad=tau*np.sign(kappa)*rows(c,[i],d)[0]+.1*abs(kappa)*dD
                    wt=cfg['curvature_weight']*cfg['historical_row_weight']
                    equation(wt*(tau*abs(kappa)-cfg['knee']),wt*grad)
            for j,_ in r['grams']:
                gram.append(ge[j]);peak=max(peak,max(abs(ge[j]-1)))
                if linear and j not in used_g:
                    used_g.add(j)
                    for h in (0,1):
                        a=gu[j,:,h]@c.L[j];q=gu[j,:,h]@V[j]
                        d=np.zeros((1,6,3));d[0,1:3]=2*a[:,None]*q
                        wt=cfg['peak_weight']*cfg['historical_row_weight']
                        equation(wt*(ge[j,h]-1),wt*rows(c,[j],d)[0])
            gaps=[]
            for source,target in ((r['source'],r['target']),(r['target'],r['source'])):
                u=F[target]-F[source];h=float(u@u);un=float(n[source]@u)
                for sign in (-1,1):
                    y=h/tau**2-2*sign*un/tau;gaps.append(y);gap=min(gap,y)
                    k=(source,target,sign)
                    if linear and y<cfg['ball_margin'] and k not in used_b:
                        used_b.add(k);e=u-sign*tau*n[source]
                        ds=np.zeros((1,6,3));dt=np.zeros_like(ds)
                        ds[0,0]=2*e/tau**2;dt[0,0]=-ds[0,0]
                        pr=ii[source]@T[source]@u
                        ds[0,1:3]=(-2*sign/tau)*pr[:,None]*n[source]
                        gt=2*h/tau**3-2*sign*un/tau**2
                        grad=rows(c,[source],ds)[0]+rows(c,[target],dt)[0]+.1*gt*dD
                        wt=cfg['ball_weight']*cfg['historical_row_weight']
                        equation(wt*(cfg['ball_margin']-y),wt*grad)
            if not linear:out.append(dict(request=index,current_gram_spectra=gram,current_signed_curvatures=ke[i],
                both_orders_and_signs=gaps,current_original_gap=gaps[(r['sign']+1)//2]))
    metrics=[peak,cur,gap,ax['material_ratio_to_observed_D']]
    obs=dict(metrics=metrics,radius=tau,rows=out,score=np.log1p(peak)+cfg['curvature_weight']*np.log1p(max(0,cur-1))+
        cfg['ball_weight']*max(0,-gap)+cfg['amplitude_weight']*max(0,.3-metrics[3]))
    return (obs,H,rhs) if linear else obs
