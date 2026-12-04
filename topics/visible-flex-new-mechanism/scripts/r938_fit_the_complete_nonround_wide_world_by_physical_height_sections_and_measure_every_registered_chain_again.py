"""Fit and measure a height-supported physical bending of the actual supported nonround wide world."""
import argparse,hashlib,json,time,traceback
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import r938_join_the_actual_nonround_wide_cap_by_positive_nested_supports_and_vary_the_full_spatial_sections as old
import r938_bound_the_lengths_of_both_wide_convex_mirrors_by_all_their_fixed_center_supports as budget
import r938_bend_the_actual_horizontal_wide_sections_to_raise_short_registered_distances_under_physical_curvature_and_ball_constraints as new
paid=old.paid;geom=old.geom;physical=old.physical;shape=old.shape;pose=old.pose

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
        before=parent.world.world.world;left=D['rim'][0]
        doc=load('shape','summary');state=load('shape','choice');secs=load('shape','centers')
        cc=load('shape','rim');prior=doc['worlds'][0]
        if doc['status']!='complete' or not doc['cap_maximum_branch'][-1]['certified_at_every_direction_in_the_registered_gauss_interval']:
            raise ValueError('The original nested nonround support was not registered')
        H,S,cut,h=[float(cc[k]) for k in ('H','S','cut','h')];r=o['design_reach'];rr=o['auxiliary_radius'];L=o['material_length'];d['source_world']=cfg['shape']['summary']
        o['necessary_reach']=H/5
        model=new.Bending(o['controlled_origin_radius'],*o['vertical_band'],o['physical_spline_controls'],o['angular_degree'])
        d.update(status='reading new convex capacity before forming the physical field',new_shape_parameters=model.size,old_chain_optimizations=0)
        try:d['whole_convex_mirror_capacity']=budget.run(left,[H,S,cut],h,o)
        except (ArithmeticError,ValueError,OverflowError) as exc:d['capacity_read_failure']=dict(error=repr(exc),trace=traceback.format_exc())
        save()
        morph=old.paidworld.perturb.Spindle(S,H,cut,h,o['polar_taper']);sphere=shape.SphereHard(H,S,cut,L)
        hard=[oldr[0].hard,old.nested.SpindleHard(morph,sphere,left.shape[1],o['true_register_samples'])]
        caps=old.nested.NestedCaps(rr,H,S,cut,h,o['polar_taper'],o['cap_positive_quadrature'])
        caps.center_delta=np.nextafter(float(Q(doc['cap_maximum_branch'][-1]['maximum_point_difference'])),np.inf)
        raw=old.nested.World(before,cc['rim'],caps,o)
        row=dict(banks=[dict(centers=secs[k].tolist()) for k in ('x','y')])
        base=old.search.Mixtures(raw,row,secs['oblique'],o);base.weights=state['weights']
        if min(state['weights'])<-1e-12 or abs(sum(state['weights'])-1)>1e-12:raise ValueError('Expected the archived convex combination')
        chosen=np.tensordot(state['weights'],state['world_positions'],axes=1)
        g=new.graph_at(chosen,model.point_columns(chosen),state['required_lengths'],len(state['endpoint_angles']),0,o,0)
        # Only the changed part of each physical mirror is reintegrated.
        gl,gw=np.polynomial.legendre.leggauss(o['mirror_delta_order']);knots=np.linspace(.040001,.959999,o['mirror_delta_spans']+1)
        x=(knots[:-1,None]+np.diff(knots)[:,None]*(gl+1)/2).ravel();wx=(np.diff(knots)[:,None]*gw/2).ravel()
        mirrors=[]
        for i,p in enumerate((0.,np.pi/2)):
            f=base.geometry(x,np.full_like(x,p))[2]
            if np.any((f[0,[0,-1],2]>model.low)&(f[0,[0,-1],2]<model.high)):
                raise ValueError('A radial integral boundary cuts the changed mirror')
            mirrors.append((f[1],model.columns(f)[:,1],wx,prior['independent_physical_mirror_lengths'][i]))
        # The two whole layouts and true physical collars are immutable input files.
        materials=[load('shape',k) for k in ('work','held')]
        layers=[load('shape',k) for k in ('left_collar','right_collar')]
        freshx=np.linspace(.0411,.9589,o['fresh_latitudes']);ua=2*np.pi*(np.arange(o['fresh_angles'])+.319)/o['fresh_angles']
        t,u=np.meshgrid(freshx,ua,indexing='ij');fresh=base.geometry(t.ravel(),u.ravel())[2]
        ox=np.linspace(0,cut,37);ring=np.stack([left,pose.sphere_co(H,S,np.array([cut]),modes=left.shape[1])[0]])
        fix0=geom.cloud(dict(rim=ring,arc=S*ox,disk_nodes=pose.sphere_co(H,S,ox,False),height=H),o['hard_angles'])
        fixed=morph.points(*fix0)
        # Obtain fresh held chain points only; the previous forty-direction
        # layout was loaded verbatim. All later radial changes are analytic.
        count=o['new_held_network_angles'];ph=(np.arange(count)+.217)*2*np.pi/count
        f0=hard[0](np.zeros(count),ph);f1=hard[1](np.ones(count),ph);P=[f0[0]]
        a0=base.rims[0].lift(ph);a1=base.rims[1].lift(ph);da=(a1-a0+np.pi)%(2*np.pi)-np.pi
        for frac in o['new_chain_levels']:
            if frac<=.04 or frac>=.96:raise ValueError('A spatial graph site may lie in a replaced hard collar')
            P.append(base.geometry(np.full(count,frac),a0+frac*da)[2][0])
        P.append(f1[0]);P=np.vstack(P);ng=count*6;ph1=2*np.pi*(np.arange(ng)+.177)/ng
        fa=hard[0](np.zeros(ng),ph1);fb=hard[1](np.ones(ng),ph1);na=shape.original.figure.combine(fa)[0];nb=shape.original.figure.combine(fb)[0]
        required=[]
        for j in range(count):
            _,v=pose.turns(fa[0],np.roll(fb[0],-j*6,axis=0),na,np.roll(nb,-j*6,axis=0),1/o['necessary_reach'])
            required.append(float(max(v)))
        other=new.graph_at(P,model.point_columns(P),required,count,0,o,.217)
        original=[z['six'].reshape(6,-1,3) for z in materials]+[fresh]+[z['six'].reshape(6,-1,3) for z in layers]
        if any(np.max(abs(model.point_columns(z['six'][0].reshape(-1,3))))>0 for z in layers):
            raise ValueError('The proposed height band intersects a protected physical collar')
        allf=np.concatenate(original,axis=1)
        # All changing points and an independently offset collection of
        # stationary neighbors participate in the sampled full-geometry guard.
        allcols=model.columns(allf)
        ix=np.unique(np.r_[np.arange(0,len(fresh[0]),3),np.arange(1,len(fresh[0]),9)]);train=fresh[:,ix]
        sel=np.unique(np.r_[np.arange(0,original[0].shape[1],6),np.arange(1,original[0].shape[1],17)])
        states=[(train,model.columns(train),fixed),(original[0][:,sel],model.columns(original[0][:,sel]),fixed)]
        def evaluate(v):
            f=new.changes(allf,allcols,v);N,D,area,k,rays=new.geometry(f);balls=paid.old.paid.probe.test_contacts(f[0],N,fixed,[r,o['necessary_reach']])
            work=g.read_at(v)[0]['worst'];held=other.read_at(v)[0]['worst']
            lengths=[]
            for originalT,df,w,oldL in mirrors:
                nt=originalT+np.einsum('i,inj->nj',v,df)
                lengths.append(float(oldL+w@(np.linalg.norm(nt,axis=1)-np.linalg.norm(originalT,axis=1))))
            scores=[work[0]['ratio'],held[0]['ratio'],min(lengths)/max(g.needed[0],other.needed[0])]
            peak=max(prior['peak_curvature'] if abs(prior['physical'][0]['peak_curvature']-prior['peak_curvature'])<1e-9 else 0.,float(np.max(abs(k))))
            pen=max(z['penetration'] for z in balls[0]['ordered'])
            return dict(work=work[:2],held=held[:2],mirror_lengths=lengths,minimum_ratio=min(scores),peak_curvature=peak,
                peak_point=f[0,np.unravel_index(np.argmax(abs(k)),k.shape)[0]].tolist(),working_ball_penetration=pen,
                balls=balls,minimum_coordinate_area=float(min(area)),origin_radius=float(max(H,np.max(np.linalg.norm(f[0],axis=1)))),
                amplitude_interval=model.norm(v))
        v=np.zeros(model.size);best=evaluate(v);d.update(status='new world directions',initial=best,stages=[])
        record=field('wide-saved-world-physical-bending-basis.npz',knots=model.bas.t,modes=model.modes,height_band=[model.low,model.high],
                    radius=model.rb,baseline_material_sha=cfg['shape']['work']['sha256']);d['basis']=record;save()
        for j,trust in enumerate(o['shape_steps']):
            direction,rep=new.line_problem(model,g,v,states,o,r,trust,mirrors)
            stage=dict(lp=rep,attempts=[],accepted=None);d['stages'].append(stage);save()
            if direction is None:continue
            stage['direction']=field('wide-physical-radial-direction-%d.npz'%j,base=v,direction=direction)
            candidates=[]
            for a in o['shape_fractions']:
                trial=v+a*direction;rec=evaluate(trial)
                keep=(rec['minimum_ratio']>best['minimum_ratio']+o['ratio_gain'] and rec['working_ball_penetration']<=o['ball_read_limit']
                    and rec['peak_curvature']<=1/r+1e-6 and rec['origin_radius']<=o['controlled_origin_radius']+2e-10 and rec['amplitude_interval']<=o['amplitude_cap']+1e-8)
                stage['attempts'].append(dict(fraction=a,eligible=bool(keep),read=rec))
                if keep:candidates.append((rec['minimum_ratio'],a,trial,rec))
                save()
            if candidates:
                _,a,v,best=max(candidates,key=lambda q:q[0]);stage['accepted']=a
            stage['state']=field('wide-real-horizontal-section-state-%d.npz'%j,coefficients=v,window=[model.low,model.high],radius=model.rb)
            save()
        fields=[];reads=[]
        for j,z in enumerate(materials):
            f0=z['six'].reshape(6,-1,3);f=new.changes(f0,model.columns(f0),v);fieldshape=f.reshape(z['six'].shape)
            x,u=np.meshgrid(z['fraction'],z['u'],indexing='ij')
            reads.append(paid.old.stats(f,x.ravel(),u.ravel(),r,len(z['u'])))
            fields.append(field('wide-new-horizontal-bending-material-%d.npz'%j,fraction=z['fraction'],u=z['u'],six=fieldshape))
        d.update(status='complete',selected=best,materials=reads,fields=fields,
            original_open_collars=prior['open_collars'],unrestricted_shape_minimum_factor=1-model.norm(v),
            scope='The entire actual surface uses one horizontal radial deformation with fixed physical heights. Both hard caps and both previously measured open donor collars are fixed. The fractional amplitude gives a global radial monotonicity bound. Finite ordered normal balls, principal curvatures and registered chord networks have been measured on the changed position. Convex support capacity is a separate conditional bound; the deformed surface can be nonconvex.');save()
    except BaseException as e:d.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
if __name__=='__main__':main()
