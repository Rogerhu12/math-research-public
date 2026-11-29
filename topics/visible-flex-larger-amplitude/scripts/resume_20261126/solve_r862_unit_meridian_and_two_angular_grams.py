#!/usr/bin/env python3
"""Run 88: both angular Gram conditions on every actual R862 arm with real full SE3 cap data and radial moments."""
import argparse
from functools import lru_cache
import os
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from r846_two_compressing_caps_and_closed_waist import bind_reference
bind_reference()
from r862_true_caps_and_both_concave_port_fans import Caps,ref
from r859_r862_true_unit_meridian_and_spatial_moments import Grid,Words,Paths,unit,norm,C
from r862_entire_physical_sphere_and_sewn_angular_derivatives import Guide,Surface
from r862_two_true_material_periods_and_radial_darboux import transfers,summary,form,peak
from r810_full_annulus_diagnostics import geometry
from r810_preloaded_central_and_full_sewing import initial_jets
from r808_four_quarters_cauchy_full_metric import grids
from r808_whole_sphere_geometry_and_meshes import metric_values,mesh,write
from r825_oriented_inside_outside_ball_constraints import all_charts,sides,chord_neighbours,R
from solve_r813_two_cap_codazzi_global_stress import words_file

MODES=('standard-forward','standard-reverse','enriched-forward','enriched-reverse')
PARAMS=('material_Gauss','angular','each_radial_quarter','per_cell_Gauss','Fourier','radial_Chebyshev',
        'enriched_extra_Fourier','enriched_extra_Chebyshev','joint_GN_rounds','joint_GN_directions','phase_intervals')
LEVELS=((14,64,10,3,3,6,2,2,6,8,9),(22,104,17,4,5,9,3,3,9,12,17),(32,152,26,5,8,12,4,4,13,16,34))
EPSILON=2.**-16


def scale(v,k):
    a=np.asarray(v).ravel();return a*k/np.sqrt(max(1,a.size))


def temporal(states,fraction):
    if states is None:return None
    n=len(states)-1;v=np.clip(fraction,0,1)*n;i=min(int(v),n);j=min(i+1,n)
    return (1-v+i)*states[i]+(v-i)*states[j]


def values(sf):
    fs,fw=sf.S,sf.V;U=sf.U
    return np.stack((np.sum(fs*fs,axis=-1)/U**2-1,np.sum(fs*fw,axis=-1)/U,np.sum(fw*fw,axis=-1)-1),axis=-1)


def cap_sample(c,lev):
    x,z=ref.cap_samples(lev,c.order)
    return np.concatenate((c.field(x[::7],z[::7],1),c.field(x[::7],z[::7],-1)))


class Solver:
    def __init__(self,g,c,sp,lev):
        self.paths=Paths(g,c,sp);self.sp=sp;self.g=g;self.c=c
        self.caprows=cap_sample(c,lev);self.mask=g.active>0
    def cost(self,x):
        z=Surface(self.paths,x);a=values(z);F=z.node[::3,::3]
        pts=F.reshape(-1,6,3);S=np.concatenate((pts,self.caprows))
        ns=unit(np.cross(S[:,1],S[:,2]));k=len(pts);ns[k:k+len(self.caprows)//2]*=-1
        bs,_=sides(S[:,0],ns)
        sw=np.broadcast_to(self.g.w[::3],F.shape[:2]).ravel()
        cw=np.repeat([ref.B+ref.T,-ref.B-ref.T],len(self.caprows)//2)
        chord,_,_=chord_neighbours(S[:,0],np.r_[sw,cw],False)
        F0=F.copy();F0[:,:, :]=0;F0[...,1,0]=z.U[::3,::3];F0[...,2,1]=1.
        _,cur,area,_,_=metric_values(pts,F0.reshape(-1,6,3))
        tr=transfers(z)
        terms=[scale(a[...,0],4.),scale(a[...,1],5.),scale(a[...,2],3.),
            scale(np.maximum(cur-1/R,0),.10),scale(np.maximum(.94-area,0),.8),
            scale(np.maximum(chord,0),3.),scale(z.report['end_vector'],7.),scale(z.edge_words,1.2),
            scale(tr['angular_translation'],.38),scale(tr['angular_rotation'],.16),
            scale(tr['transverse_translation'],.65),scale(tr['transverse_rotation'],.24),
            scale(tr['radial_transfer_error'],.38),scale(tr['both_ends'],.85),scale(x,.001)]
        terms.extend(scale(np.maximum(a,0),3.) for a in bs)
        return np.concatenate(terms)
    def fit(self,x,rounds,dirs,rng):
        r=self.cost(x);hist=[];last=None
        if not self.c.time:return x,[[0,float(r@r),float(r@r),0.]]
        for it in range(rounds):
            D=rng.normal(size=(len(x),dirs))
            v=D.reshape(self.sp.shape+(dirs,));freq=np.arange(self.sp.n)[None,:,None,None]
            v/=1+.12*freq**2
            for j in range(dirs):
                if j%4<3:
                    for h in range(3):
                        if h!=j%4:v[:,:,h,j]=0.
            if last is not None:D[:,0]=last
            D=np.linalg.qr(D,mode='reduced')[0];eps=1.5e-5
            A=np.column_stack([(self.cost(x+eps*q)-r)/eps for q in D.T]);H=A.T@A
            lam=.0004+.0005*np.trace(H)/len(H)
            dx=-D@np.linalg.solve(H+lam*np.eye(len(H)),A.T@r);dx/=max(1,np.linalg.norm(dx)/1.25)
            before=float(r@r);best=before;step=0.
            for h in (1.,.5,.25,.1):
                trial=self.cost(x+h*dx);cost=float(trial@trial)
                if cost<best:best=cost;step=h;accepted=trial
            if step:x=x+step*dx;r=accepted;last=dx/max(np.linalg.norm(dx),1e-100)
            hist.append([it,before,best,step])
        return x,hist


def reports(sf,folder,lev,ih,label):
    g=sf.g;a=values(sf);rec=transfers(sf);fixed=g.known
    tr=summary(rec);ii=form(sf);raw=sf.report
    tr['raw_spatial']=write(folder/f'raw-transfers-{lev}-{ih}-{label}.json',
        {'s':g.s,'w':g.w,**rec,'target_U':sf.U,'actual_signed_second_form':ii})
    # Keep the actual curved-to-flat boundary position, angular/radial derivatives and radial second form,
    # both caps per marked upper/lower sector and both source Fourier phases at the physical half-cycle.
    tr['all_end_labels']=np.transpose(rec['both_ends'],(1,0,2))
    ctr={**sf.cap.report(),'projection_max_unit_error':peak(raw['unit_error']),
        'raw_three_spatial_moment':peak(norm(raw['end_vector'])),'max_moment_vector':peak(norm(raw['moment_coeff'])),
        'soft_main_radius_range':[float(np.min(raw['radius'])),float(np.max(raw['radius']))],
        'actual_host_radial_closing_before_endpoint_sewing':sf.edge_words}
    stress={'all_angular_relative_gram':peak(a[...,0]),'all_mixed_relative_gram':peak(a[...,1]),
        'all_physical_radial_relative_gram':peak(a[...,2]),'true_fixed_domain_three_gram':np.max(abs(a[fixed]),axis=(0,1)),
        'unsolved_true_domain_three_gram':np.max(abs(a[~fixed]),axis=(0,1)),
        'true_curved_to_flat_labels_per_sign':len(g.s),'positiveK_component_and_paid_angular_sites':int(sum(fixed))}
    return ctr,stress,tr


def images(sf,g,lev):
    q=[];p=[];hold=0.;known=0.;n=0
    for ch,s,u in grids(lev,g.order,True,True):
        for j in range(0,len(s),384):
            ss=s[j:j+384];uu=u[j:j+384];f=sf.field(ch,ss,uu);r=initial_jets(ch,ss,uu,g.order,False)
            p.append(f[:,0]);q.append(r[:,0]);right=r[:,0,0]>=2.2
            if np.any(right):hold=max(hold,peak(norm(f[right,0]-r[right,0])));n+=int(sum(right))
    p=np.concatenate(p);q=np.concatenate(q)
    mk=sf.field('disk+',np.array([-2.70]),np.array([0.]))[0,0]
    return {'point_count':len(p),'grip_samples':n,'grip_max_displacement':hold,
        'left_support_minus_initial_whole_max_Y':float(mk[1]-g.Y0),
        'forward_sample_Hausdorff':peak(cKDTree(q).query(p)[0]),'reverse_sample_Hausdorff':peak(cKDTree(p).query(q)[0])}


@lru_cache(maxsize=24)
def cap_at(t,o):
    return Caps(t,o,EPSILON)


def run(mode,out):
    if os.environ.get('GITHUB_ACTIONS')!='true' or os.environ.get('GITHUB_REPOSITORY','').lower()!='rogerhu12/math-research-public':
        raise RuntimeError('science executes on public project Actions')
    out.mkdir(parents=True,exist_ok=True);previous=None;old=None
    for lev,param in enumerate(LEVELS):
        o,ns,nw,ng,f,n,af,an,rounds,dirs,N=param
        if mode.startswith('enriched'):f+=af;n+=an
        native=Grid(o,ns,nw,ng);doubled=Grid(o,2*ns,2*nw,ng+2);sp=Words(f,n)
        order=list(range(N+1)) if mode.endswith('forward') else [0,*range(N,0,-1)]
        states={};history={}
        for stepno,i in enumerate(order):
            rho=i/N;c=cap_at(.9*rho,o);pr=Solver(native,c,sp,lev)
            x=sp.prolong(old,temporal(previous,rho))
            if stepno:
                y=states[order[stepno-1]];r=pr.cost(x);rr=pr.cost(y)
                if rr@rr<r@r:x=y.copy()
            states[i],hist=pr.fit(x,rounds,dirs,np.random.default_rng(860017+7411*lev+101*i+41*MODES.index(mode)))
            history[i]={'rounds':len(hist),'last':hist[-1],'word':words_file(out/f'raw-state-{lev}-{i}.f64',states[i]),
                'raw_history':write(out/f'raw-fit-{lev}-{i}.json',hist)}
            print('R862 whole physical solve',mode,lev,i,N,hist[-1],flush=True);del pr
        rows={k:[] for k in ('center','stress','transfer','stage','meshes')}
        chosen=set(np.rint(np.linspace(0,2*N,7)).astype(int).tolist())
        for ih in range(2*N+1):
            time=.9*ih/(2*N);c=cap_at(time,o);g=Guide(c);word=temporal(states,ih/(2*N));outset=[{'phase':time} for _ in range(3)]
            for name,gg in (('native',native),('doubled',doubled)):
                p=Paths(gg,c,sp);sf=Surface(p,word);ans=reports(sf,out,lev,ih,name)
                for i in range(3):outset[i][name]=ans[i]
                if name=='doubled':
                    stage=geometry(sf.field,g,False,lev,o,out/f'raw-charts-{lev}-{ih}.json')
                    rr=all_charts(sf.field,lev,o,False);stage['readme_reach']=rr;stage['whole_image']=images(sf,g,lev)
                    met=stage['metrics'];met['max_readme_ball_overlap']=rr['max_opposite_ball_overlap']
                    met['max_readme_tangent_ball_intrusion']=rr['max_tangent_ball_intrusion']
                    met['max_readme_principal_excess']=max(0,met['max_principal_abs']-1/R)
                    met['max_readme_intrinsic_chord_arc_deficit']=rr['intrinsic_chord_arc']['max_deficit']
                    rows['stage'].append(stage)
                    if ih in chosen:rows['meshes'].append(mesh(sf.field,time,lev,o,out/f'whole-{lev}-{ih}.obj'))
                del sf,p
            outset[1]['solver']=history[ih//2] if ih%2==0 else None
            for key,row in zip(('center','stress','transfer'),outset):rows[key].append(row)
            print('R862 complete native+doubled physical replay',mode,lev,ih,met['max_relative_gram'],
                outset[2]['doubled']['true_cap_transverse_period_rotation'],flush=True)
        meta={'branch':mode,'run':os.environ['GITHUB_RUN_ID'],'attempt':os.environ['GITHUB_RUN_ATTEMPT'],
            'source_commit':os.environ['R862_SOURCE_COMMIT'],'rules_read_commit':os.environ['R862_RULES_COMMIT'],
            'level':lev,'parameter_names':PARAMS,'parameters':param,'solve_order':order,'replayed_phases':2*N+1,
            'full_mesh_replay_indices':sorted(chosen),'fixed_gyro_fan_sine':EPSILON,'fixed_metric':'plain closed R846 original',
            'phase_range':[0,.9],'target_normal_radius':R,'secondary_radius':.1971,
            'spatial_grids':[[len(q.s),len(q.w),q.ng] for q in (native,doubled)],'actual_modes':[f,n]}
        for key,row in rows.items():
            v=write(out/f'{key}-{lev}.json',{**meta,'kind':key,'rows':row})
            print('R862 raw report identity',mode,lev,key,v,flush=True)
        previous=states;old=sp


if __name__=='__main__':
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument('--mode',required=True,choices=MODES);a.add_argument('--out',required=True,type=Path)
    opt=a.parse_args();run(opt.mode,opt.out)
