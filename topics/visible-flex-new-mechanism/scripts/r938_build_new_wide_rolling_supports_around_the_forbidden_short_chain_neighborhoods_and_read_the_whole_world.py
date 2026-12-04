"""Build a different whole physical image from the quantitatively excluded neighborhoods of the wide rim problem."""
import argparse,copy,hashlib,json,time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r938_insert_rolling_centers_to_clear_certified_spatial_chain_obstacles_in_the_supported_wide_world as model
import r938_bound_registered_distances_of_any_thick_world_through_finitely_many_spatial_neighborhoods as cert
import r938_measure_the_complete_wide_surface_with_two_open_rims_in_true_transverse_spatial_coordinates as physical
import r938_restore_two_open_wide_donor_collars_through_the_same_tangent_plane_on_the_selected_canal as charts

geom=physical.geom;old=physical.prev

def switch(x,lo,hi):
    t=np.clip((x-lo)/(hi-lo),0,1);w=t**3*(10-15*t+6*t*t);active=(x>lo)&(x<hi)
    return w,30*t**2*(1-t)**2*active/(hi-lo),60*t*(1-t)*(1-2*t)*active/(hi-lo)**2

def copy_world(parent,centers,width):
    world=copy.copy(parent);second=copy.copy(parent.world);first=copy.copy(second.world)
    first.world=model.Extended(first.world,centers,width);second.world=first;world.world=second
    return world

def an_image(original,altered,x,u,f,lo,hi):
    out=f.copy();hit=(x>lo)&(x<1-lo)
    if not hit.any():return out
    t=x[hit];a=u[hit];wk=np.minimum(t,1-t);w,v,h=switch(wk,lo,hi)
    v*=np.where(t<.5,1.,-1.)
    g=altered.geometry(t,a)[2]
    out[:,hit]=charts.mix(out[:,hit],g,w,v,h)
    return out

def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='restoring independent surfaces and certified chains',worlds=[],new_center_selections=0,new_complete_worlds=0,old_surface_variations=0,old_chain_networks_repeated=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;geom.write_json(out/'summary.json',doc)
    def load(group,key):
        pin=cfg[group][key];p=a.input/group/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('Input identity changed')
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def npz(name,**kw):
        f=out/name;np.savez_compressed(f,**kw);b=f.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        orig=load('compact','summary');C=load('prior','physical');D=load('port','selected');chain=load('chain','summary')
        if orig['selected']!=2 or chain['registered_grid']!=128 or chain['states'][0]['input']!=cfg['compact']['held']:raise ValueError('Unknown original physical shape')
        body,rims=physical.setup(o,C,load('prior','coordinates'),D,load('left','field'),load('left','summary'),load('disk','state'))
        state=[load('compact',v) for v in ('work','held')];section=[load('compact',v) for v in ('lower','upper')]
        r=o['auxiliary_radius'];design=o['design_reach'];lo,hi=o['support_material_cut']
        hard=geom.cloud(D,o['hard_angles']);P0=list([hard[0]]);N0=list([hard[1]])
        kfixed=orig['joins'][2]['curvature_peak'];Rfixed=0.
        for z in section:
            pos,n,ks,*_=old.measures(z['six']);P0.append(pos);N0.append(n);Rfixed=max(Rfixed,float(max(model.norm(pos))))
        # Recover the original physical witness positions, including the old canal sites outside the two replaced transverse strips.
        wr=load('prior','witness');xw,uw=old.old_labels(body,wr['rows']);wi=[]
        for side,port in enumerate(rims):
            ids=np.flatnonzero(wr['rows'][:,0]==side);tmp=np.zeros((6,len(ids),3));tmp[0]=wr['X'][ids]
            yy,qq=port.project(tmp,wr['rows'][ids,3]);ids=ids[port.sign*yy[0]>=orig['joins'][2]['outer_extent']]
            movable=(xw[ids]>lo)&(xw[ids]<1-lo);wi.extend(ids[movable].tolist());st=ids[~movable]
            P0.append(wr['X'][st]);N0.append(wr['N'][st])
        wi=np.array(wi,dtype=int);point=np.concatenate(P0);normal=np.concatenate(N0)
        wbase=body.geometry(xw[wi],uw[wi])[2] if len(wi) else None
        cond=[]
        for slot in cfg['chain']:
            if not slot.startswith('witness_'):continue
            src=load('chain',slot);record=src['registered_bounds'];rec=dict(src,delta=float(Q(record['certified_displacement'])),name=cfg['chain'][slot]['name'],offset=record['offset'])
            cond.append(rec)
        N,rhs,_=model.safe_region(D['rim'],o['center_constraint_angles'],o['hard_center_slack'],r)
        allowed=o['origin_budget']-r-o['support_rounding_reserve']
        ranked,rows=model.rank_chains(cond,N,rhs,allowed,r,o['center_clearance_extra'])
        doc.update(support_candidates=rows,old_control=cfg['prior']['physical'],parent_shape=cfg['compact']['held'],
            strict_chain_source=cfg['chain']['summary'],maximum_contracted_center_norm=allowed,number_with_full_center_room=len(ranked),fixed_spatial_floor=kfixed)
        doc['new_center_selections']=sum(s['number_of_options'] for s in rows);save()
        if not rows:raise ValueError('No finite contracted center exists')
        order=sorted(rows,key=lambda x:(x['offset']!=0,-x['best']['delta'],-x['best']['reserve']))
        base=order[0]['best'];seen=set();aug=[]
        for z in order[1:]:
            y=z['best']
            if min(model.norm(np.array(y['center'])-np.array(t['center'])) for t in [base]+aug)<.045:continue
            aug.append(y)
            if len(aug)>=o['extra_centers']:break
        catalog=[('strongest same-label hole',[base]),('simultaneous spatial holes',[base]+aug)]
        # An outward displacement past a hole is a stronger design goal than just erasing that center.
        p0=np.array(base['point'])
        q0=np.r_[abs(p0[:2]),p0[2]];y0=np.array(base['center'])
        shifted=q0+o['deeper_center']*(q0-y0)/max(model.norm(q0-y0),1e-12)
        farther,rep=model.make_center(shifted,N,rhs,allowed)
        if farther is not None and model.norm(farther-y0)>.005:
            catalog.append(('extended reach toward the short longitude',[dict(base,center=farther.tolist())]+aug))
        U=chain['registered_grid'];ofs=[v['offset'] for v in chain['hard_bounds']];rate=float(Q(chain['necessary_radius']))
        theta=2*np.pi*np.arange(U)/U
        ends=np.concatenate([physical.paid.S.sample(z,theta)[0] for z in D['rim']]);best=None
        for name,spec in catalog:
            centers=np.array([s['center'] for s in spec]);key=tuple(np.rint(centers.ravel()*1e8).astype(int))
            if key in seen:continue
            seen.add(key);rec=dict(name=name,centers=centers.tolist(),status='reading physical surface')
            doc['worlds'].append(rec);save()
            try:
                W=copy_world(body,centers,o['new_support_width']);X=[];nn=[];fields=[];reports=[];pk=kfixed;R=Rfixed
                for z in state:
                    xx,uu=np.meshgrid(z['fraction'],z['u'],indexing='ij');x,u=xx.ravel(),uu.ravel();f=z['six'].reshape(6,-1,3)
                    v=an_image(body,W,x,u,f,lo,hi);g=old.stats(v,x,u,design,len(z['u']));reports.append(g)
                    pos,n,*_=old.measures(v);X.append(pos);nn.append(n);pk=max(pk,g['peak_curvature']);R=max(R,g['maximum_radius'])
                    fields.append(v.reshape(z['six'].shape))
                if len(wi):
                    v=an_image(body,W,xw[wi],uw[wi],wbase,lo,hi);pos,n,kk,*_=old.measures(v);X.append(pos);nn.append(n);pk=max(pk,float(max(kk)));R=max(R,float(max(model.norm(pos))))
                # Additional actual material rings resolve both cutoff edges and the support changes at displaced azimuths.
                t=np.unique(np.r_[np.linspace(lo,hi,9),np.linspace(hi,1-hi,43),1-np.linspace(lo,hi,9)])
                u=2*np.pi*(np.arange(o['new_dense_angles'])+.394)/o['new_dense_angles']
                xx,uu=np.meshgrid(t,u,indexing='ij');x=xx.ravel();u=uu.ravel()
                f=body.geometry(x,u)[2];v=an_image(body,W,x,u,f,lo,hi);g=old.stats(v,x,u,design,len(uu[0]));rec['independent_surface']=g
                pos,n,*_=old.measures(v);X.append(pos);nn.append(n);pk=max(pk,g['peak_curvature']);R=max(R,g['maximum_radius'])
                X=np.concatenate(X);nn=np.concatenate(nn);balls=old.paid.probe.test_contacts(X,nn,(point,normal),[design,r])
                rec.update(status='read',layouts=reports,curvature=pk,radius=R,flow=geom.flow(X,nn,design),balls=balls)
                cloud=cKDTree(np.r_[X,point,np.r_[X,point]*np.array([1.,1.,-1.])]);holes=[]
                for src in cond:
                    pp=np.array([[float.fromhex(v0) for v0 in d['center_dyadic']] for d in src['chain'] if 'center_dyadic' in d])
                    ds=cloud.query(pp,k=1)[0];holes.append(dict(witness=src['name'],required=src['delta'],largest_measured_distance=float(max(ds))))
                rec['previous_holes']=holes
                z=state[1];F=fields[1][0];xx=z['fraction'];ids=np.unique([np.argmin(abs(xx-t0)) for t0 in np.linspace(.025,.975,39)])
                nodes=[[int(i),int(j)] for i in ids for j in range(0,F.shape[1],2)]
                network=cert.Network(np.vstack((ends,np.array([F[i,j] for i,j in nodes]))),nodes,U,rate,.5,2)
                chains=network.read(0.,ofs);rat=[]
                for j,g in enumerate(chains):
                    L=float(Q(chain['hard_bounds'][j]['bound']));up=g['upper'];rat.append((L*L-up*up)/(L*L+up*up))
                rec['new_short_chain_lengths']=[dict(offset=q['offset'],phase=q['phase'],upper=q['upper'],edges=len(q['chain'])-1,signed_metric_error=e) for q,e in zip(chains,rat)]
                rec['original_open_material_width']=lo;rec['boundary_six_change']=[np.max(abs(v[:,[0,-1]]-z['six'][:,[0,-1]]),axis=(1,2,3)).tolist() for v,z in zip(fields,state)]
                score=(max(pk*design-1,R/o['origin_budget']-1,0.)+max(0,max(z['penetration'] for z in balls[0]['ordered']))/design)*4+max(rat)
                rec['score']=float(score);doc['new_complete_worlds']+=1
                if best is None or score<best:
                    best=score;doc['selected']=len(doc['worlds'])-1;doc['controls']=npz('wide-inserted-rolling-centers.npz',centers=centers,width=o['new_support_width'],cut=[lo,hi])
                    doc['fields']=[npz('wide-inserted-support-material-'+str(j)+'.npz',fraction=z['fraction'],u=z['u'],six=f) for j,(z,f) in enumerate(zip(state,fields))]
            except (ValueError,FloatingPointError,np.linalg.LinAlgError) as e:rec.update(status='failure',error=repr(e))
            save()
        doc['status']='complete'
        doc['scope']='The previous exact spatial-chain obstructions are fixed constraints on the given endpoint registration. The newly compared complete surfaces use one Cartesian support construction and the same two literal open donor positions. Contracted support halfspaces, hole clearances, the new short chains, all curvature and normal-ball residuals in this file are independent finite diagnostics. Interior containment by a new ideal rolling sphere applies to the pure enlarged convex support; the cutoff and physical open rims are separately measured.'
        save()
    except BaseException as e:doc.update(status='failure',error=repr(e));save();raise
if __name__=='__main__':main()
