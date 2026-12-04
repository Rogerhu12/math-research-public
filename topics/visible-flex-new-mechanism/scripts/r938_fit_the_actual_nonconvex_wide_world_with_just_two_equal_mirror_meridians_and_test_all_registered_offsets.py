"""Resume a saved wide graph and move its physical curvature, contact pairs and marked distances together."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r938_join_both_actual_wide_donors_by_new_nonconvex_fixed_height_meridians_and_test_the_full_material_and_world_charts as old
import r938_preserve_the_two_registered_mirror_lengths_while_releasing_the_other_nonconvex_wide_sections as model
import r938_exchange_physical_curvature_short_registered_paths_and_two_moving_balls_on_the_mirror_length_manifold as fit
G=old.G;mat=old.mat

def meridians(world,phi,order):
    f=world.family
    bounds=np.unique(np.r_[f.knots,world.B.knots,world.end_width,1-world.end_width,.127,.367,.641,.877])
    b,w=np.polynomial.legendre.leggauss(order);dx=np.diff(bounds)
    x=(bounds[:-1,None]+dx[:,None]*(1+b)/2).ravel();w=(dx[:,None]*w/2).ravel()
    d=world.data(phi);rt=world.base(x,1)@d['co'][:,0]+world.B(x,1)[:,None]*d['amp'][0]
    return d['edge_lengths']+w@np.hypot(d['D'][0],rt)

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='restoring the saved tilted graph',stages=[],old_proposals=0,old_complete_layouts=0)
    def save():
        d['inner_ns']=time.perf_counter_ns()-start;old.geom.write_json(out/'summary.json',d)
    def load(g,k):
        q=cfg[g][k];p=a.input/g/q['name'];b=p.read_bytes()
        assert len(b)==q['bytes'] and hashlib.sha256(b).hexdigest()==q['sha256']
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**arrays):
        p=out/name;np.savez_compressed(p,**arrays);b=p.read_bytes();return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        prev=load('equal_sections','summary');rec=prev['worlds'][2];assert rec['status']=='complete' and rec['proposal']['bump']==1
        D=load('port','selected')
        _,hard=old.parent.physical.setup(o,load('prior','physical'),load('prior','coordinates'),D,load('left','field'),load('left','summary'),load('disk','state'))
        left=hard[0].hard;cc=load('shape','rim');S,H,cut=[float(cc[k]) for k in ('S','H','cut')];L=o['material_length'];r=o['design_reach'];o['necessary_reach']=H/5
        pick=rec['proposal'];h,axis=o['radial_graph_poles'][pick['port']]
        cap=(S,H,cut,h,int(axis),L);lo=o['true_material_strips'];hi=1-lo;P=G.Port(left,lo);Q=G.Port(None,hi,cap)
        b,w=np.polynomial.legendre.leggauss(o['hard_collar_order']);t=lo*(1+b)/2;w=lo*w/2
        edges=[(G.Port(left,x),a) for x,a in zip(t,w)]+[(G.Port(None,1-x,cap),a) for x,a in zip(t,w)]
        seed=G.World(P,Q,G.Bump(*o['controlled_accelerations'][pick['bump']]),False,pick['length'],o['section_order'],edges,pick['end_width'])
        held=load('equal_sections','physical');pr=held['phi'][::23];xq=held['x'][::17];ix=held['six'][:,::17,::23]
        baseerr=np.max(abs(seed.evaluate(xq,pr)[0]-ix),axis=(1,2,3));assert max(baseerr)<1e-8
        fam=model.Family(seed,o['two_mirror_controls'],o['two_mirror_degree'],o['two_mirror_order'])
        v=np.zeros(fam.size);world=model.Model(fam,v);joinerr=np.max(abs(world.evaluate(xq,pr)[0]-ix),axis=(1,2,3));assert max(joinerr)<5e-5
        d.update(parent_proposal=pick,parent_replay=baseerr.tolist(),two_root_replay=joinerr.tolist(),variables=len(v))
        ox=np.linspace(0,cut,43);oldring=np.stack((cc['rim'][0],old.parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]))
        Xn,Nn=old.geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=old.parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles'])
        mask=Xn[:,2]<.325;up,N=old.actual_disk(S,H,h,axis,*np.meshgrid(ox,old.ring(o['hard_angles']),indexing='ij'))
        fixed=(np.vstack((Xn[mask],up.reshape(-1,3))),np.vstack((Nn[mask],N.reshape(-1,3))))
        def grid(layout):
            nx,nphi,shift,nmark,nrings=layout
            x=np.unique(np.r_[np.linspace(0,1,nx),seed.B.knots,fam.knots,seed.end_width,1-seed.end_width,.096,.306,.408,.445,.879,.974])
            phi=2*np.pi*(np.arange(nphi)+shift)/nphi
            l,q,need=old.last.registered_points(left,H,S,cut,h,axis,nmark,shift,o)
            rings=np.linspace(.017,.983,nrings)
            net=(rings,2*np.pi*(np.arange(nmark)+shift)/nmark,l,q,need)
            return fit.Grid(world,x,phi,fixed,net,o)
        grids=[grid(row) for row in o['two_mirror_work_grids']];monitor=grid(o['two_mirror_monitor'])
        d['starting_monitor']=monitor.read(world);save()
        for j,spec in enumerate(o['two_mirror_steps']):
            gridj=grids[j%len(grids)];s,der=gridj.read(world,True);delta,lp=fit.solve(v,der,spec,o)
            stage=dict(index=j,start=s,lp=lp,tests=[],accepted=False);d['stages'].append(stage);save()
            if delta is None:continue
            if j==0:
                eps=1e-6;fv=world.evaluate(xq,pr)[0]
                pred=np.tensordot(delta,world.columns(xq,pr),axes=1).reshape(fv.shape)
                diff=(model.Model(fam,v+eps*delta).evaluate(xq,pr)[0]-model.Model(fam,v-eps*delta).evaluate(xq,pr)[0])/(2*eps)
                stage['direction_check']=dict(absolute=np.max(abs(diff-pred),axis=(1,2,3)).tolist(),scale=np.max(abs(pred),axis=(1,2,3)).tolist())
            best=None;reference=monitor.read(world)
            for weight in o['two_mirror_fractions']:
                row=dict(fraction=weight);stage['tests'].append(row)
                try:
                    trial=model.Model(fam,v+weight*delta);work=gridj.read(trial)
                    row['work']=work
                    if work['objective']>=s['objective']-2e-5:continue
                    other=monitor.read(trial);row['monitor']=other
                    gain=(s['objective']-work['objective']+reference['objective']-other['objective'])/2
                    if other['objective']<=reference['objective']+.003 and gain>2e-5 and (best is None or gain>best[0]):best=(gain,weight,trial)
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:row['issue']=str(ex)
            if best:
                _,weight,world=best;v=v+weight*delta
                stage.update(accepted=True,selected_fraction=weight)
            stage['controls']=file('wide-two-mirror-physical-controls-%d.npz'%j,controls=v,direction=delta,length=np.array(world.target))
            save()
        d['physical']=[];d['materials']=[];d['files']=[];fparts=[]
        d['mirror_lengths']=meridians(world,np.array([0.,np.pi/2]),o['two_mirror_independent_order']).tolist()
        for j,(nx,nu,shift) in enumerate(o['two_mirror_physical_held']):
            phi=2*np.pi*(np.arange(nu)+shift)/nu
            x=np.unique(np.r_[np.linspace(0,1,nx),seed.B.knots,fam.knots,seed.end_width,1-seed.end_width])
            F,R=world.evaluate(x,phi);xx,uu=np.meshgrid(x,phi,indexing='ij');score,_=old.table(F,xx.ravel(),uu.ravel(),r,nu)
            lengths=meridians(world,phi,o['two_mirror_independent_order']);score.update(section_length_range=[float(min(lengths)),float(max(lengths))],minimum_radius=float(R.min()))
            d['physical'].append(score);fparts.append(F.reshape(6,-1,3));d['files'].append(file('wide-two-mirror-physical-%d.npz'%j,x=x,phi=phi,six=F,section_lengths=lengths));save()
        n=o['two_mirror_final_marks'];ph=(np.arange(n)+.291)*2*np.pi/n
        le,ri,need=old.last.registered_points(left,H,S,cut,h,axis,n,.291,o)
        points=world.evaluate(np.linspace(.008,.992,27),ph)[0][0].reshape(-1,3)
        d['held_paths']=old.last.chain(np.vstack((le,points,ri)),n,need,H/5)
        W=np.concatenate(fparts,axis=1);N=old.geometry(W)[0];d['physical_balls']=old.paid.old.paid.probe.test_contacts(W[0],N,fixed,[r,H/5]);save()
        for m,(nr,na,shift) in enumerate(o['two_mirror_material_held']):
            ts=np.linspace(lo,hi,nr);u=(np.arange(na)+shift)*2*np.pi/na
            tt,uu=np.meshgrid(ts,u,indexing='ij');fields=[];checks=[]
            for tr,ur in zip(tt,uu):
                F,read=mat.evaluate(world,tr,ur);fields.append(F);checks.append(read)
            Fm=np.stack(fields,axis=1);score,_=old.table(Fm,tt.ravel(),uu.ravel(),r,na)
            score.update(minimum_material_jacobian=min(q['minimum_material_jacobian'] for q in checks),minimum_phi_u=min(q['minimum_phi_u'] for q in checks))
            source=left(tt[0],uu[0]);td=G.const(tt[-1]);td[1,0]=1.;ud=G.const(uu[-1]);ud[0,1]=1.;b=Q.raw(td,ud)
            right=np.stack([b[0,0],b[1,0],b[0,1],2*b[2,0],b[1,1],2*b[0,2]])
            score.update(first_join_six=np.max(abs(Fm[:,0]-source),axis=(1,2)).tolist(),last_join_six=np.max(abs(Fm[:,-1]-right),axis=(1,2)).tolist())
            d['materials'].append(score);d['files'].append(file('wide-two-mirror-material-%d.npz'%m,t=ts,u=u,six=Fm));save()
        d.update(status='complete',scope='All six derivatives of every read come from the same explicit nonconvex graph. Only the two mirror lengths are equalized. The signed contacts, principal curvatures, registered shortest-chain comparisons, original material metrics, and orientation checks are finite measurements. The active six-jet trust bounds the combined linear step at work stations. End lengths use quadrature on the two fixed open donor strips.');save()
    except BaseException as ex:d.update(status='partial',error=repr(ex),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
