"""Jointly vary true radial shapes and positive sphere clocks with both material signs retained."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,bmat
from scipy.spatial.transform import Rotation
from r940_construct_hersch_centered_green_charts_on_the_three_complete_nonconvex_rolling_spheres import Pullback,sphere,unit,local_frame,witnesses
from r940_recover_dense_actual_smooth_normal_and_radial_jets_on_the_spectrally_corrected_nonconvex_rolling_sphere import use
from r940_repair_the_three_nonconvex_rolling_spheres_at_their_actual_smooth_focal_peaks import additions
from r940_adjust_an_entire_nonconvex_rolling_sphere_using_six_spectral_rows_two_moments_and_a_protected_axial_width import eval_caps,applied,local_prices
from r940_put_one_finite_common_negative_curvature_site_and_genuine_radial_physical_steps_in_the_opened_sphere import tensors,tangent


def axial(p,c,d):
    return np.maximum(0,1+(p@c.T-1)/(1-np.cos(d)))**4


def repair_values(p,data):
    c=data['centers'];a=data['quadratic'];h=data['constant'];w=data['coeff']
    return (axial(p,c,data['radii'])*(.5*np.einsum('ni,kij,nj->nk',p,a,p)+h))@w


class Body(Pullback):
    def __init__(self,green,repair,c,r):
        u=green['raw_directions'];x=green['x']+repair_values(u,repair)[:,None]*u
        super().__init__(green['directions'],x,green['faces'])
        self.origin_x=x.copy();self.bank=axial(u,c,r)[:,:,None]*u[:,None,:]
    def change(self,coeff):
        self.x=self.origin_x+np.einsum('nkj,k->nj',self.bank,coeff)
    def field(self,n,ds,do_bank=False):
        ix,hit=self.locate(n);iv=self.inv[ix]
        v=np.einsum('nij,nj->ni',iv,n);h=v.sum(axis=1);w=v/h[:,None];tri=self.x[self.f[ix]]
        X=np.einsum('ni,nij->nj',w,tri)
        D=(tri-X[:,None]).transpose(0,2,1)@iv/h[:,None,None]
        ell=iv.sum(axis=1)/h[:,None]
        if not do_bank:return X,D@ds,D,ell,float(hit.min())
        local=self.bank[self.f[ix]];xp=np.einsum('ni,nikj->nkj',w,local)
        grad=np.einsum('nkji,nil->nkjl',(local-xp[:,None]).transpose(0,2,3,1),iv@ds)/h[:,None,None,None]
        return X,D@ds,D,ell,float(hit.min()),xp,grad


def velocity(n,ds,c):
    dot=n@c.T;a=np.maximum(0.,(dot-.15)/.85);phi=a**3;dphi=3*a*a/.85
    tang=c[None]-n[:,None]*dot[:,:,None];curl=np.cross(n[:,None,:],c[None,:,:])
    dc=np.einsum('ki,nil->nkl',c,ds)
    dt=-np.einsum('ni,nkl->nkil',n,dc)-dot[:,:,None,None]*ds[:,None]
    dr=np.cross(ds.transpose(0,2,1)[:,:,None,:],c[None,None,:,:]).transpose(0,2,3,1)
    v=np.concatenate((tang*phi[:,:,None],curl*phi[:,:,None]),axis=1)
    j0=dt*phi[:,:,None,None]+tang[:,:,:,None]*(dphi[:,:,None]*dc)[:,:,None,:]
    j1=dr*phi[:,:,None,None]+curl[:,:,:,None]*(dphi[:,:,None]*dc)[:,:,None,:]
    return v,np.concatenate((j0,j1),axis=1)


def compose(n,ds,c,coef):
    # Each normalized Euler update is individually a diffeomorphism; the
    # uniform differential bound follows from |psi'|<=3/.85.
    ns=max(1,int(np.ceil((2+3/.85)*np.sum(abs(coef))/.19)))
    step=coef/ns
    for _ in range(ns):
        v,dv=velocity(n,ds,c)
        q=n+np.einsum('nki,k->ni',v,step);dq=ds+np.einsum('nkil,k->nil',dv,step)
        length=np.linalg.norm(q,axis=1);n=q/length[:,None]
        ds=(dq-n[:,:,None]*np.einsum('ni,nil->nl',n,dq)[:,None,:])/length[:,None,None]
    return n,ds


def registration(d,R,states,centers):
    n=d@R.T;ds=np.einsum('ij,njk->nik',R,local_frame(d))
    for step in states:n,ds=compose(n,ds,centers,step)
    return n,ds


def evaluate(B,d,R,states,c,co,weights=None,deriv=False):
    n,ds=registration(d,R,states,c);return evaluate_at(B,n,ds,co,weights,c,deriv)


def evaluate_at(B,n,ds,data,weights,c,deriv=False):
    x0,L=data
    fields=B.field(n,ds,do_bank=deriv);X,DX,D,ell,hit=fields[:5]
    T=DX@L.transpose(0,2,1);G=T.transpose(0,2,1)@T
    val,ev=np.linalg.eigh(G)
    ss=np.sqrt(np.maximum(val,1e-16))
    er=np.log(np.maximum(val,1e-16))
    out=dict(peak=float(np.max(abs(er))),rms=float(np.sqrt(np.mean(er**2))),lambdas=[float(val.min()),float(val.max())],hit=hit,X=X)
    if weights is None:return out
    mask=[];mac=[]
    for sg,w in zip((1,-1),weights):
        a=x0-w@x0;b=X-w@X;uu,sv,vh=np.linalg.svd((a*w[:,None]).T@b)
        O=uu@np.diag([1,1,sg*np.linalg.det(uu@vh)])@vh
        residual=b-a@O;m=np.sqrt(np.sum(w[:,None]*residual**2));mac.append(m);mask.append(w[:,None]*residual/max(m,1e-12))
    out['mac']=np.array(mac)
    if not deriv:return out
    xp,dd=fields[5:];v,dv=velocity(n,ds,c)
    xr=np.einsum('nij,nkj->nki',D,v)
    dxr=np.einsum('nij,nkjl->nkil',D,dv)-np.einsum('nki,nl->nkil',xr,np.einsum('ni,nil->nl',ell,ds))-np.einsum('nil,nk->nkil',DX,np.einsum('ni,nki->nk',ell,v))
    C=np.concatenate((dd,dxr),axis=1)
    # Both eigendirections and their two bisectors constrain the full tensor.
    J=[];res=[]
    for direction in ((1.,0.),(0.,1.),(.7071067811865476,.7071067811865476),(.7071067811865476,-.7071067811865476)):
        e=ev@np.array(direction);te=np.einsum('nij,nj->ni',T,e)
        log_g=np.log(np.einsum('ni,ni->n',te,te))
        vv=np.einsum('nij,nj->ni',L.transpose(0,2,1),e)
        J.append(2*np.einsum('ni,nkil,nl->nk',te,C,vv)/np.exp(log_g)[:,None])
        res.append(log_g)
    New=np.concatenate((xp,xr),axis=1)
    out['J']=np.vstack(J);out['res']=np.concatenate(res)
    out['mJ']=np.array([np.einsum('ni,nki->k',w,New) for w in mask])
    return out


def basis_ids(raw,old,large):
    cc=sphere(1)[0];pr=np.vstack((raw['p'][-10:],old['center'],large['width_dirs']))
    rad=np.minimum(.98,.79*np.arccos(np.clip(cc@pr.T,-1,1)).min(axis=1))
    good=rad>.22;return cc[good],rad[good]


def physical_guards(raw,saddle,small,large,extra,repair,centers,radii):
    p=np.vstack((raw['p'],raw['guard_p'],extra['p']));E=np.stack([tangent(u) for u in p])
    z=tuple(np.concatenate((raw[i],raw[j],extra[k])) for i,j,k in
               [('rho','guard_rho','r'),('spherical_gradient','guard_g','g'),('spherical_hessian','guard_H','H')])
    z=use(z,p,E,saddle,small,large)
    z=applied(z,additions(p,E,*[repair[k] for k in ('centers','radii','quadratic','constant')]),repair['coeff'])
    return z,eval_caps(p,E,centers,radii)


def base_data(B,d):
    x,T,_,_,_=B.field(d,local_frame(d))
    return x,np.linalg.inv(np.linalg.cholesky(T.transpose(0,2,1)@T))


def measures(a,b,iterations):
    out=[witnesses(a,b,sg,iterations) for sg in (1,-1)]
    return [q[0] for q in out],np.array([q[1][-1][0] for q in out])


def solve_phase(q,stage,initial,terminal,raw,saddle,smaller,larger,extra,rep,out,j):
    c,r=basis_ids(raw,saddle,larger);C=sphere(q['clock_level'])[0]
    B=Body(terminal,rep,c,r);B0=initial;z,b=physical_guards(raw,saddle,smaller,larger,extra,rep,c,r)
    d=sphere(q['working_level'])[0];v=sphere(q['validation_level'])[0];co=base_data(B0,d);cv=base_data(B0,v)
    ds0=sphere(2)[0];co0=base_data(B0,ds0);dc=local_frame(ds0)
    rotations=np.concatenate(([np.eye(3)],Rotation.random(q['starts'],random_state=317).as_matrix()))
    rows=[]
    for i,R in enumerate(rotations):
        z0=evaluate_at(B,ds0@R.T,np.einsum('ij,njk->nik',R,dc),co0,None,C)
        x0=co0[0]-co0[0].mean(axis=0);x=z0['X']-z0['X'].mean(axis=0);sv=np.linalg.svd(x0.T@x/len(x),compute_uv=False)
        m=np.sqrt(max(0.,np.sum(x*x+x0*x0)/len(x)-2*sv.sum()))
        rows.append((z0['rms'],z0['peak'],float(m),i))
    trial=set([0,5])
    for lo,hi in zip(np.arange(0,4,.2),np.arange(.2,4.2,.2)):
        group=[rr for rr in rows if lo<=rr[2]<hi];trial.update(x[3] for x in sorted(group)[:4])
    trial.update(x[3] for x in sorted(rows,key=lambda v:v[1])[:14])
    threshold=q['macro_target'] if j==2 else q['middle_target']
    accepted=[];rank=[]
    for i in sorted(trial):
        R=rotations[i];q0=evaluate_at(B,ds0@R.T,np.einsum('ij,njk->nik',R,dc),co0,None,C)
        ww,mac=measures(co0[0],q0['X'],q['initial_witness_iterations'])
        rank.append((max(0.,threshold-min(mac)),q0['rms'],q0['peak'],i,mac.tolist()))
    rsel=min(rank);idx=rsel[3];R=rotations[idx]
    coef=np.zeros(len(c));states=[];n,ds=registration(d,R,states,C)
    first=evaluate_at(B,n,ds,co,None,C);weights,macro=measures(co[0],first['X'],q['witness_iterations'])
    # A strict displacement constraint applies only at the terminal phase.
    target=min(threshold,float(macro.min())-.002)
    print('ACTUAL INITIAL JOINT CORRESPONDENCE',j,idx,'threshold',target,'prices',first['peak'],first['rms'],'signed',macro,flush=True)
    z0=applied(z,b,coef);parent_focus=float(np.max(abs(tensors(*z0)[2]))*q['tube'])
    active_floor=max(q['guard_bound'],parent_focus+.00001);inc=0
    full=evaluate_at(B,n,ds,co,weights,C,True)
    probe=np.sin(np.arange(full['J'].shape[1])+.37)/np.sqrt(full['J'].shape[1]);m=len(c);epsilon=2e-6
    fd=[]
    for sg in (-1.,1.):
        B.change(sg*epsilon*probe[:m]);nn,dn=compose(n,ds,C,sg*epsilon*probe[m:])
        check=evaluate_at(B,nn,dn,co,weights,C,True);fd.append(np.r_[check['res'][:2*len(n)],check['mac']])
    B.change(coef)
    analytic=np.r_[full['J'][:2*len(n)]@probe,full['mJ']@probe]
    discrepancy=abs(analytic-(fd[1]-fd[0])/(2*epsilon))
    print('ACTUAL JOINT PHYSICAL AND CLOCK DERIVATIVE',j,'q50/q95/max',np.percentile(discrepancy,[50,95,100]),'two signed rows',discrepancy[-2:],flush=True)
    for it in range(q['steps']):
        cur=evaluate_at(B,n,ds,co,weights,C,True)
        if it and it%5==0:
            weights,macro=measures(co[0],cur['X'],q['witness_iterations'])
            cur=evaluate_at(B,n,ds,co,weights,C,True)
        ph=applied(z,b,coef);gc,gb,current_focus,_=local_prices(ph,b,q['tube'])
        # Enforce the stronger of a true reduction above one and preservation
        # of all measured signed curvatures at a geometry-feasible parent.
        m=len(c);nc=cur['J'].shape[1];mat=csr_matrix(cur['J'])
        P=csr_matrix(np.c_[gc,np.zeros((len(gc),nc-m))])
        gm=gb+max(0.,active_floor-.996)
        A=bmat([[mat,-mat,-np.ones((mat.shape[0],1))],[-mat,mat,-np.ones((mat.shape[0],1))],
                [P,-P,np.zeros((len(gc),1))],[-csr_matrix(cur['mJ']),csr_matrix(cur['mJ']),np.zeros((2,1))],
                [csr_matrix(np.ones((1,nc))),csr_matrix(np.ones((1,nc))),np.zeros((1,1))]],format='csr')
        rhs=np.r_[-cur['res'],cur['res'],gm,cur['mac']-target,q['trust']]
        lp=linprog(np.r_[np.full(2*nc,q['penalty']),1.],A_ub=A,b_ub=rhs,
                   bounds=[(0,q['physical_component'])]*m+[(0,q['clock_component'])]*(nc-m)
                         +[(0,q['physical_component'])]*m+[(0,q['clock_component'])]*(nc-m)+[(0,None)],method='highs')
        if not lp.success:break
        D=lp.x[:nc]-lp.x[nc:2*nc];ok=False
        for tau in (1.,.5,.25,.125,.0625,.03125,.015625):
            co1=coef+tau*D[:m];step=tau*D[m:]
            if np.sum(abs(co1))>q['added_displacement_budget']:continue
            pz=applied(z,b,co1);G,II,k,sup=tensors(*pz);foc=float(np.max(abs(k))*q['tube'])
            if foc>active_floor+1e-6 or sup.min()<.98:continue
            n1,ds1=compose(n,ds,C,step);B.change(co1)
            rr=evaluate_at(B,n1,ds1,co,weights,C)
            if rr['peak']<cur['peak']-2e-6 and rr['mac'].min()>=target-.00002:
                coef=co1;states.append(step);n,ds=n1,ds1;ok=True
                accepted.append([it,tau,rr['peak'],rr['rms'],rr['mac'].tolist(),foc,float(sup.min())]);break
        if not ok:B.change(coef);break
        inc+=1
    wf=evaluate_at(B,n,ds,co,weights,C);W,mac=measures(co[0],wf['X'],q['witness_iterations']*2)
    vi=evaluate(B,v,R,states,C,cv,None);V,vm=measures(cv[0],vi['X'],q['witness_iterations']*2)
    phase=dict(phase=j,stage=stage,working_level=q['working_level'],validation_level=q['validation_level'],selected=idx,
               first_peak=first['peak'],first_rms=first['rms'],initial_marks=macro.tolist(),radius=q['tube'],
               initial_geometry=parent_focus,steps=accepted,working=wf['peak'],independent=vi['peak'],rms=vi['rms'],
               extrema=vi['lambdas'],macro=vm.tolist(),independent_hit=vi['hit'],physical_l1=float(np.sum(abs(coef))),
               min_checked_macro=target)
    print('WHOLE JOINT CARTESIAN AND MATERIAL RESULT',json.dumps(phase),flush=True)
    np.savez_compressed(out/f'joint-physical-and-positive-sphere-clock-{j}.npz',centers=c,radii=r,coeff=coef,rotation=R,
                        clock_centers=C,clock_steps=np.asarray(states),directions=v,x0=cv[0],x1=vi['X'],measure=V,search_table=rows)
    return phase


def main():
    q=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    green,raw,sp,prev,dense,repair=map(Path,sys.argv[3:9]);stage=q['mesh_stage']
    charts=sorted(green.rglob(f'physical-green-chart-{stage}-*.npz'));rr=sorted(raw.rglob('phase-*-complete-material-rays.npz'))
    pa=sorted(raw.rglob('physical-nonconvex-*.npz'));sc=sorted(sp.rglob('physical-spectral-step-*.npz'))
    st=sorted(prev.rglob('new-spatial-spectrum-and-curvature-phase-*.npz'));dd=sorted(dense.rglob('additional-true-shell-jets-*.npz'))
    rp=sorted(repair.rglob('repaired-smooth-rolling-section-*.npz'))
    assert len(charts)==len(rr)==len(pa)==len(dd)==len(rp)==3 and len(sc)==len(st)==2
    B0=Body(np.load(charts[0]),np.load(rp[0]),np.empty((0,3)),np.empty(0))
    reports=[]
    for j in q['phases']:
        reports.append(solve_phase(q,stage,B0,np.load(charts[j]),np.load(rr[j]),np.load(pa[j]),np.load(sc[j-1]),np.load(st[j-1]),
                                  np.load(dd[j]),np.load(rp[j]),out,j))
        (out/'finite-physical-and-material-solves.json').write_text(json.dumps(reports,indent=2))


if __name__=='__main__':main()
