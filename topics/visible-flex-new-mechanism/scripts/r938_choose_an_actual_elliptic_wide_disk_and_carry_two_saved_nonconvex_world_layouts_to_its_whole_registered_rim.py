"""Use different actual polar disks to change the two hard mirror ends and carry the reached physical sphere."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
import r938_fit_the_complete_nonround_wide_world_by_physical_height_sections_and_measure_every_registered_chain_again as parent
import r938_enclose_the_registered_wide_mirror_capacities_with_a_periodically_reduced_hard_fourier_frame as caps
import r938_change_the_anisotropy_and_axis_of_the_actual_nonround_wide_polar_disk_and_transport_its_whole_spatial_annulus as proj

old=parent.old
paid=parent.paid
new=parent.new
pose=parent.pose
geom=parent.geom
shape=parent.shape


def registered_points(left,H,S,cut,h,axis,n,phase,levels):
    u=2*np.pi*(np.arange(n)+phase)/n
    l=left(np.zeros(n),u)
    a,N=proj.actual_disk(S,H,h,axis,np.full(n,cut),u)
    n2=n*5;u2=2*np.pi*(np.arange(n2)+.371)/n2
    l2=left(np.zeros(n2),u2);Nl=shape.original.figure.combine(l2)[0]
    P,Np=proj.actual_disk(S,H,h,axis,np.full(n2,cut),u2)
    costs=[]
    for j in range(n):
        _,cost=pose.turns(l2[0],np.roll(P,-j*5,axis=0),Nl,np.roll(Np,-j*5,axis=0),5/H)
        costs.append(float(max(cost)))
    return l[0],a,costs


def chain(points,n,required,r):
    g=old.search.FiniteChains.__new__(old.search.FiniteChains)
    g.points=points[None];g.n=n;g.r=r;g.last=len(points)-n;g.needed=np.array(required)
    rep,_=g.read(np.ones(1))
    return rep['worst'][:3]


def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='restoring accepted deformed surface',old_world_steps=0,old_trial_fractions=0,worlds=[])
    def save():
        d['inner_ns']=time.perf_counter_ns()-start
        geom.write_json(out/'summary.json',d)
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
        wp=load('horizontal','summary');ctrl=load('horizontal','state')['coefficients'];materials=[load('horizontal',k) for k in ('work','held')]
        if wp['status']!='complete' or [s['accepted'] for s in wp['stages']]!=[.08,.08,None,None]:raise ValueError('Different actual horizontal world')
        layers=[load('shape',k) for k in ('left_collar','right_collar')]
        archive=load('shape','summary');state=load('shape','choice');secs=load('shape','centers');cc=load('shape','rim')
        H,S,cut,h0=[float(cc[k]) for k in ('H','S','cut','h')];left=cc['rim'][0];L=o['material_length'];rr=o['auxiliary_radius'];r=o['design_reach']
        o['necessary_reach']=H/5
        try:d['convex_mirror_capacity']=caps.run(left,[H,S,cut],h0,o)
        except (ValueError,ArithmeticError,OverflowError) as exc:d['convex_mirror_capacity_error']=dict(reason=repr(exc),trace=traceback.format_exc())
        save()
        D=load('port','selected');surface,previous=parent.physical.setup(o,load('prior','physical'),load('prior','coordinates'),D,load('left','field'),load('left','summary'),load('disk','state'))
        if not np.array_equal(D['rim'][0],left):raise ValueError('Hard left Fourier field changed')
        hard0=previous[0].hard;sph=shape.SphereHard(H,S,cut,L);sp0=old.paidworld.perturb.Spindle(S,H,cut,h0,o['polar_taper'])
        right=old.nested.SpindleHard(sp0,sph,left.shape[1],o['true_register_samples'])
        oldcap=old.nested.NestedCaps(rr,H,S,cut,h0,o['polar_taper'],o['cap_positive_quadrature']);oldcap.center_delta=np.nextafter(float(Q(archive['cap_maximum_branch'][-1]['maximum_point_difference'])),np.inf)
        raw=old.nested.World(surface.world.world.world,cc['rim'],oldcap,o)
        banks=dict(banks=[dict(centers=secs[k].tolist()) for k in ('x','y')]);base=old.search.Mixtures(raw,banks,secs['oblique'],o);base.weights=state['weights']
        model=new.Bending(o['controlled_origin_radius'],*o['vertical_band'],o['physical_spline_controls'],o['angular_degree'])
        def active(f):return new.changes(f,model.columns(f),ctrl)
        def nodes(z):
            v=z['six'][0];x=z['fraction'];indices=np.where((x>.025)&(x<.975))[0]
            sel=indices[np.rint(np.linspace(0,len(indices)-1,min(20,len(indices)))).astype(int)]
            return v[sel,::2].reshape(-1,3)
        work=nodes(materials[0]);held=nodes(materials[1])
        # The hard cloud is independently built from the original round cap and
        # unchanged shoulder. The old nonround map supplies the initial hard data.
        ox=np.linspace(0,cut,37);ring=np.stack([left,pose.sphere_co(H,S,np.array([cut]),modes=left.shape[1])[0]])
        fixed=sp0.points(*geom.cloud(dict(rim=ring,arc=S*ox,disk_nodes=pose.sphere_co(H,S,ox,False),height=H),o['hard_angles']))
        n=o['anisotropic_work_angles'];scores=[];d['proposals']=scores
        probe=materials[0]['six'].reshape(6,-1,3)[:,::7]
        natural={}
        for h in o['anisotropies']:
            for axis in (0,1):
                l,up,need=registered_points(hard0,H,S,cut,h,axis,n,.297,o)
                for span in o['anisotropic_transition_heights']:
                    dec=proj.Shape(S,H,h0,h,axis,span)
                    rec=dict(h=h,axis=axis,transition=span,form='analytic cap and ambient transport')
                    try:
                        Qp=dec.points(work);chainread=chain(np.vstack([l,Qp,up]),n,need,H/5)
                        f=dec.map(probe);normal,_,area,k0,_=proj.geometry(f)
                        rec.update(short=chainread[0],peak=float(abs(k0).max()),minimum_area=float(area.min()),max_frame_residual=dec.maximum_foot_residual)
                        penal=max(0,rec['peak']*r-1)
                        rec['score']=chainread[0]['ratio']-o['anisotropic_curvature_penalty']*penal
                    except (FloatingPointError,ValueError,ArithmeticError,np.linalg.LinAlgError) as e:rec['error']=repr(e)
                    scores.append(rec)
                save()
        ok=[q for q in scores if 'score' in q]
        if not ok:raise ArithmeticError('No finite screened polar change')
        rank=lambda q:q['score']
        choices=[max(ok,key=rank),max(ok,key=lambda q:q['short']['ratio']),max((t for t in ok if t['axis']!=max(ok,key=rank)['axis']),key=rank)]
        if len({(t['h'],t['axis'],t['transition']) for t in choices})<3:
            choices+=sorted(ok,key=rank,reverse=True)
        take=[]
        for z in choices:
            if z not in take:take.append(z)
            if len(take)==3:break
        o['donor_physical_extents']=[previous[0].extent,S*o['polar_taper']/3]
        # Cache the two transferred collar integrands and the complete middle
        # integrands from their true transverse/normal charts at a new order.
        class Record:
            def __init__(self):self.arr=[]
            def map(self,f):self.arr.append(active(f));return f
        rec=Record();integ=old.paidworld.arcfit.Integrals(base,[hard0,right],L,rec,o,o['anisotropic_arc_order'])
        core=o['arc_physical_core'];ext=o['arc_physical_extent'];yy,wcap=old.paidworld.arcfit.quadrature(np.r_[0.,core*np.array([.025,.15,.25,.5,.75,1.,1.5,3.,10.,50.]),ext*np.array([.12,.21,.38,.5,.65,.81,.92,1.,1.014])],o['anisotropic_arc_order'])
        middle=[active(z['f']) for z in integ.data]
        for no,z in enumerate(take):
            h=z['h'];axis=z['axis'];tm=z['transition'];dec=proj.Shape(S,H,h0,h,axis,tm);result=dict(h=h,axis=axis,transition=tm,materials=[],physical=[],integrals=[],files=[])
            d['worlds'].append(result);save()
            try:
                fparts=[]
                for j,t in enumerate(materials+layers):
                    f=dec.map(t['six'].reshape(6,-1,3));fparts.append(f)
                    if j<2:
                        xx,uu=np.meshgrid(t['fraction'],t['u'],indexing='ij');result['materials'].append(paid.old.stats(f,xx.ravel(),uu.ravel(),r,len(t['u'])))
                        result['files'].append(field('wide-distinct-polar-disk-%d-material-%d.npz'%(no,j),fraction=t['fraction'],u=t['u'],six=f.reshape(t['six'].shape)))
                    else:
                        result['physical'].append(paid.old.stats(f,t['y'],t['q'],r,0))
                        result['files'].append(field('wide-distinct-polar-disk-%d-collar-%d.npz'%(no,j-2),y=t['y'],q=t['q'],six=f))
                for i,t in enumerate(integ.data):
                    val=sum(float(wcap@np.linalg.norm(dec.map(rec.arr[2*i+j])[1],axis=1)) for j in range(2))
                    val+=float(t['weight']@np.linalg.norm(dec.map(middle[i])[1],axis=1));result['integrals'].append(val)
                n=o['anisotropic_held_angles'];lo,up,need=registered_points(hard0,H,S,cut,h,axis,n,.173,o)
                result['independent_shortest']=chain(np.vstack([lo,dec.points(held),up]),n,need,H/5)
                fs=np.concatenate(fparts,axis=1);norm,_,area,K,_=proj.geometry(fs);hard=dec.points(*fixed)
                dsite=2*np.pi*(np.arange(145)+.321)/145
                xgrid,u=np.meshgrid(1+np.array([-.0000002,-.0000001,0,.0000001,.0000002]),dsite,indexing='ij');t=xgrid.ravel();u=u.ravel()
                donor=sph(t,u)
                # Evaluate the candidate's exact disk map on the original round
                # chart independently, including the six position derivatives.
                orient=(lambda f:np.stack([f[:,:,1],-f[:,:,0],f[:,:,2]],axis=2)) if axis else (lambda f:f)
                invorient=(lambda f:np.stack([-f[:,:,1],f[:,:,0],f[:,:,2]],axis=2)) if axis else (lambda f:f)
                direct=old.paidworld.perturb.Spindle.__new__(old.paidworld.perturb.Spindle)
                direct.s=S;direct.H=H;direct.h=h;direct.cut=cut;direct.c=H-S;direct.cosine=np.cos(cut+o['polar_taper']/3);direct.z0=.33;direct.z1=.68
                expected=invorient(direct.map(orient(donor)))
                measured=dec.map(right(t,u))
                result.update(status='complete',two_sided_open_upper_six=np.max(abs(measured-expected),axis=(1,2)).tolist(),
                    unchanged_lower_six=float(np.max(abs(fparts[2]-layers[0]['six'].reshape(6,-1,3)))),
                    maximum_cap_foot_residual=dec.maximum_foot_residual,minimum_foot_derivative=dec.minimum_foot_derivative,
                    peak_curvature=float(np.max(abs(K))),minimum_area=float(np.min(area)),origin_radius=float(max(H,np.linalg.norm(fs[0],axis=1).max(),np.linalg.norm(hard[0],axis=1).max())),
                    ordered_balls=paid.old.paid.probe.test_contacts(fs[0],norm,hard,[r,H/5]))
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as ex:result.update(status='failed',reason=repr(ex),trace=traceback.format_exc())
            save()
        d.update(status='complete',scope='Every proposal changes the upper analytic nonround disk in the world; both polar principal curvatures, its feet, shared labels, and a complete pair of open physical collars belong to that changed assembly. Each spatial chain bound is conditional on retaining its points and on the proposed reach. A positive local normal-tube inverse does not certify the interpolated ambient map or a whole closed normal tube.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
