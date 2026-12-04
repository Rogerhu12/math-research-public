"""Construct full wide annuli from their true physical ends without the active lower support maximum."""
import argparse,hashlib,json,time,traceback
from pathlib import Path
import numpy as np
import r938_choose_an_actual_elliptic_wide_disk_and_carry_two_saved_nonconvex_world_layouts_to_its_whole_registered_rim as last
import r938_construct_nonconvex_wide_meridians_at_one_common_physical_length_from_the_two_true_hard_graphs as G
import r938_register_one_equal_length_wide_radial_graph_through_both_complete_physical_donor_charts as mat
from r938_change_the_anisotropy_and_axis_of_the_actual_nonround_wide_polar_disk_and_transport_its_whole_spatial_annulus import actual_disk,geometry
parent=last.parent;old=parent.old;paid=parent.paid;geom=parent.geom;shape=parent.shape
from numpy.polynomial.legendre import leggauss

def ring(phi):return np.arange(phi)*2*np.pi/phi

def table(f,x,u,r,n=0):
    X=f.reshape(6,-1,3);N,_,det,k,_=geometry(X)
    return dict(peak=float(abs(k).max()),minimum_area=float(det.min()),origin_radius=float(np.linalg.norm(X[0],axis=1).max()),
        location=[float(x[np.unravel_index(abs(k).argmax(),k.shape)[0]]),float(u[np.unravel_index(abs(k).argmax(),k.shape)[0]])],
        local=paid.old.stats(X,x,u,r,n)),N

def make(ports,bumps,row,o):
    P,Q,edges,_,_=ports[row['port']]
    return G.World(P,Q,bumps[row['bump']],row['sign']<0,row['length'],o['section_order'],edges,row['end_width'])

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    d=dict(status='reading true physical rims',proposals=[],worlds=[],old_LPs=0,old_support_fits=0,old_cap_transports=0)
    def save():
        d['inner_ns']=time.perf_counter_ns()-start
        geom.write_json(out/'summary.json',d)
    def load(g,k):
        i=cfg[g][k];p=a.input/g/i['name'];b=p.read_bytes()
        assert len(b)==i['bytes'] and hashlib.sha256(b).hexdigest()==i['sha256']
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def file(name,**arrays):
        p=out/name;np.savez_compressed(p,**arrays);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        prev=load('anisotropic','summary');assert prev['status']=='complete' and prev['convex_mirror_capacity'][0]['mirrors'][1]['separated']
        D=load('port','selected');ignored,hard=parent.physical.setup(o,load('prior','physical'),load('prior','coordinates'),D,load('left','field'),load('left','summary'),load('disk','state'))
        left=hard[0].hard;cc=load('shape','rim');S,H,cut,L=[float(cc[k]) for k in ('S','H','cut')]+[o['material_length']]
        r=o['design_reach'];lo=o['true_material_strips'];hi=1-lo;ports=[];ends=[];source=[];fixed=[]
        p0=G.Port(left,lo);gn,gw=leggauss(o['hard_collar_order']);ds=lo*(gn+1)/2;dw=lo*gw/2
        left_edges=[(G.Port(left,v),w) for v,w in zip(ds,dw)]
        ox=np.linspace(0,cut,41);oldring=np.stack([cc['rim'][0],parent.pose.sphere_co(H,S,np.array([cut]),modes=cc['rim'].shape[2])[0]])
        # Only the unchanged lower part of this old cloud is retained. The
        # independent analytic cap below supplies all current positive-disk points.
        Xn,Nn=geom.cloud(dict(rim=oldring,arc=S*ox,disk_nodes=parent.pose.sphere_co(H,S,ox,False),height=H),o['hard_angles'])
        low=Xn[:,2]<.325
        ns=o['physical_work_angles'];phis=2*np.pi*(np.arange(ns)+.279)/ns
        qx=np.unique(np.r_[np.linspace(0,1,o['physical_work_rows']),.019,.042,.095,.18,.27,.735,.867,.95,.984])
        for h,axis in o['radial_graph_poles']:
            cap=(S,H,cut,h,int(axis),L);q0=G.Port(None,hi,cap)
            edges=left_edges+[(G.Port(None,1-v,cap),w) for v,w in zip(ds,dw)]
            ports.append((p0,q0,edges,h,int(axis)))
            up,N=actual_disk(S,H,h,int(axis),*np.meshgrid(ox,ring(o['hard_angles']),indexing='ij'))
            fixed.append((np.vstack((Xn[low],up.reshape(-1,3))),np.vstack((Nn[low],N.reshape(-1,3)))))
            le,ri,need=last.registered_points(left,H,S,cut,h,int(axis),o['root_graph_angles'],.193,o)
            ends.append((le,ri,need))
        bumps=[G.Bump(v[0],v[1]) for v in o['controlled_accelerations']]
        scalar=lambda p:{k:v for k,v in p.items() if k!='speed'}
        for ip,(P,Q,edge,h,axis) in enumerate(ports):
            for width in o['rim_curvature_windows']:
                plain=G.World(P,Q,bumps[0],False,None,o['section_order'],edge,width);z=plain.data(phis)
                baseline=float(max(z['start']));required=ends[ip][2][0]
                goal=max(baseline,required)+o['length_reserve']
                d.setdefault('hard_read',[]).append(dict(input=ip,window=width,base_min=float(min(z['start'])),base_max=baseline,hard_required=required,
                    length=goal,low=scalar(z['first']),high=scalar(z['second']),vertical_gap=float(min(z['D'][0]))));save()
                for i,b in enumerate(bumps):
                    for sign in (1,-1):
                        rec=dict(port=ip,bump=i,sign=sign,end_width=width,length=goal);d['proposals'].append(rec)
                        world=make(ports,bumps,rec,o)
                        try:
                            F,R=world.evaluate(qx,phis);jj,uu=np.meshgrid(qx,phis,indexing='ij');s,N=table(F,jj.ravel(),uu.ravel(),r)
                            if R.min()<=0:raise ValueError('Nonpositive interior radius')
                            src,dst,need=ends[ip];chains=last.chain(np.vstack((src,F[0,2:-2:2,::2].reshape(-1,3),dst)),o['root_graph_angles'],need,H/5)
                            v=world.data(phis);rec.update(status='measured',curvature=s['peak'],radius=max(H,s['origin_radius']),minimum_radial=float(R.min()),short=chains[0],
                                root_slope=float(min(v['root_slope'])),max_length_residual=float(max(abs(v['work_lengths']-goal))),
                                score=float(chains[0]['ratio']-o['shape_curvature_weight']*max(0.,s['peak']*r-1)-o['shape_size_weight']*max(0.,s['origin_radius']-5*r)))
                        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:rec.update(status='failed',reason=repr(ex))
                save()
        good=[t for t in d['proposals'] if t['status']=='measured']
        if not good:
            d.update(status='all proposed physical graphs failed their domains');save();return
        priority=[max(good,key=lambda t:t['score']),max(good,key=lambda t:t['short']['ratio']),min(good,key=lambda t:t['curvature'])]
        chosen=[]
        for t in priority+sorted(good,key=lambda t:t['score'],reverse=True):
            if t not in chosen:chosen.append(t)
            if len(chosen)==o['graphs_to_restore']:break
        for j,pick in enumerate(chosen):
            ip=pick['port'];P,Q,edge,h,axis=ports[ip];world=make(ports,bumps,pick,o)
            result=dict(proposal=pick,physical=[],materials=[],files=[]);d['worlds'].append(result);save()
            fparts=[]
            try:
                for m,(nx,nu,shift) in enumerate(o['radial_graph_held']):
                    phi=2*np.pi*(np.arange(nu)+shift)/nu
                    x=np.unique(np.r_[np.linspace(0,1,nx),world.B.knots,world.end_width,1-world.end_width]);F,R=world.evaluate(x,phi);xx,uu=np.meshgrid(x,phi,indexing='ij')
                    score,N=table(F,xx.ravel(),uu.ravel(),r,nu)
                    vals=mat.lengths(world,phi,o['held_meridian_order'])
                    score.update(independent_length_range=[float(min(vals)),float(max(vals))],minimum_radius=float(R.min()),root_slope=float(min(world.data(phi)['root_slope'])))
                    result['physical'].append(score);fparts.append(F.reshape(6,-1,3))
                    result['files'].append(file('wide-common-length-graph-%d-physical-%d.npz'%(j,m),x=x,phi=phi,six=F,meridian_length=vals))
                n=o['registered_chain_held'];loX,hiX,need=last.registered_points(left,H,S,cut,h,axis,n,.171,o)
                result['held_chain']=last.chain(np.vstack((loX,F[0,1:-1:2,::2].reshape(-1,3),hiX)),n,need,H/5)
                axes=np.array([0.,np.pi/2]);result['physical_mirror_lengths']=mat.lengths(world,axes,o['held_meridian_order']).tolist()
                whole=np.concatenate(fparts,axis=1);N,_,_,_,_=geometry(whole)
                result['balls']=paid.old.paid.probe.test_contacts(whole[0],N,fixed[ip],[r,H/5])
                result['status']='physical complete';save()
                for m,(nr,na,shift) in enumerate(o['radial_material_held']):
                    ts=np.linspace(lo,hi,nr);u=(np.arange(na)+shift)*2*np.pi/na
                    tt,uu=np.meshgrid(ts,u,indexing='ij');fields=[];checks=[]
                    for trow,ur in zip(tt,uu):
                        g,read=mat.evaluate(world,trow,ur);fields.append(g);checks.append(read)
                    Fm=np.stack(fields,axis=1);score,N=table(Fm,tt.ravel(),uu.ravel(),r,na)
                    score.update(minimum_material_jacobian=min(z['minimum_material_jacobian'] for z in checks),minimum_angular_rate=min(z['minimum_phi_u'] for z in checks))
                    src0=left(tt[0],uu[0])
                    td=G.const(tt[-1]);td[1,0]=1.;ud=G.const(uu[-1]);ud[0,1]=1.;source=Q.raw(td,ud)
                    src1=np.stack([source[0,0],source[1,0],source[0,1],2*source[2,0],source[1,1],2*source[0,2]])
                    score.update(first_join_six=np.max(abs(Fm[:,0]-src0),axis=(1,2)).tolist(),last_join_six=np.max(abs(Fm[:,-1]-src1),axis=(1,2)).tolist())
                    result['materials'].append(score);result['files'].append(file('wide-common-length-graph-%d-material-%d.npz'%(j,m),t=ts,u=u,six=Fm));save()
                result['status']='complete'
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as ex:result.update(issue=repr(ex),trace=traceback.format_exc())
            save()
        d.update(status='complete',scope='All physical graphs are independent of the old lower support maximum. Both true retained donor strips enter the length target. The equal length all-angle section condition concerns fixed physical azimuths; original material angles generally drift between the two ends. The material map reconstructs the complete two-jet at each donor cut. Only sampled metrics, curvatures, radii, balls, chain comparisons and derivative signs were measured. No common rotational metric or uniform normal tube is inferred.');save()
    except BaseException as exc:d.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise

if __name__=='__main__':main()
