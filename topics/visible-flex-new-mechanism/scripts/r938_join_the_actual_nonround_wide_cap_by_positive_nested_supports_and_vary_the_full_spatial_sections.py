"""Fit a true nonround convex support world against every registered angular offset."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import ctx
import r938_select_two_independent_mirror_support_sections_and_measure_their_complete_nonround_wide_surfaces as paidworld
import r938_average_the_true_contracted_nonround_polar_disks_and_recover_each_spatial_support_center as nested
import r938_bound_the_unique_support_point_on_every_contracted_nonround_spindle_rim as directed
import r938_separate_short_registered_paths_on_convex_mixtures_of_the_true_nonround_wide_supports as search

paid=paidworld.paid;shape=paidworld.shape;pose=paidworld.pose;P=paidworld.P
physical=paidworld.physical;geom=paidworld.geom

class Identity:
    @staticmethod
    def map(f):return f

def full_field(world,hard,rims,L,core,extent,o):
    ph=[physical.F.PhysicalRim(hard[i],world,i,L,o['donor_physical_extents'][i]) for i in range(2)]
    patch=[paid.compact.MomentReturn(k,core,extent) for k in ph]
    registered=shape.jets.Registered(world,rims,L,o['register_angles'])
    def read(x,u):
        f=registered.geometry(x,u)[2]
        for i,arc in enumerate(patch):
            hit=np.flatnonzero((x-i)*(1-2*i)<o['material_chart_extent'])
            for j in range(0,len(hit),48):
                jj=hit[j:j+48];f[:,jj]=arc.registered(x[jj],u[jj],f[:,jj])
        return f
    return ph,patch,read

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='restoring wide lower shoulder',worlds=[],old_center_fits=0,old_material_cutoffs=0,old_Cauchy_evolutions=0)
    def save():d['inner_ns']=time.perf_counter_ns()-start;geom.write_json(out/'summary.json',d)
    def load(g,k):
        i=cfg[g][k];p=a.input/g/i['name'];b=p.read_bytes()
        assert len(b)==i['bytes'] and hashlib.sha256(b).hexdigest()==i['sha256']
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as f:return {k:f[k] for k in f.files}
    def field(name,**arrays):
        p=out/name;np.savez_compressed(p,**arrays);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        D=load('port','selected');parent,oldr=physical.setup(o,load('prior','physical'),load('prior','coordinates'),D,load('left','field'),load('left','summary'),load('disk','state'))
        before=parent.world.world.world;left=D['rim'][0];st=[load('compact',v) for v in ('work','held')]
        prev=load('bank','summary');old=prev['worlds'][1];v=old['parameters']
        V=old['nonround'][0];h=V['h'];H,S,cut=[v[k] for k in ('H','S','cut')]
        if (H,S,cut,h)!=(1.45,1.14,.52,.998) or not V['hard_analytic']['both_signed_contracted_supports']:
            raise ValueError('Changed true nonround receiving disk')
        basis_state=load('bank','controls')
        if not np.array_equal(basis_state['rim'][0],left):raise ValueError('Changed registered lower rim')
        L=o['material_length'];r=o['design_reach'];rr=o['auxiliary_radius'];core=float(basis_state['core']);extent=float(basis_state['extent'])
        tp=pose.Taper(S,H,cut,rr,o['polar_taper'])
        sphere=shape.SphereHard(H,S,cut,L);morph=paidworld.perturb.Spindle(S,H,cut,h,o['polar_taper'])
        donor=nested.SpindleHard(morph,sphere,left.shape[1],o['true_register_samples'])
        hh=donor.coefficients([1.]);right=np.stack([hh[i][0]/L**i for i in range(3)])
        rims=np.stack([left,right]);hard=[oldr[0].hard,donor]
        caps=nested.NestedCaps(rr,H,S,cut,h,o['polar_taper'],o['cap_positive_quadrature'])
        raw=nested.World(before,rims,caps,o)
        ctx.prec=128;proof=directed.certify(S,H,cut,h,rr,o['polar_taper'],left,raw.rims,o['whole_plane_cells'])
        d.update(status='enclosed the nonround support branch',old_pose_searches=0,old_section_fits=0,
            cap_maximum_branch=proof,canonical_right=field('true-nonround-contracted-disk-register.npz',rim=rims,H=H,S=S,cut=cut,h=h))
        save()
        if not proof[-1]['certified_at_every_direction_in_the_registered_gauss_interval']:raise ArithmeticError('The complete angular maximum was not isolated')
        caps.center_delta=np.nextafter(float(Q(proof[-1]['maximum_point_difference'])),np.inf)
        o['donor_physical_extents']=[oldr[0].extent,S*o['polar_taper']/3]
        n0=o['round_port_angles'];u=2*np.pi*(np.arange(n0)+.137)/n0
        initial=hard[0](np.zeros(n0),u);nx=shape.original.figure.combine(initial)[0]
        o['necessary_reach']=max(2*H,float(2*np.max(abs(initial[0,:,0]))))/10
        row,points=search.sections(initial[0],nx,H,S,cut,rr,o);world=search.Mixtures(raw,row,points,o)
        insert=np.vstack([*(np.asarray(v['centers']).reshape(-1,3) for v in row['banks']),points])
        depth=3+int(np.ceil(np.log2(max(1,len(insert)))));allow=Q.from_float(o['mirror_outer_width'])+Q(35,256)*depth*Q.from_float(o['mirror_bank_width'])
        lower=P.certify(left,insert,Q.from_float(rr),allow,o['whole_plane_cells'])
        ar=directed.ar;alpha=ar(cut)+ar(o['polar_taper'])/3;upper_gaps=[]
        dC=P.old.ar(Q(V['hard_analytic']['contracted_center_displacement_upper']))
        dN=P.old.ar(Q(V['hard_analytic']['cap_normal_difference_upper']))
        for pt in insert:
            v0=P.vec(pt);z=P.vec(pt);z[2]-=ar(H)-ar(S)
            gap=ar(S)-ar(rr)-paidworld.upper(z,alpha)
            err=dC+dN*(paidworld.norm_bounds(v0)[1]+abs(ar(H)-ar(S))+ar(S)-ar(rr))
            upper_gaps.append(P.old.outward(gap-err-P.old.ar(allow),-1))
        disk_lower=Q(old['directed_hard_supports'][-1]['minimum_margin'][0])-Q(proof[-1]['maximum_point_difference'])
        room=Q.from_float(o['round_smooth_width'])
        d.update(new_sections=field('wide-new-unrestricted-spatial-center-groups.npz',
                    x=np.array(row['banks'][0]['centers']),y=np.array(row['banks'][1]['centers']),oblique=points),
            complete_center_count=len(insert),lower_center_support=lower,new_spindle_to_center_margin=str(min(upper_gaps)),
            lower_to_whole_minkowski_average_margin=str(disk_lower),original_round_enclosure=old['directed_hard_supports'][-1],
            disk_to_lower_margin=V['hard_analytic']['new_disk_to_lower_margin'])
        save()
        if not lower[-1]['pass_gate'] or min(upper_gaps)<=0 or disk_lower<=room:
            raise ArithmeticError('A new support can reach a designated hard normal')
        xo=np.array(o['network_levels'])
        if min(xo)<=o['material_chart_extent'] or max(xo)>=1-o['material_chart_extent']:
            raise ValueError('Interior network contains a point in a modified collar')
        graph=search.FiniteChains(world,hard,xo,o['network_angles'],o)
        d['turn_cones_on_the_two_actual_mirrors']=search.turn_bound(hard,o['necessary_reach'],graph.needed[0])
        w,results=graph.fit();world.weights=w
        d.update(status='selected a new full convex mixture',work_network=results,
            selected_controls=field('wide-complete-registered-nonround-chain-choice.npz',weights=w,levels=xo,
                world_positions=graph.points,required_lengths=graph.needed,endpoint_angles=graph.angles));save()
        held=search.FiniteChains(world,hard,np.asarray(o['independent_levels']),o['independent_network_angles'],o,phase=.427)
        report,_=held.read(w);d.update(independent_network=report);save()
        o['donor_physical_extents']=[oldr[0].extent,S*o['polar_taper']/3]
        ph,patch,read=full_field(world,hard,rims,L,core,extent,o)
        rec=dict(material=[],physical=[],open_collars=[]);d['worlds']=[rec]
        allx=[];alln=[];maximum=0.;rad=0.
        def account(f,x,u,n=0):
            nonlocal maximum,rad
            g=paid.old.stats(f,x,u,r,n);X,N,*_=paid.old.measures(f);allx.append(X);alln.append(N)
            maximum=max(maximum,g['peak_curvature']);rad=max(rad,g['maximum_radius']);return g
        q=2*np.pi*(np.arange(o['uncut_probe_angles'])+.331)/o['uncut_probe_angles']
        for i,k in enumerate(patch):
            y,u=np.meshgrid((1-2*i)*np.unique(np.r_[core*np.array(o['core_transverse_levels']),extent*np.array(o['outer_transverse_levels'])]),q,indexing='ij')
            y=y.ravel();u=u.ravel();f=paid.physical_read(k,y,u)
            record=account(f,y,u);record['field']=field('wide-direct-nonround-physical-collar-%d.npz'%i,y=y,q=u,six=f)
            rec['physical'].append(record);save()
        for j,z in enumerate(st):
            xx,uu=np.meshgrid(z['fraction'],z['u'],indexing='ij');x=xx.ravel();u=uu.ravel();f=read(x,u)
            g=account(f,x,u,len(z['u']));g['field']=field('wide-direct-nonround-material-%d.npz'%j,fraction=z['fraction'],u=z['u'],six=f.reshape(z['six'].shape));rec['material'].append(g);save()
        for i,k in enumerate(ph):
            sign=1-2*i;t=i+sign*o['material_chart_extent']+np.zeros(len(q));y,_=k.project(world.geometry(t,q)[2],q)
            x,u=np.meshgrid(i+sign*core/L*np.array([0,.009,.022,.029,.038,.049,.054,.082,.16,.27,.58,1.08]),q,indexing='ij')
            x=x.ravel();u=u.ravel();f=read(x,u);g=account(f,x,u)
            jj=3*len(q);g.update(minimum_signed_transverse_at_cut=float(min(sign*y[0])),max_literal_six=np.max(abs(f[:,:jj]-hard[i](x[:jj],u[:jj])),axis=(1,2)).tolist())
            rec['open_collars'].append(g);save()
            if g['minimum_signed_transverse_at_cut']<=extent:raise ValueError('A material seam truncates a physical collar')
        ix=np.unique(np.r_[np.linspace(.025,.975,57),.07,.13,.87,.93]);ang=(np.arange(95)+.271)*2*np.pi/95
        t,u=np.meshgrid(ix,ang,indexing='ij');rec['independent_world']=account(read(t.ravel(),u.ravel()),t.ravel(),u.ravel(),len(ang))
        ox=np.linspace(0,cut,37);round_rim=basis_state['rim']
        fixed=geom.cloud(dict(rim=round_rim,arc=S*ox,disk_nodes=pose.sphere_co(H,S,ox,False),height=H),o['hard_angles'])
        fixed=morph.points(*fixed);X=np.vstack(allx);N=np.vstack(alln)
        rec.update(peak_curvature=maximum,origin_radius=rad,balls=paid.old.paid.probe.test_contacts(X,N,fixed,[r,rr]),flow=geom.flow(X,N,r),
            q_critical_residual=caps.q_residual,minimum_sampled_negative_second_derivative=caps.min_negative_hessian,
            hard_chart_reports=[p.report for p in ph]);save()
        arclength=paidworld.arcfit.Integrals(world,hard,L,Identity(),o,o['arc_independent_order'])
        rec['independent_physical_mirror_lengths']=[float(t['caps']+t['weight']@np.linalg.norm(t['f'][1],axis=1)) for t in arclength.data]
        # Refine only the new support integral on an independent set of Gauss
        # coordinates. Both quadratures evaluate the same positive average.
        cmp=nested.NestedCaps(rr,H,S,cut,h,o['polar_taper'],o['cap_finer_quadrature'])
        x,u=np.meshgrid(np.linspace(.05,.95,19),(np.arange(53)+.18)*2*np.pi/53,indexing='ij');Nmesh,_=raw.normal(x.ravel(),u.ravel())
        c0=shape.jets.arr(caps.center(Nmesh));c1=shape.jets.arr(cmp.center(Nmesh))
        rec['support_quadrature_six_differences']=np.max(abs(c0-c1),axis=(1,2)).tolist()
        d.update(status='complete',scope='All complete support branches are defined by the same positive Minkowski integral for the true nonround disk. The angular maximum proof covers every registered Gauss direction. Position and its two derivatives on the joined spatial annulus, open collars, finite shortest paths, quadrature and normal balls use the actual returned support. A global reach inequality and rotational common metric remain unproved.');save()
    except BaseException as e:d.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
