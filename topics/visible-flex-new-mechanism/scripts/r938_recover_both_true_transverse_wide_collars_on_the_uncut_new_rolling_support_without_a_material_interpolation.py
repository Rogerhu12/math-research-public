"""Attach the two original physical donor charts directly to the new rolling supports, with no material cutoff."""
import argparse,hashlib,time,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
import r938_build_new_wide_rolling_supports_around_the_forbidden_short_chain_neighborhoods_and_read_the_whole_world as prior
import r938_enclose_the_inactivity_of_inserted_rolling_centers_over_the_two_full_registered_wide_rims as proof
import r938_return_the_squared_transverse_distance_and_the_physical_wide_rim_slope_by_separate_moments as compact

physical=prior.physical;old=prior.old;geom=prior.geom;model=prior.model

def physical_read(g,y,u):
    return np.concatenate([g.graph(y[i:i+48],u[i:i+48]) for i in range(0,len(y),48)],axis=1)

def main():
    p=argparse.ArgumentParser()
    for k in ('config','input','out'):p.add_argument('--'+k,type=Path,required=True)
    a=p.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['operator'];out=a.out;out.mkdir(exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='restoring two actual center families',planes=[],worlds=[],old_center_projections=0,old_material_cutoffs=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;geom.write_json(out/'summary.json',doc)
    def read(g,k):
        pin=cfg[g][k];p=a.input/g/pin['name'];b=p.read_bytes()
        if len(b)!=pin['bytes'] or hashlib.sha256(b).hexdigest()!=pin['sha256']:raise ValueError('Saved member changed')
        if p.suffix=='.json':return json.loads(b)
        with np.load(p,allow_pickle=False) as z:return {k:z[k] for k in z.files}
    def field(name,**v):
        p=out/name;np.savez_compressed(p,**v);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    save()
    try:
        D=read('port','selected');C=read('prior','physical');oc=read('compact','summary')
        fixed=read('inserted','summary');cc=read('inserted','controls')
        if fixed['controls']!=cfg['inserted']['controls'] or fixed['new_complete_worlds']!=2 or fixed['new_center_selections']!=26:raise ValueError('Wrong preceding candidate family')
        centers=cc['centers'];B0,original=physical.setup(o,C,read('prior','coordinates'),D,read('left','field'),read('left','summary'),read('disk','state'))
        st=[read('compact',k) for k in ('work','held')];wit=read('prior','witness');h=oc['joins'][oc['selected']]
        hard=geom.cloud(D,o['hard_angles']);r=o['design_reach'];width=float(cc['width']);gamma=Q.from_float(float(B0.r))
        for i,co in enumerate(D['rim']):
            d=proof.certify(co,centers,gamma,Q.from_float(width),o['whole_plane_cells']);doc['planes'].append(d);save()
        lower=read('chain','summary');rate=float(Q(lower['necessary_radius']));n=lower['registered_grid'];ofs=[a0['offset'] for a0 in lower['hard_bounds']]
        theta=2*np.pi*np.arange(n)/n;ends=np.concatenate([physical.paid.S.sample(z,theta)[0] for z in D['rim']])
        best=None
        for recipe in o['uncut_support_recipes']:
            ns,fac=recipe;use=centers[:ns];sw=width*fac
            W=prior.copy_world(B0,use,sw);raw=W.world.world.world
            rims=[physical.F.PhysicalRim(t.hard,raw,t.side,t.L,t.extent) for t in original]
            arcs=[compact.MomentReturn(p,h['core'],h['outer_extent']) for p in rims]
            rec=dict(center_orbits=ns,width=sw,status='reading new uncut support',physical=[],material=[]);doc['worlds'].append(rec);save()
            X=[];N=[];peak=0.;R=0.;mats=[];sections=[]
            def record(f,t,u,ng=0):
                nonlocal peak,R
                g=old.stats(f,t,u,r,ng);P,V,k,*_=old.measures(f);X.append(P);N.append(V)
                peak=max(peak,g['peak_curvature']);R=max(R,g['maximum_radius']);return g
            def material(t,u):
                f=W.geometry(t,u)[2]
                for side,p in enumerate(rims):
                    ids=np.flatnonzero(p.sign*(t-side)<o['material_chart_extent'])
                    for j in range(0,len(ids),48):
                        ii=ids[j:j+48];f[:,ii]=arcs[side].registered(t[ii],u[ii],f[:,ii])
                return f
            try:
                # Read the entire raw support before relying on any chart inversion.
                t0=np.unique(np.r_[np.linspace(0,1,51),.001,.006,.012,.024,.06,.09,.19,.81,.91,.94,.976,.988,.994,.999])
                u0=2*np.pi*(np.arange(o['raw_support_angles'])+.337)/o['raw_support_angles']
                t,u=np.meshgrid(t0,u0,indexing='ij');f=raw.geometry(t.ravel(),u.ravel())[2]
                P,Nraw,Kraw,*_=old.measures(f);rec['raw_support']=old.stats(f,t.ravel(),u.ravel(),r,len(u0))
                # Only the central raw region belongs unmodified to the final assembly.
                central=(t.ravel()>=.20)&(t.ravel()<=.80)
                g=record(f[:,central],t.ravel()[central],u.ravel()[central]);rec['central_raw']=g;save()
                q=2*np.pi*(np.arange(o['uncut_probe_angles'])+.423)/o['uncut_probe_angles']
                for side,(p,arc) in enumerate(zip(rims,arcs)):
                    levels=np.unique(np.r_[h['core']*np.array(o['core_transverse_levels']),h['outer_extent']*np.array(o['outer_transverse_levels']),o['previous_peak_distances']])
                    yy,uu=np.meshgrid(p.sign*levels,q,indexing='ij');ys,us=yy.ravel(),uu.ravel()
                    f=physical_read(arc,ys,us);rec['physical'].append(record(f,ys,us));sections.append((ys,us,f));save()
                for z in st:
                    t,u=np.meshgrid(z['fraction'],z['u'],indexing='ij');t=t.ravel();u=u.ravel()
                    f=material(t,u);rec['material'].append(record(f,t,u,len(z['u'])));mats.append(f.reshape(z['six'].shape));save()
                # Independent line sets on the whole new position, including the two former material-cutoff peaks.
                t0=np.unique(np.r_[np.linspace(.04,.96,81),.12575,.135375,.87425,.864625])
                uu=2*np.pi*(np.arange(o['uncut_dense_angles'])+.38)/o['uncut_dense_angles'];t,u=np.meshgrid(t0,uu,indexing='ij')
                f=material(t.ravel(),u.ravel());rec['displaced']=record(f,t.ravel(),u.ravel(),len(uu));save()
                rec['overlap']=[]
                for side,(p,arc) in enumerate(zip(rims,arcs)):
                    s=side+p.sign*o['material_chart_extent'];x=np.full(len(q),s);oq=W.geometry(x,q)[2]
                    Y,ang=p.project(oq,q);switch=float(min(p.sign*Y[0]))
                    micro=h['core']*np.array([0.,.012,.025,.029,.038,.049,.054,.082,.16,.27,.58,1.08,1.7])
                    t,u=np.meshgrid(side+p.sign*micro/p.L,q,indexing='ij');t=t.ravel();u=u.ravel();f=material(t,u)
                    literal=np.max(abs(f[:,:2*len(q)]-p.hard(t[:2*len(q)],u[:2*len(q)])),axis=(1,2))
                    front=record(f,t,u);front.update(literal_six=literal.tolist(),signed_transverse_at_cut=switch);rec['overlap'].append(front)
                    if switch<=h['outer_extent']:raise ValueError('Material switch cuts the new transverse patch')
                # The old high-curvature canal rows are coordinates for a fresh read on the modified support.
                xr,ur=old.old_labels(W,wit['rows']);se=np.r_[np.arange(0,len(xr),o['tube_witness_stride']),np.argsort(np.max(abs(wit['rows'][:,-2:]),axis=1))[-140:]]
                se=np.unique(se);t=xr[se];u=ur[se];f=material(t,u);rec['revisited_coordinates']=record(f,t,u);save()
                pts=np.concatenate(X);normals=np.concatenate(N);balls=old.paid.probe.test_contacts(pts,normals,hard,[r,o['auxiliary_radius']])
                z=st[1];F=mats[1][0];xx=z['fraction'];ids=np.unique([np.argmin(abs(xx-v)) for v in np.linspace(.025,.975,39)])
                nodes=[[int(i),int(j)] for i in ids for j in range(0,F.shape[1],2)]
                net=prior.cert.Network(np.vstack((ends,np.array([F[i,j] for i,j in nodes]))),nodes,n,rate,.5,2)
                candidate=net.read(0.,ofs);gap=[]
                for j,g in enumerate(candidate):
                    L=float(Q(lower['hard_bounds'][j]['bound']));up=g['upper'];gap.append((L*L-up*up)/(L*L+up*up))
                rec.update(status='read',curvature=peak,origin_radius=R,balls=balls,flow=geom.flow(pts,normals,r),charts=[p.report for p in rims],
                    new_chain_upper=[s['upper'] for s in candidate],signed_metric_error=gap)
                loss=4*max(0.,peak*r-1,R/(5*r)-1)+4*max(0.,max(q['penetration'] for q in balls[0]['ordered']))/r+max(gap)
                rec['selection_score']=float(loss)
                if best is None or loss<best:
                    best=loss;doc['selected']=len(doc['worlds'])-1
                    doc['controls']=field('wide-uncut-rolling-support.npz',centers=use,width=sw,core=h['core'],extent=h['outer_extent'])
                    doc['fields']=[field('wide-uncut-rolling-material-'+str(j)+'.npz',fraction=z['fraction'],u=z['u'],six=f) for j,(z,f) in enumerate(zip(st,mats))]
                    doc['sections']=[field('wide-uncut-rolling-ring-'+str(j)+'.npz',y=y,q=q,six=f) for j,(y,q,f) in enumerate(sections)]
            except (ValueError,ArithmeticError,np.linalg.LinAlgError) as e:rec.update(status='unresolved',error=repr(e),charts=[p.report for p in rims])
            save()
        doc['status']='complete';doc['scope']='Each restored open chart now uses the actual new uncut support on its outer side and the original archived donor on a nonempty inner interval. Directed plane margins concern the exact primary Fourier fields and ideal contracted support centers. The separate physical and material reads refer to the complete implemented fields at the recorded sites. Numerical curvature and chain lengths are not continuum certificates.';save()
    except BaseException as e:doc.update(status='failure',error=repr(e));save();raise
if __name__=='__main__':main()
