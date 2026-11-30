"""Finite minimax spatial trials using both principal curvatures and the two measured nearby shoulder partners."""
import numpy as np
from scipy.optimize import linprog
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940b_leave_the_stationary_physical_metric_along_a_full_time_quadratic_spatial_path import geometry,label
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration,diameter
from r940c_corotating_material_neighborhoods_and_opposed_spatial_phase_rates import site
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def cdistance(q,d):
    # Conservative bound on either old witness motion when its exact labels could not be recovered.
    sg=0.;offset=d.old_d+.02
    for v,z in zip(q[:d.local],d.spec,strict=True):
        _,_,_,dt,dp,o,a,b,*_=z;m=abs(a)*dt+abs(b)*min(1.,dp)
        sg+=abs(v)*(1. if o==0 else m if o==1 else .5*m*m)
    rates=q[d.local:].reshape(3,2,3)[:,:,0]
    return sg+np.linalg.norm(rates[:,0])+offset*np.linalg.norm(rates[:,1])


@measured('C19_full_updated_separate_angle_measurements_and_rolling_partners')
def observe(d,q,steps,full):
    ix=np.arange(d.n);parts=d.parts(q);y0=d.value(parts,ix,0,False);P0=y0[:,0];D,dp=diameter(P0)
    active_older=np.linalg.norm(P0[d.oldpair[0]]-P0[d.oldpair[1]])
    if active_older>D+1e-10:raise ArithmeticError('diameter omitted a sampled witness')
    safe=D if d.located else max(D,d.old_d+2*cdistance(q,d))
    if np.max(abs(q))==0:safe=max(safe,d.old_d)
    keep=np.unique(np.r_[np.linspace(0,d.n-1,770,dtype=int),np.argmax(P0,axis=0),np.argmin(P0,axis=0),dp,d.oldpair])
    rec=dict(D=safe,sampled_D=D,older_chord=active_older,dp=dp,prior_witness_found=d.located,eta=0.,curvature=0.,
             ball=None,lower=0.,upper=0.,phases=[],ratio=0.,alignment=None,angles=d.angles)
    for j in range(0,d.angles,d.angles//steps):
        z=d.value(parts,ix,j,False);E,K,V,L,N=spectra(z,d.target(ix,j,False))
        en=np.max(abs(E),axis=1);kn=np.max(abs(K),axis=1)*(.1*safe);i=int(np.argmax(en));b=int(np.argmax(kn))
        step=dict(j=j,eta=en[i],curvature=kn[b],metric_site=label(d,i),curvature_site=label(d,b),
                  active=np.unique(np.r_[np.argsort(en)[-20:],np.argsort(kn)[-24:],d.hot]))
        rec['eta']=max(rec['eta'],en[i]);rec['curvature']=max(rec['curvature'],kn[b])
        if full:
            worst,pairs=geometry(d,z,safe)
            for i,k,sign in d.contact:
                v=z[k,0]-z[i,0];de=float(2*sign*.1*safe*(N[i]*d.orientation[i])@v-v@v)
                pairs.append(dict(kind='carried',sign=sign,source=label(d,i),target=label(d,k),defect=de))
            step['pairs']=pairs;worst=max(pairs,key=lambda x:x['defect'])
            rec['ball']=worst['defect'] if rec['ball'] is None else max(rec['ball'],worst['defect'])
            if j:
                orig=d.shift(keep,j);r=registration(P0[orig],z[keep,0],22)
                if r['lower']>=rec['lower']:rec['lower']=r['lower'];rec['alignment']=(j,orig,keep,r['components'])
                rec['upper']=max(rec['upper'],r['finite_upper'])
        rec['phases'].append(step)
    rec['ratio']=rec['lower']/safe
    return rec


def rows(d,q,obs):
    parts=d.parts(q);D=obs['D'];dp=np.array(obs['dp']);y0=d.value(parts,dp,0,False)
    e=y0[0,0]-y0[1,0];norm=np.linalg.norm(e);raw_D=np.einsum('i,ik->k',e/norm,np.diff(-d.columns(dp,0)[:,0],axis=0)[0])
    # The conservative fallback scale is nonsmooth. Its derivative is not used to infer feasibility.
    DD=raw_D if D<=norm+1e-11 else np.zeros_like(raw_D)
    rows=[];rhs=[];kind=[]
    def put(k,a,b):rows.extend(np.atleast_2d(a));rhs.extend(np.atleast_1d(b));kind.extend([k]*len(np.atleast_2d(a)))
    for h in obs['phases']:
        j=h['j'];idx=h['active'];Y=d.value(parts,idx,j,False);Z=d.columns(idx,j);T=Y[:,1:3];I=T@T.swapaxes(1,2)
        E,K,V,L,n=spectra(Y,d.target(idx,j,False));A=L@T
        B=np.einsum('nij,njdk->nidk',L,Z[:,1:3])
        _,vg=np.linalg.eigh(A@A.swapaxes(1,2))
        for s in range(2):
            vv=vg[:,:,s];av=np.einsum('ni,nid->nd',vv,A);bv=np.einsum('ni,nidk->ndk',vv,B)
            gr=2*np.einsum('nd,ndk->nk',av,bv)
            for v in (-1,1):put(0,v*gr,-v*E[:,s])
            vt=V[:,:,s];w=np.column_stack((vt[:,0]**2,2*vt[:,0]*vt[:,1],vt[:,1]**2))
            H=np.einsum('ni,nij->nj',w,Y[:,3:]);vtan=np.einsum('ni,nij->nj',vt,T)
            gamma=np.linalg.solve(I,np.einsum('nid,nd->ni',T,H)[...,None])[...,0]
            Hc=np.einsum('ni,nidk->ndk',w,Z[:,3:])-np.einsum('ni,nidk->ndk',gamma,Z[:,1:3])
            dV=np.einsum('ni,nidk->ndk',vt,Z[:,1:3])
            dK=.1*D*(np.einsum('nd,ndk->nk',n,Hc)-2*K[:,s,None]*np.einsum('nd,ndk->nk',vtan,dV))
            dK+=.1*K[:,s,None]*DD
            for sign in (-1,1):put(1,sign*dK,1-sign*.1*D*K[:,s])
        for p in h['pairs']:
            if p['defect']<-.02:continue
            m=site(d.names,d.material,p['source']);k=site(d.names,d.material,p['target'])
            if m==k:continue
            ii=np.array([m,k]);x=d.value(parts,ii,j,False);Jac=d.columns(ii,j)
            tang=x[0,1:3];normal=np.cross(*tang)*d.orientation[m];normal/=np.linalg.norm(normal)
            gap=x[1,0]-x[0,0];length=np.linalg.norm(gap)
            if length<1e-8:continue
            coef=np.linalg.solve(tang@tang.T,tang@gap)
            dn=-np.einsum('a,d,adk->k',coef,normal,Jac[0,1:3]);sgn=p['sign']
            derivative=2*(sgn*.1*D*normal-gap)@(Jac[1,0]-Jac[0,0])+2*sgn*.1*(D*dn+(gap@normal)*DD)
            scale=max(length**2,.0001);put(2,derivative/scale,-p['defect']/scale)
    j,orig,final,components=obs['alignment']
    for c in components:
        ids=c['indices'];a=orig[ids];b=final[ids];w=c['weights'];R=c['rotation']
        F=d.value(parts,a,0,False)[:,0];G=d.value(parts,b,j,False)[:,0]
        e=G-F@R.T-c['translation'];val=np.sqrt(max(0.,c['lower_squared']))
        if val<1e-12:continue
        zz=d.columns(b,j)[:,0]-np.einsum('ij,njk->nik',R,d.columns(a,0)[:,0])
        der=np.einsum('n,ni,nik->k',w,e,zz)/(D*val)-val*DD/D**2
        put(3,-der,val/D-.3)
    return np.array(rows),np.array(rhs),np.array(kind)


@measured('C19_joint_label_minimax_upper_and_lower_metric_curvature_contact_and_both_alignment_components')
def solve(grids,q,obs):
    bb=[rows(d,q,r) for d,r in zip(grids,obs,strict=True)]
    J,h,k=[np.concatenate([o[i] for o in bb]) for i in range(3)];n=len(q);A=np.column_stack((J,-np.eye(4)[k]))
    sol=[]
    for trust,weights in ((.001,(1,6,4,2)),(.005,(1,8,4,2)),(.015,(2,8,6,3)),(.025,(1,3,4,9))):
        f=np.r_[np.zeros(n),weights];r=linprog(f,A_ub=A,b_ub=h,bounds=[(-trust,trust)]*n+[(0,None)]*4,method='highs')
        if r.success:sol.append((r.x[:n],dict(trust=trust,weights=weights,slacks=r.x[n:],objective=r.fun)))
    return sol
