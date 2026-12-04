"""Recover the six real rotated-polar pairs and build complete, independently measurable physical annuli."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r938_smooth_the_rotated_real_mirror_curves_and_recover_their_common_length_inside_a_world_radius_and_support_budget as arcs
import r938_extend_two_smooth_curvature_mirrors_to_the_whole_quarter_rotated_nonround_polar_annulus as full
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as g

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);dest=Path(sys.argv[3]);dest.mkdir(exist_ok=True);o=cfg['operator']
    start=time.perf_counter_ns();doc=dict(status='entered',pairs=[],surfaces=[])
    def jsonvalue(x):
        if isinstance(x,np.generic):return x.item()
        raise ValueError(type(x).__name__)
    def fp(name,**kw):
        p=dest/name;np.savez_compressed(p,**kw)
        return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
    def emit(tok,vals):print('SMOOTH_ROTATED_LARGER_BRIDGE',tok,json.dumps(vals,default=jsonvalue,allow_nan=False),flush=True)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;p=dest/'next.json'
        p.write_text(json.dumps(doc,default=jsonvalue,allow_nan=False)+'\n');p.replace(dest/'summary.json')
    save()
    try:
        with np.load(inp/o['restart']) as f:
            native,wu=f['native_six_physical_jets'],f['u'];indep,cu=f['registered_six_physical_jets'],f['registered_u']
            P0,v0,a0,_=f['metric'];K0=-a0/P0
        left=g.Edge(wu,native);lrows=arcs.ports(left)
        hardL=[[],[]]
        for k in o['cloud_stations']:
            with np.load(inp/f'larger-shoulder-16384-station-{k:03}.npz') as f:
                for j,(n,sg) in enumerate(((0,1),(3,-1))):hardL[j].append(sg*f['frame'][n,::o['cloud_stride']])
        hardL=[np.vstack(v) for v in hardL];h=.47;S=.94;u0=np.arange(o['cap_native'])*2*np.pi/o['cap_native'];pool=[]
        for j,rec in enumerate(cfg['accepted_pair_files']):
            cut=rec['cut'];H=rec['height'];data=json.loads((inp/rec['file']).read_text())
            cap=full.rotated_cap(S,h,H,cut,u0);right=g.Edge(u0,cap)
            rr=arcs.ports(right);r,curves=arcs.solve_pair(lrows,rr,data,o)
            r.update(index=j,cut=cut,H=H,source_sha256=rec['sha256'],left=lrows.tolist(),right=rr.tolist())
            if curves:
                # Recovered centerline, both tangent and both physical accelerations at the seams.
                err=[]
                for i,f in enumerate(curves):
                    X,T,A=f.six(np.array([0.,f.L]));ref=np.stack((lrows[i],rr[i]))
                    err.append([float(abs(X-ref[:,:2]).max()),float(abs(T-arcs.tangent(ref[:,2])).max()),
                            float(abs(A-ref[:,3,None]*arcs.normal(ref[:,2])).max())])
                r['endpoint_errors']=err
                small=[]
                for i,f in enumerate(curves):
                    s=np.unique(np.r_[np.linspace(0,f.L,251),f.time]);X,T,A=f.six(s)
                    small.append(fp('smooth-rotated-mirror-%02d-%d.npz'%(j,i),s=s,X=X,T=T,Xss=A,start=f.origin,pieces=[p.serial() for p in f.pieces]))
                r['objects']=small
                ranking=max(max(q['max_norm']-o['roof'],o['support']-q['min_support'],.08-q['min_radius']) for q in r['fine'])
                pool.append((ranking,j,curves,cap,right,cut,H,r['expected_length']))
            doc['pairs'].append(r);save()
            emit('pair',{k:v for k,v in r.items() if k not in ('recipes','coarse','left','right')})
        if not pool:
            doc['status']='complete-no-smooth-pair';save();return
        order=sorted(pool,key=lambda q:q[0]);selected=[order[0]]
        if len(order)>1:
            # Include the genuinely rotated counterpart of the physically obstructed cut when attained.
            add=next((a for a in order[1:] if abs(a[5]-.69)<.0001),order[1])
            selected.append(add)
        def grid(curves,spec):
            nr,nu,offset,stage=spec
            rad=np.unique(np.r_[np.linspace(0,1,nr),*[c.time/c.L for c in curves]])
            if stage:rad=np.unique(np.r_[rad,(rad[1:]+rad[:-1])/2])
            ang=np.unique(np.r_[np.arange(4)*np.pi/2,2*np.pi*(np.arange(nu)+offset)/nu]);return rad,ang
        def read(body,curves,spec,keep):
            x,u=grid(curves,spec);records=[];data=[];maxes=['curvature','gram','max_norm'];mins=['min_radius','physical_min_area','min_height_derivative','support','least_label_jacobian','least_density_control']
            for k in range(0,len(x),12):
                info,fields=body.read(x[k:k+12],u);records.append(info)
                if not all(np.isfinite([info[n] for n in maxes+mins])):raise FloatingPointError('The whole world has a nonfinite measured quantity')
                if keep:data.append(fields)
            best={k:max(f[k] for f in records) for k in maxes};best.update({k:min(f[k] for f in records) for k in mins})
            for k in ('curvature','gram'):best[k+'_site']=max(records,key=lambda y:y[k])[k+'_site']
            best['eigenvalue_range']=[min(q['eigenvalue_range'][0] for q in records),max(q['eigenvalue_range'][1] for q in records)]
            if not keep:return best,None
            return best,(x,u,np.concatenate([d[0] for d in data],axis=1),np.concatenate([d[1] for d in data],axis=1),
                            np.concatenate([d[2] for d in data]),np.concatenate([d[3] for d in data]),np.concatenate([d[4] for d in data]))
        def ball(X,N,H,cut):
            b,v=np.meshgrid(cut*np.linspace(.035,1.,19),2*np.pi*(np.arange(239)+.283)/239,indexing='ij')
            cap=full.rotated_cap(S,h,H,b.ravel(),v.ravel());capN=np.cross(cap[2],cap[1]);capN/=np.linalg.norm(capN,axis=1)[:,None]
            Y=np.vstack((X,hardL[0],cap[0],[[0.,0.,H]]));norm=np.vstack((N,hardL[1],capN,[[0.,0.,1.]]))
            flip=np.array([1,1,-1]);Y=np.vstack((Y,Y*flip));norm=np.vstack((norm,norm*flip))
            tr=cKDTree(Y);ans=[]
            for sign in (-1,1):
                d,ii=tr.query(Y+sign*o['support']*norm,k=8);delta=Y[ii]-Y[:,None]
                e=np.where(np.linalg.norm(delta,axis=2)>1e-6,o['support']-d,-np.inf);site=np.unravel_index(e.argmax(),e.shape)
                ans.append(dict(penetration=float(e[site]),source=int(site[0]),target=int(ii[site])))
            return ans
        candidate=[]
        for _,i,curves,cap,right,cut,H,L in selected:
            for j,(width,w,e) in enumerate(o['worlds']):
                body=full.Atlas(left,right,curves,width,w,bool(e),L,P0,v0,K0,S*np.sin(cut),-np.cos(cut),1/S**2)
                row=dict(pair=i,design=j,width=width,weight=w,ellipse=bool(e));doc['surfaces'].append(row)
                try:
                    with np.errstate(over='raise',invalid='raise',divide='raise'):
                        report,_=read(body,curves,o['work'],False)
                    row['work']=report
                    merit=max(o['support']*report['curvature']-1,report['gram'],o['support']-report['support'],report['max_norm']-o['roof'])
                    if report['least_label_jacobian']>0 and report['min_height_derivative']>0:candidate.append((merit,body,curves,cap,cut,H,row))
                except (FloatingPointError,np.linalg.LinAlgError,ValueError) as exc:row['error']=repr(exc)
                emit('surface',row);save()
        if not candidate:
            doc.update(status='complete-no-ordered-whole-field');save();return
        _,body,curves,cap,cut,H,row=min(candidate,key=lambda k:k[0]);doc['selected']=dict(pair=row['pair'],design=row['design'],finals=[])
        def edge(t,u):
            a=g.Jet(np.full_like(u,t),1.,0.);b=g.Jet(u,0.,1.);s,phi,_=body.material_chart(a,b)
            W=body.radial_graph(g.Jet(s.a[0],1.,0.),g.Jet(phi.a[0],0.,1.));return full.forms.pull(W,s.a,phi.a)/np.array([1.,body.L,1.,body.L**2,body.L,1.])[:,None,None]
        err={k:np.max(abs(edge(s,u)-v),axis=(1,2)).tolist() for k,s,u,v in [('native',0.,wu,native),('independent',0.,cu,indep),('cap',1.,u0,cap)]}
        doc['selected']['seams']=err;emit('seams',err);save()
        for j,spec in enumerate(o['checks']):
            m,d=read(body,curves,spec,True);x,u,W,Z,N,kap,ev=d
            m['ordered_balls']=ball(W[0],N,H,cut)
            m['object']=fp(f'complete-quarter-rotated-nonround-annulus-{j}.npz',x=x,u=u,physical_six=W,registered_six=Z,N=N,curvatures=kap,gram=ev,logP=body.clock.c,L=body.L,
                curve_0=[b.serial() for b in curves[0].pieces],curve_1=[b.serial() for b in curves[1].pieces],curve_origins=[b.origin for b in curves],widths=body.widths,weight=body.weight,ellipse=body.ellipse,cut=cut,H=H,S=S,h=h)
            doc['selected']['finals'].append(m);emit('final',m);save()
        doc.update(status='complete');save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),details=traceback.format_exc());save();raise

if __name__=='__main__':main()
