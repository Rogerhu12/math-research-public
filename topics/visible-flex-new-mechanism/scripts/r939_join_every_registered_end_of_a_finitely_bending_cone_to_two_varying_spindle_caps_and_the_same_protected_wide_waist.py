"""Build the true two curved legs at three times of one nonrigid conical and polar family."""
import argparse
import hashlib
import json
import time
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import brentq
import r939_build_both_material_rims_and_all_spatial_jets_of_an_exact_nonround_conical_separator_inside_the_hard_diameter_budget as geom
import r939_bound_complete_hard_cap_contact_and_all_material_leg_lengths_of_a_movable_nonround_cone_by_line_segment_supports as contact
import r939_select_one_clamped_radial_metric_from_every_time_slice_of_two_true_legs_and_a_common_conical_band as clocks
import r938_fit_both_regular_height_graphs_around_a_registered_nonround_cylinder_and_adjust_their_physical_curvature_inside_the_diameter_polytope as old
S=old.spatial
g=old.legs.graph
a=geom.a
import r939_extend_all_three_log_radius_traces_across_both_curved_legs_of_an_exact_oval_cylinder_by_clamped_angular_modes as spectral


class CartesianLeg:
    def __init__(self,u,first,last,left,right):
        self.left=left;self.right=right
        def trace(w,i,j):
            d=w[2,:,j] if i==0 else w[4,:,j] if i==1 else None
            dd=w[5,:,j] if i==0 else None
            return g.Periodic(u,w[i,:,j],d,dd)
        self.hard=[[[trace(w,i,j) for i in (0,1,3)] for j in range(3)] for w in (first,last)]

    def evaluate(self,s,u):
        L=self.right-self.left;v=g.Jet(u,0.,1.);t=g.Jet((s-self.left)/L,1/L,0.)
        out=[]
        for k in range(3):
            p,v0,a0=[f(v) for f in self.hard[0][k]]
            q,v1,a1=[f(v) for f in self.hard[1][k]]
            ctrl=[p,p+L*v0/5,p+2*L*v0/5+L**2*a0/20,
                  q-2*L*v1/5+L**2*a1/20,q-L*v1/5,q]
            for j in range(5):ctrl=[(1-t)*x+t*y for x,y in zip(ctrl,ctrl[1:])]
            out.append(ctrl[0].a)
        return np.stack(out,axis=-1)


class Cartesian:
    def __init__(self,c,L,u,W0,W1,options):
        self.c,self.L,self.options=c,L,options
        A,B=(c.jets(np.full_like(u,s),u) for s in (c.s0,c.s1))
        self.legs=[CartesianLeg(u,W0,A,0.,c.s0),CartesianLeg(u,B,W1,c.s1,L)]

    def field(self,s,u,base):
        c=self.c;out=c.jets(s,u)
        for i,leg in enumerate(self.legs):
            z=(s<=c.s0) if i==0 else (s>=c.s1)
            if not np.any(z):continue
            l,h=leg.left,leg.right;v=s[z];step=(h-l)*self.options['seam']
            before=base[:,z] if i==0 else out[:,z]
            after=out[:,z] if i==0 else base[:,z]
            w=old.legs.maskblend(before,leg.evaluate(v,u[z]),v,self.L,l+step,l+2*step)
            out[:,z]=old.legs.maskblend(w,after,v,self.L,h-2*step,h-step)
        return out,[]


def radial_image(w,center,identity,width):
    # This C4 map is the identity on a ball, and maps all R3 into the concentric open larger ball.
    dim=w.shape;v=w.reshape(6,-1,3).copy();v[0]-=center
    d=np.linalg.norm(v[0],axis=1);use=d>identity
    if np.any(use):
        X,T,U,A,M,B=v[:,use];D=d[use];n=X/D[:,None]
        t=(D-identity)/width;b=1+t**4;F=identity+width*t/b**.25
        F1=b**-1.25;F2=-5*t**3*b**-2.25/width
        q=F/D;q1=(F1-q)/D;q2=(F2-2*q1)/D
        dot=lambda x,y:np.sum(x*y,axis=1)
        dt=dot(n,T);du=dot(n,U)
        one=[dt,du];raw=[T,U]
        result=[q[:,None]*X,(q1*dt)[:,None]*X+q[:,None]*T,(q1*du)[:,None]*X+q[:,None]*U]
        for V,i,j in ((A,0,0),(M,0,1),(B,1,1)):
            dij=dot(n,V)+(dot(raw[i],raw[j])-one[i]*one[j])/D
            result.append(q[:,None]*V+(q1*one[i])[:,None]*raw[j]+(q1*one[j])[:,None]*raw[i]
                          +(q2*one[i]*one[j]+q1*dij)[:,None]*X)
        v[:,use]=np.stack(result)
    v[0]+=center
    return v.reshape(dim),dict(moved=int(use.sum()),maximum_before=float(d.max()),diameter_upper=2*(identity+width))


def main():
    parser=argparse.ArgumentParser()
    for k in ('config','input','out'):parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args();cfg=json.loads(args.config.read_bytes());plan=cfg['moving_cone']
    args.out.mkdir(exist_ok=True);ctx.prec=144;start=time.perf_counter_ns()
    res=dict(status='constructing three physical time sections with a common metric on both kinds of hard component',
             stages=[],references=[])
    def write():
        res['elapsed_ns']=time.perf_counter_ns()-start
        (args.out/'summary.json').write_text(json.dumps(res,allow_nan=False)+'\n')
    def read(slot,k):
        pin=cfg[slot][k];f=args.input/slot/pin['name'];d=f.read_bytes()
        if len(d)!=pin['bytes'] or hashlib.sha256(d).hexdigest()!=pin['sha256']:raise ValueError('Frozen input changed')
        if f.suffix=='.json':return json.loads(d)
        with np.load(f,allow_pickle=False) as z:return dict(z)
    def save(name,**arrays):
        f=args.out/name;np.savez_compressed(f,**arrays);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    write()
    try:
        state=read('pose_return','0_state');n=read('native','samples');definition=read('native','definition')
        past=read('relocated_return','summary')['bodies'][0]['parents'][0]
        parent=past['parent'];reference=read('carry_return','summary')['bodies'][0]['variants'][parent]
        full=[read('carry_return',f'0_{parent}_full{j}') for j in (0,1)]
        base=full[0];beta=float(base['beta']);L=float(state['L'])
        if reference['pose']!=past['pose'] or list(base['displaced_cap'])!=past['pose']:raise ValueError('Wrong underlying hard pose')
        old_note=read('displaced_return','summary')['bodies'][0]['cap_trials'][reference['pose_id']]
        spec=cfg['diameter_hull'];arc=cfg['offset_caps']
        # Kept only to read the old reference slab transparently. The new radial image below has its own certificate.
        poly=old.proximal.Polytope(past['certificate'],old_note,base['center'],spec['free_radius'],spec['padding'],cfg['spatial_cones']['barrier'])
        host=old.short.restore(past['tests'][plan['parent_section']]['central'])
        ring=cfg['shifted']['ring'];delta=float(n['t'][ring+1]-n['t'][ring])
        src,err=S.donor.ends.gate.base.build.trace_table(n,1.,ring,1/512)
        ug=np.arange(plan['boundary_angles'])*2*np.pi/plan['boundary_angles']
        def lower(s,u):
            flat=s.ravel();angles=u.ravel()
            return np.concatenate([src(1/512+flat[j:j+80],angles[j:j+80]) for j in range(0,len(flat),80)],axis=1).reshape((6,)+s.shape+(3,))
        wl=lower(np.zeros_like(ug),ug)
        W=n['jets'][:ring+1,:,::11];hardW=np.moveaxis(W,1,0).reshape(6,-1,3)
        hn,_,_,ck,_=S.parent.diam.fit.W.geometry(hardW)
        fixed=hardW[0];belt=fixed[:W.shape[2]].copy();belt[:,2]=0.
        N=plan['directed_angles'];rims,d2,_=S.donor.ends.lower_rims(n,ring,N)
        points=[v[0] for v in rims];half=arb.pi()/N
        lbox=geom.gate.covered(points,[v[2]*half+half*half*d2/2 for v in rims])
        capbase=state['cap'].tolist();S0=capbase[0];cut=capbase[2];s0,s1=host.s0,host.s1
        edges=S.parent.previous.ref.build.Edges(definition['controls'],F(float(n['t'][ring])),L,S0,cut)
        frame=S.beam.Beam(base['beam'],base['speed'],cfg['section_beam'])
        grid=[np.meshgrid(p['x']*L,p['v'],indexing='ij') for p in full]
        # The physical center of the diameter ball is common to both reflected halves.
        center=np.asarray(base['center']);options=plan['spectral'].copy()
        options['seam']=min(options['seam'],.42*delta/s0)
        extra=old.thin_grid(L,host,options,(np.arange(79)+.37)*2*np.pi/79,9)
        grid.append(extra);rows=[];active_r=None
        for stage,vals in enumerate(plan['stages']):
            time0,e,h,eta=vals
            def avg(c):
                x=2*np.pi*(np.arange(640)+.5)/640
                return np.hypot(np.sin(c+e*np.cos(2*x)),2*e*np.sin(2*x)).mean()-.9
            c0=brentq(avg,.75,1.25,xtol=5e-15)
            c=geom.Cone(host.center,host.matrix,host.Q,[.98,1.22,c0,e,0.,0.],s0,s1)
            cap=list(capbase);cap[3]=h
            cp=S.donor.Cap(cap,state['shift'],base['old_pose'],frame,eta,*past['pose'][1:])
            exact=S.donor.Exact(cp);cutA=a(float(cut));mean=old.cap_mean(cp)
            if active_r is None:
                pole=exact.point(arb(0),arb(0))
                active_r=float(np.nextafter(float(abs(pole[2]).lower()/5),0.))
                if not a(active_r)<abs(pole[2])/5:raise ArithmeticError('Unproved common tube radius floor')
            rec=dict(time=time0,e=e,theta=c0,cap=cap,polar_offset=eta,pole=cp.final.tolist(),
                     common_forced_radius=active_r,analytic_cone_length_factor=.9,floating_spherical_mean=c.a,
                     true_conical_positions=dict(center=c.center.tolist(),apex=c.apex.tolist(),quaternion=c.Q),
                     registered_shoulder_errors=np.asarray(err).tolist())
            res['stages'].append(rec);write()
            bounds=c.certificate(poly,active_r,N)
            # The pre-certified amplitude-and-root boxes include the dyadic numerical world explicitly.
            box=plan['curvature_boxes'][stage]
            if not box['e'][0]<=e<=box['e'][1] or not box['c'][0]<=c0<=box['c'][1]:raise ArithmeticError('The all-angle curvature box was missed')
            bounds['curvature_upper']=str((a(F(235,100))/a(float(c.lo))).upper())
            bounds['whole_internal_normal_radius_lower']=str((a(float(c.lo))/a(F(235,100))).lower())
            bounds['all_internal_balls']=bool(a(float(c.lo))>a(F(235,100))*a(active_r))
            rec['conical_component']=bounds
            upper=[exact.point(cutA,2*arb.pi()*j/N) for j in range(N)]
            ub=geom.gate.covered(upper,[a(float(S0))*cutA.sin()*half]*N)
            rec['length_windows']=contact.phase_box(c,(lbox,ub),(points,upper),bounds,N,active_r)
            atlas=old.balls.cap_cells(cp,*plan['cap_atlas'])
            rec['complete_cap_cone_balls']=contact.cap_balls(c,bounds,atlas,plan['ball_angles'],active_r)
            cut_ext=F(float(cut))+F(float(spec['cap_depth']))/F(float(S0))
            cap_cert=None
            for rho in plan['identity_radii']:
                cap_cert=exact.bound(cut_ext,center,rho,7)
                if cap_cert['strict']:break
            if not cap_cert['strict']:raise ArithmeticError('Insufficient protected cap identity radius')
            rec['extended_cap_ball']=cap_cert;rec['cap_identity_test_radius']=rho
            # All radial rays are segments. The full band's maximum distance from center is at the two ends.
            speed=arb(bounds['angular_velocity_upper'])
            cover=speed*a(float(c.hi))*arb.pi()/N
            maxcone=max(sum((v-a(float(w)))**2 for v,w in zip(c.true_point(2*arb.pi()*j/N,a(float(radius))),center)).sqrt().upper()
                        for radius in (c.lo,c.hi) for j in range(N))+cover
            rec['cone_ball_radius_upper']=str(maxcone.upper())
            wr=cp.collar(np.full_like(ug,L),ug,L,beta,arc['sample'])
            def donor(s,u):
                out=np.zeros((6,)+s.shape+(3,));w=options['seam']
                l=s<=2.001*w*s0;r=s>=L-2.001*w*(L-s1)
                if np.any(l):out[:,l]=lower(s[l],u[l])
                if np.any(r):out[:,r]=cp.collar(s[r],u[r],L,beta,arc['sample'])
                return out
            try:
                world=spectral.World(c,L,ug,wl,wr,options)
                rec['construction']='clamped physical-height Fourier graph'
            except ValueError as exc:
                world=Cartesian(c,L,ug,wl,wr,options)
                rec['construction']='clamped Cartesian quintic with two analytic donor restores'
                rec['height_graph_issue']=str(exc)
            fields=[];rec['material_maps']=[]
            for sg,ugrid in grid:
                w,maps=world.field(sg,ugrid,donor(sg,ugrid));fields.append(w);rec['material_maps'].append(maps)
            tv,uv=np.meshgrid(np.linspace(0.,cut,32),np.arange(117)*2*np.pi/117,indexing='ij')
            P,norm=cp.samples(tv,uv);hard=(np.vstack((fixed,belt,P[0].reshape(-1,3))),np.vstack((hn,hn[:len(belt)],norm.reshape(-1,3))))
            kh=max(float(abs(ck).max()),float((1/atlas[-1]).upper()))
            rows.append((c,cp,hard,kh,mean,fields,max(float(maxcone.upper()),rho)))
            write()
        # Use one true radial compression and one clamped metric for every existing physical time layout.
        identity=np.ceil((max(v[-1] for v in rows)+.0002)*10000)/10000
        if not a(float(identity))>a(F(142724,100000))+sum(a(float(z))**2 for z in center).sqrt():
            raise ArithmeticError('The original protected shoulder may leave the common identity ball')
        width=plan['radius_transition'];res['common_spatial_enclosure']=dict(center=center.tolist(),identity=identity,
                transition_width=width,analytic_diameter_upper=str((2*(a(float(identity))+a(float(width)))).upper()))
        physical=[]
        for stage,(c,cp,hard,kh,mean,fields,_) in enumerate(rows):
            rs=res['stages'][stage];post=[];rs['ambient']=[];rs['geometry']=[]
            for j,(w,(s,u)) in enumerate(zip(fields,grid)):
                W,info=radial_image(w,center,identity,width);post.append(W);rs['ambient'].append(info)
                N=S.targets.geom.curvature(W)[3]
                rd=dict(max_absolute_curvature=float(abs(N).max()),peak=S.rescue.peak_info(W,s,u))
                if j<2:
                    rd['actual']=S.parent.actual(W,hard,kh)
                    rd['hard_errors']=[np.max(abs(W[:,0]-lower(s[0],u[0])),axis=(1,2)).tolist(),
                        np.max(abs(W[:,-1]-cp.collar(s[-1],u[-1],L,beta,arc['sample'])),axis=(1,2)).tolist()]
                rd['archive']=save(f'conical-spindle-stage-{stage}-field-{j}.npz',s=s,u=u,W=W,pre=w,
                                   cap=np.asarray(rs['cap']),apex=c.apex,quaternion=c.Q,cone=np.array([c.lo,c.hi,c.theta,c.e]))
                rs['geometry'].append(rd)
            physical.append(post);write()
        work=grid[0][0][::2,::2];workfields=[h[0][:,::2,::2] for h in physical]
        best=None
        for weights in plan['lapses']:
            M=clocks.Metric(edges,rows[0][0],L,cfg['strut'],weights)
            result=M.solve(work,workfields,plan['degree'],plan['gauss'],5)
            res['references'].append(result)
            if not result['gauss']:write();continue
            result['two_end_means']=[M.mean_test(a(float(c.e)),a(float(c.theta)),mean,active_r) for c,_,_,_,mean,_,_ in rows]
            result['metrics']=[[old.spectrum(w,s,M) for w,(s,u) in zip(h,grid)] for h in physical]
            z=max(max(row[0]['relative'],row[1]['relative']) for row in result['metrics'])
            result['worst_independent_gram']=z
            if best is None or z<best[0]:best=(z,len(res['references'])-1)
            write()
        res['best_common_reference']=None if best is None else best[1]
        res['status']='complete';res['scope']='All stages share exact intrinsic metrics on both analytic polar caps and on the theoretical conical band. Three entire time slices and their physical joining maps have been built. The full time continuum of the joins, their two-sided tube and the original approximation target still require verification.';write()
    except BaseException as exc:
        res.update(status='partial',issue=repr(exc));write();raise


if __name__=='__main__':main()
