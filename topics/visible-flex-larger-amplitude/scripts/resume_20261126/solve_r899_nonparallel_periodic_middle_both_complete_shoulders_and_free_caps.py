#!/usr/bin/env python3
"""Run 106: exact periodic center, two independent full isometric disks, and simultaneous physical four-sector shoulders."""
import argparse
import os
from pathlib import Path
import numpy as np
import r899_fixed_initial_geometry_and_cartesian_profiles as ref
from r899_actual_periodic_rectifying_middle import curve,eta_data,geometry,midpoint_shift
from r899_true_full_rim_and_two_ended_support import Words,Rim
from r899_diagonal_material_paths_on_actual_initial_sphere import material_paths
from r899_joint_nonparallel_middle_and_full_shoulders import Surface,RollGrid,cap_polar,center,flat_ref,metrics
from r899_whole_darboux_periods_and_signed_normal_balls import (
    axes,label_geometry,transfer,transverse_period,angular_joins,norms,frame,identify,write,mesh_arrays,balls,meshfile,image_report,normal_summary)


MODES=('cylindrical-forward','cylindrical-reverse','rectifying-forward','rectifying-reverse')
PARAMS=('material_Gauss','angular','radial','soft_end_per_cell','base_fourier','base_radial',
        'extra_fourier','extra_radial','GN_rounds','GN_directions','phase_intervals','cap_harmonics')
LEVELS=((14,64,10,3,3,6,2,2,6,8,9,2),(22,104,17,4,5,9,3,3,9,12,17,3),
        (32,152,26,5,8,12,4,4,13,16,34,5))
R=ref.RADIUS
RMIN=.03*67.1


def sc(v,k):
    v=np.asarray(v).ravel()
    return k*v/np.sqrt(max(1,len(v)))


def temporal(states,f):
    n=len(states)-1;x=np.clip(f,0.,1.)*n;i=min(int(x),n);j=min(i+1,n)
    return states[i]*(1.-x+i)+states[j]*(x-i)


def fixed_coefficients(rr):
    original,fr=frame(rr)
    X=rr[...,1,:];V=rr[...,2,:]
    a=norms(X)
    b=np.einsum('...i,...i->...',V,fr[...,0]);c=np.einsum('...i,...i->...',V,fr[...,1])
    ii=np.einsum('...ic,...c->...i',rr[...,3:,:],fr[...,2])
    return a,b,c,ii[...,0]*ii[...,2]-ii[...,1]**2


def constraints(F,fixed):
    a,b,c,detII0=fixed
    X=F[...,1,:];V=F[...,2,:]
    ex=X/a[...,None];ev=(V-b[...,None]*ex)/c[...,None]
    rel=np.stack((np.einsum('...i,...i->...',ex,ex)-1.,np.einsum('...i,...i->...',ex,ev),
                  np.einsum('...i,...i->...',ev,ev)-1.),axis=-1)
    n=np.cross(X,V);n/=np.maximum(norms(n)[...,None],1e-100)
    II=np.einsum('...ic,...c->...i',F[...,3:,:],n)
    gauss=(II[...,0]*II[...,2]-II[...,1]**2-detII0)/(a*c)**2
    return rel,gauss


class Problem:
    def __init__(self,t,n,sp,s,u):
        self.t=t;self.n=n;self.sp=sp;self.s=s;self.u=u
        X,U=np.meshgrid(s,u,indexing='ij')
        self.grids={k:RollGrid(X,U,k,t,n,sp) for k in (1,-1)}
        self.routes=material_paths(s,u,n)
        self.rim={sg:Rim(s,u,sg,t,n) for sg in (1,-1)}
        self.fixed={sg:fixed_coefficients(g.true_ref.reshape(g.shape+(6,3))) for sg,g in self.grids.items()}
        self.sample_s=s[::max(1,len(s)//28)]
        ss=self.sample_s
        self.caps=[cap_polar(ss,np.zeros_like(ss)+v,n) for v in (.25,.70,.97)]
        self.center=center(np.repeat(ss,3),np.tile([-.65*ref.B,0.,.65*ref.B],len(ss)),t,n)
        self.bw=(max(1,len(s)//28),max(1,len(u)//5))
        zero=sp.seed(0.,n)
        self.sf0=Surface(0.,n,sp,zero)

    def cost(self,x):
        sf=Surface(self.t,self.n,self.sp,x)
        out=[];p=[self.center[:,0]];normal=[frame(self.center)[1][...,2]]
        for sg,g in self.grids.items():
            F=sf.field(g.s,g.u,sg,g)
            sh=F.shape[:2]
            rr,gauss=constraints(F,self.fixed[sg])
            out.extend((sc(rr[...,0],4.),sc(rr[...,1],4.),sc(rr[...,2],4.),sc(gauss,.11)))
            chord,cone,turn=self.rim[sg].measure(sf)
            out.extend((sc(np.maximum(chord,0.),8.),sc(np.maximum(cone,0.),7.),sc(np.maximum(turn,0.),1.)))
            a,b=self.bw
            ff=F[::a,::b];fr=g.true_ref.reshape(sh+(6,3))[::a,::b]
            met=metrics(ff,fr)
            out.append(sc(np.maximum(abs(met['curv'])-1/R,0.),.13))
            out.append(sc(np.maximum(.95-met['area'],0.),1.2))
            p.append(ff[...,0,:].reshape(-1,3));normal.append(sg*met['normal'].reshape(-1,3))
            out.append(sc(np.maximum(norms(F[:,-1,0]-F[:,0,0])-ref.ROLL,0.),3.))
            for coords in self.caps:
                C=sf.capjet(*coords.T,sg);cc,fr=frame(C)
                p.append(cc);normal.append(-sg*fr[...,2])
                capmet=metrics(C,flat_ref(*coords.T,sg,self.n))
                out.append(sc(np.maximum(abs(capmet['curv'])-1/R,0.),.09))
        p=np.concatenate(p);normal=np.concatenate(normal)
        # All signed surface points here belong to fixed material labels; report all finer pairs independently.
        d=p[None,:,:]-p[:,None,:]
        q=np.einsum('ijc,ijc->ij',d,d)
        h=np.einsum('ijc,ic->ij',d,normal)
        intr=R-np.sqrt(np.maximum(0.,q+R*R-2*R*abs(h)))
        np.fill_diagonal(intr,0.)
        out.append(sc(np.maximum(intr.max(axis=1),0.),4.))
        d-=R*normal[None,:,:]+R*normal[:,None,:]
        dd=np.sqrt(np.einsum('ijc,ijc->ij',d,d));np.fill_diagonal(dd,2.*R)
        out.append(sc(np.maximum(2.*R-dd.min(axis=1),0.),3.))
        out.append(sc(self.routes.measure(sf),9.))
        out.append(sc(x,.0015))
        return np.concatenate(out)

    def fit(self,x,rounds,dirs,rng):
        r=self.cost(x)
        hist=[]
        if self.t==0.:
            return x,[[0,float(r@r),float(r@r),0.]]
        last=None
        for it in range(rounds):
            D=rng.normal(size=(len(x),dirs))
            for j in range(dirs):
                c,v=self.sp.parts(D[:,j])
                f=(np.arange(self.sp.nf)-1)%max(1,self.sp.f)+1
                f[0]=0
                v/=1.+.075*f[None,:,None,None]**2+.09*np.arange(self.sp.r)[None,None,:,None]**2
                if j%4==0:
                    v[:]=0.
                    if j==0:
                        c[:]=0.; c[(it//3)%2,-3+it%3]=1.
                elif j%4==1:
                    c[:]=0.
                elif j%4==2:
                    c[(it+j)%2]=0.;v[(it+j)%2]=0.
                if not self.sp.rectifying:c[:,self.sp.nk:2*self.sp.nk]=0.
            if last is not None:D[:,-1]=last
            D=np.linalg.qr(D,mode='reduced')[0]
            eps=1.6e-5
            A=np.column_stack([(self.cost(x+eps*col)-r)/eps for col in D.T])
            G=A.T@A
            lam=.0003+.00065*np.trace(G)/len(G)
            dx=-D@np.linalg.solve(G+lam*np.eye(len(G)),A.T@r)
            dx/=max(1.,np.linalg.norm(dx)/1.45)
            before=float(r@r);best=before;step=0.;accepted=r
            for h in (1.,.55,.25,.10):
                test=self.cost(x+h*dx);loss=float(test@test)
                if loss<best:best=loss;step=h;accepted=test
            if step:x=x+step*dx;r=accepted;last=dx/max(np.linalg.norm(dx),1e-100)
            hist.append([it,before,best,step])
        return x,hist


def records(sf,s,u,nr,stage=False):
    grids=label_geometry(sf,s,u)
    sx,sy=np.meshgrid(s,np.linspace(-ref.B,ref.B,2*nr+1),indexing='ij')
    ctr=center(sx,sy,sf.phase,sf.n)
    ctr0=center(sx,sy,0.,sf.n)
    cm=metrics(ctr,ctr0)
    cp=center(np.array([0.,ref.dimensions(sf.n)[3]]),np.array([0.,0.]),sf.phase,sf.n)
    central=dict(exact_center_gram=float(np.max(cm['gram'])),flat_center_detII=float(np.max(abs(cm['detII']))),
                 true_material_six_jet_period=norms(cp[0]-cp[1]),left_translation=2*midpoint_shift(sf.phase),
                 fixed_grip=2*ref.B)
    data={};tr={};chart={'center':normal_summary(cm)}
    _,_,side,P=ref.dimensions(sf.n)
    sector=np.searchsorted([ref.LONG,ref.LONG+side,2*ref.LONG+side],s,side='right')
    lipp=[];caprows=[]
    for sg,g in grids.items():
        F=sf.field(g.s,g.u,sg,g);sh=F.shape[:2];rr=g.true_ref.reshape(sh+(6,3))
        vals,gg=constraints(F,fixed_coefficients(rr))
        m=metrics(F,rr)
        tr[str(sg)]=transfer(sf,s,u,sg,g,F)
        rawpos=g.base.reshape(sh+(6,3))[:,-1,0]
        data[str(sg)]=dict(relative_entries=np.max(abs(vals),axis=(0,1)),fixed_metric_gauss=float(np.max(abs(gg))),
            relative_operator=float(np.max(m['gram'])),principal=float(np.max(abs(m['curv']))),
            min_area=float(np.min(m['area'])),center_to_cap_chord_excess=float(np.max(norms(F[:,-1,0]-F[:,0,0])-ref.ROLL)),
            raw_rim_position_mismatch=float(max(norms(F[:,-1,0]-rawpos))))
        lipp.append(F[:,-1,0]);caprows.append(F[:,0,0])
        # Lip is on the exact same full cap disk, and is charged to its true s sector.
        zz=np.zeros_like(s)+ref.T
        lj=sf.lip(s,zz,sg)
        lj0=sf.original.lip(s,zz,sg)
        lm=metrics(lj,lj0)
        for j,name in enumerate(('top','right','bottom','left')):
            sub={x:np.concatenate((m[x][sector==j].reshape((-1,)+m[x].shape[2:]),
                                    lm[x][sector==j])) for x in ('gram','curv','area','unresolved')}
            chart[f'roll-{name}-{sg}']=normal_summary(sub)
        grid=np.arange(1,nr+1)/nr
        ss,rad=np.meshgrid(s,grid,indexing='ij')
        coords=cap_polar(ss,rad,sf.n)
        C=sf.capjet(coords[...,0],coords[...,1],sg)
        mc=metrics(C,flat_ref(coords[...,0],coords[...,1],sg,sf.n))
        for j,mask in enumerate((s<P/2,s>=P/2)):
            chart[f'cap-{j}-{sg}']=normal_summary({x:mc[x][mask] for x in ('gram','curv','area','unresolved')})
        pc=sf.capjet(*ref.source_core_center(sf.n),sg)
        pm=metrics(pc,flat_ref(*ref.source_core_center(sf.n),sg,sf.n))
        key=f'cap-0-{sg}'
        chart[key]['gram']=max(chart[key]['gram'],float(pm['gram']))
        chart[key]['principal']=max(chart[key]['principal'],float(np.max(abs(pm['curv']))))
    exact_seed=Surface(sf.phase,sf.n,sf.sp,sf.sp.seed(sf.phase,sf.n))
    probe={sg:Rim(s,u,sg,sf.phase,sf.n) for sg in (1,-1)}
    tr['r899_fitted_full_rim']={str(sg):check.measure(sf,True) for sg,check in probe.items()}
    tr['r899_witness_full_rim']={str(sg):check.measure(exact_seed,True) for sg,check in probe.items()}
    paths=material_paths(s,u,sf.n)
    tr['r899_fitted_material_paths']=paths.measure(sf,True)
    tr['r899_witness_material_paths']=paths.measure(exact_seed,True)
    tr['two_sided_sector_seams']=angular_joins(sf,u)
    tr['cross_cap_loop']=transverse_period(sf,s,tr,max(11,2*nr+1))
    c=curve(float(sf.phase));eta,ep,epp=eta_data(s,c)
    p,p1,p2,D,D1,D2=geometry(s,c)
    end=[];cap=[]
    for sg in (1,-1):
        label=s+sg*ref.B*eta
        end.append(center(label,np.zeros_like(s)+sg*ref.B,sf.phase,sf.n)[:,0])
        cap.append(sf.lip(label,np.zeros_like(s)+ref.ROLL,sg)[:,0])
    mat=2*ref.B*np.sqrt(1+eta**2)
    central['ruling_cap_length_margin']=float(np.min(norms(cap[0]-cap[1])+2*ref.ROLL-mat))
    central['actual_full_ruling_length_error']=float(np.max(abs(norms(end[0]-end[1])-mat)))
    central['actual_ruling_vector_error']=float(np.max(norms(end[0]-end[1]-2*ref.B*D)))
    central['min_inverse_factor']=float(np.min(1-ref.B*abs(ep)))
    central['max_eta']=float(np.max(abs(eta)))
    central['max_eta_prime']=float(np.max(abs(ep)))
    central['max_director_derivative']=float(np.max(norms(D1)))
    central['actual_mixed_second_form']=float(np.max(abs(np.einsum('...i,...i->...',ctr[...,4,:],cm['normal']))))
    central['actual_axial_second_form']=float(np.max(abs(np.einsum('...i,...i->...',ctr[...,5,:],cm['normal']))))
    central['middle_grid']=[len(s),2*nr+1]
    return central,data,tr,chart


def run(mode,out):
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise RuntimeError('scientific run is assigned to the public project Actions')
    out.mkdir(parents=True,exist_ok=True)
    old=None;previous=None
    for lev,param in enumerate(LEVELS):
        n,ns,nw,ng,f,r,af,ar,rounds,dirs,N,k=param
        rec=mode.startswith('rectifying')
        sp=Words(f+(af if rec else 0),r+(ar if rec else 0),max(4,k),rec)
        s,u=axes(ns,nw,ng,n);sd,ud=axes(2*ns,2*nw,ng+2,n)
        states={};hist={}
        order=list(range(N+1)) if mode.endswith('forward') else [0,*range(N,0,-1)]
        for no,i in enumerate(order):
            t=.9*i/N
            problem=Problem(t,n,sp,s,u)
            x=sp.seed(t,n) if previous is None else sp.prolong(old,temporal(previous,i/N))
            shot=sp.seed(t,n)
            if not i:x=shot.copy()
            elif previous is not None:
                rx=problem.cost(x);rr=problem.cost(shot)
                if rr@rr<rx@rx:x=shot.copy()
            if no:
                y=states[order[no-1]]
                rx=problem.cost(x);ry=problem.cost(y)
                if ry@ry<rx@rx:x=y.copy()
            x,h=problem.fit(x,rounds,dirs,np.random.default_rng(899106+3001*lev+101*i+MODES.index(mode)))
            states[i]=x;fp=out/f'raw-state-{lev}-{i}.f64'
            np.asarray(x,dtype='<f8').tofile(fp)
            hist[i]=dict(rounds=len(h),last=h[-1],word=identify(fp),
                         history=write(out/f'raw-history-{lev}-{i}.json',h))
            print('R899 actual complete center/caps/shoulders GN',mode,lev,i,N,h[-1],flush=True)
        rows={name:[] for name in ('center','stress','transfer','stage','meshes')}
        chosen=set(np.rint(np.linspace(0,2*N,7)).astype(int).tolist())
        for ih in range(2*N+1):
            t=.9*ih/(2*N);x=temporal(states,ih/(2*N))
            sf=Surface(t,n,sp,x);sf.original=Surface(0.,n,sp,sp.seed(0.,n))
            cs=[dict(phase=t) for _ in range(3)]
            for name,sv,uv,a in (('native',s,u,nw),('doubled',sd,ud,2*nw)):
                z=records(sf,sv,uv,a)
                for j in range(3):cs[j][name]=z[j]
                if name=='doubled':
                    p,nm,p0,faces,labels=mesh_arrays(sf,sv,uv,a)
                    reach=[balls(p,nm,r0) for r0 in (RMIN,R)]
                    for check in reach:
                        wi,wj,_=check['tangent_site'];oi,oj=check['opposite_site']
                        check['tangent_charts']=[str(labels[wi]),str(labels[wj])] if wi>=0 else []
                        check['opposite_charts']=[str(labels[oi]),str(labels[oj])]
                    imgs=image_report(p,nm,p0,faces,t)
                    ch=z[3]
                    full=dict(max_relative_gram=max(v['gram'] for v in ch.values()),
                        max_principal_abs=max(v['principal'] for v in ch.values()),min_area=min(v['min_area'] for v in ch.values()),
                        unresolved=sum(v['unresolved_count'] for v in ch.values()),
                        max_readme_ball_overlap=reach[0]['opposite_overlap'],max_readme_tangent_ball_intrusion=reach[0]['tangent_intrusion'],
                        max_readme_principal_excess=max(0.,max(v['principal'] for v in ch.values())-1/RMIN))
                    rows['stage'].append(dict(phase=t,metrics=full,charts=ch,readme_reach=reach,whole_image=imgs))
                    if ih in chosen:
                        rows['meshes'].append(dict(phase=t,**meshfile(out/f'whole-{lev}-{ih}.obj',p,faces)))
                    print('R899 complete 13-chart phase',mode,lev,ih,full['max_relative_gram'],flush=True)
            cs[1]['solver']=hist[ih//2] if ih%2==0 else None
            for key,obj in zip(('center','stress','transfer'),cs):rows[key].append(obj)
        meta=dict(run=os.environ['GITHUB_RUN_ID'],attempt=os.environ['GITHUB_RUN_ATTEMPT'],branch=mode,
                  source_commit=os.environ['R899_SOURCE_COMMIT'],rules_read_commit=os.environ['R899_RULES_COMMIT'],
                  level=lev,parameters=param,parameter_names=PARAMS,solve_order=order,replayed_phases=2*N+1,
                  material_spatial_grids=[[len(s),len(u)],[len(sd),len(ud)]],full_mesh_replay_indices=sorted(chosen),
                  cap_modes=sp.k,original_cap_modes=k,actual_shoulder_modes=[sp.f,sp.r],unknowns=sp.count,target_radii=[RMIN,R],
                  phase_range=[0,.9],fixed_metric="one R899 finite C2 initial sphere, fixed 48-point nodal quadrature and .032 panel bound on every level")
        for key,row in rows.items():
            print('R899 original report',key,write(out/f'{key}-{lev}.json',{**meta,'kind':key,'rows':row}),flush=True)
        previous=states;old=sp


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--mode',choices=MODES,required=True)
    ap.add_argument('--out',type=Path,required=True)
    a=ap.parse_args()
    run(a.mode,a.out)
