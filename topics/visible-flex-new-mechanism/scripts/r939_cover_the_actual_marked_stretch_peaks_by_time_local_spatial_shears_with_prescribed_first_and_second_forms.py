"""Pick regions on both actual graphs, including the independent terminal metric peak."""
import numpy as np
import r939_choose_nonoverlapping_ambient_repair_balls_from_the_true_bending_rays_and_boundary_energy_pressures_on_four_marked_spindle_frames as prior
import r939_recompute_the_actual_dirichlet_forms_and_the_fixed_initial_material_spectrum_after_simultaneous_patches_in_distinct_spatial_directions as core
import r939_bound_the_entire_swept_upper_spindle_cap_by_its_rotated_ellipsoidal_shell_when_selecting_material_strain_repairs as cap
import r939_fit_the_true_metric_and_a_bounded_second_form_to_a_marked_spindle_point_by_a_compact_spatial_shear as jet


def clock(s):
    x=min(3,int(s*4));v=np.clip(4*s-x,0,1);w=v**3*(10+v*(-15+6*v))
    a=np.zeros(5);a[x]=1-w;a[x+1]=w
    return a[1:]


def gates(s,time):
    time=np.asarray(time);return np.maximum(0.,1-((s-time[:,0])/time[:,1])**2)**4*np.where(time[:,1]>=2,0.,1.)+(time[:,1]>=2)


class Frame(core.Frame):
    def __init__(self,F,m,j,definition,op):
        regions,order_time=definition;super().__init__(F,m,j,regions,op);self.band=clock(j/16)
        w=gates(j/16,order_time)
        self.b.data=[(ids,vals*w[k],gr*w[k],hh*w[k]) for k,(ids,vals,gr,hh) in enumerate(self.b.data)]
        self.gauges=self.gauges*w[:,None]


def select(cfg,old,meshes,archives,op):
    # Candidate ranks come from both actual meshes. Fresh solves use a different registration sample ordering.
    kinds=('metric','curvature','boundary')
    specs=op['work'];bounds={}
    for step in specs:
        s=step/16
        for span in (2.,.16,.08,.04,.02):
            bounds[step,span]=cap.SweptCap(cfg,old,count=144,low=0 if span==2 else max(s-span,0.),
                                                      high=1 if span==2 else min(s+span,1.))
    order={};pool={}
    for j in specs:
        for lev,m in meshes.items():
            F=archives[j,lev];P=prior.loads(m,F);G0=F['reference_G']
            W=np.linalg.inv(np.linalg.cholesky(G0))
            mu=np.linalg.eigvalsh(W@F['G']@W.transpose(0,2,1))
            for k,(mag,d,v) in zip(kinds,(P[1],P[0],P[2])):
                score=np.max(abs(mu-1),axis=1) if k=='metric' else mag
                idx=np.argsort(-score);order[k,j,lev]=idx
                pool[k,j,lev]=(F,mag,d,v,score)
    actual=[];center=[];radius=[];directions=[];firsts=[];seconds=[];period=[];goals=[];peaks=[]
    def good(c,r,step):
        for l in (2.,.16,.08,.04,.02):
            b=bounds[step,l];gap=max(b.clearance(c)-r,b.disk_gap(c,r))
            if gap>4e-8:return l,gap
        return None,None
    for k,j,lev in op['schedule']:
        F,mag,dirs,tans,val=pool[k,j,lev]
        for ind,i in enumerate(order[k,j,lev][:5000]):
            c=F['X'][i];r=op['radii'][k]
            if center:r=min(r,.90*np.min(np.linalg.norm(c-np.asarray(center),axis=1)-np.array(radius)))
            if r<op['min_radius']:continue
            span,gap=good(c,r,j)
            while span is None and r>op['min_radius']*1.0001:
                r=max(op['min_radius'],.80*r);span,gap=good(c,r,j)
            if k=='metric' and ind==0:
                peaks.append(dict(step=j,layout=lev,x=c.tolist(),score=val[i],largest_tried_radius=r,
                                  active=(span is not None),span=span,gap=gap))
            if span is None:continue
            if k=='metric':
                choice=jet.marked_shear(F['T'][i],F['N'][i],F['II'][i],F['reference_G'][i],r,.97/op['r'],
                                        sign=1 if len(center)%2==0 else -1)
                n,b,d,goal=choice['axis'],choice['first'],choice['second'],choice['coeff'];cost=choice['taper_cost']
            else:
                n,b,d=prior.patch.tangent_frame(dirs[i],tans[i]);goal=np.zeros(6);cost=0.
            center.append(c);radius.append(r);directions.append(n);firsts.append(b);seconds.append(d)
            goals.append(goal);period.append([j/16,span])
            actual.append(dict(kind=k,step=j,layout=lev,index=int(i),rank=ind,score=float(val[i]),radius=r,
                               positive_gap=gap,time_half_width=span,taper_cost=float(cost)))
            break
    regs=tuple(np.array(v) for v in (center,radius,directions,firsts,seconds))
    gap=prior.patch.disjoint(regs[0],regs[1],cfg['single_movie']['lower_hard_ceiling'],float(np.max(regs[0][:,2]+regs[1])+1))
    return (regs,np.asarray(period)),np.asarray(goals),dict(regions=actual,top_at_free_caps=peaks,clearance=gap)
