"""Co-design the compact and expanded physical world with the induced first-frame metric and all recorded hard marks."""
import argparse
import hashlib
import json
import time
from pathlib import Path
import numpy as np
from scipy.optimize import least_squares
from flint import ctx
import r939_bend_both_complete_polar_joins_toward_oppositely_shifted_caps_and_transport_the_initial_induced_material_metric as shape


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','input','out'):ap.add_argument('--'+key,type=Path,required=True)
    a=ap.parse_args();cfg=json.loads(a.config.read_bytes());o=cfg['opposite_poles'];a.out.mkdir(exist_ok=True)
    ctx.prec=128;start=time.perf_counter_ns();doc=dict(status='loading two complete registered layouts',families=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-start
        (a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def read(slot,key):
        d=cfg[slot][key];p=a.input/slot/d['name'];raw=p.read_bytes()
        assert len(raw)==d['bytes'] and hashlib.sha256(raw).hexdigest()==d['sha256']
        with np.load(p,allow_pickle=False) as f:return dict(f)
    def save(name,**kwargs):
        p=a.out/name;np.savez_compressed(p,**kwargs);b=p.read_bytes()
        return dict(name=name,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
    def design(t,pole,x):
        w=shape.frames.smooth(t);place=(x[0],pole,x[1],x[2])
        return place,(1-w)*x[3:7]+w*x[7:11]
    try:
        times=cfg['velocity_motion']['times'];n=o['hard_count'];r=.274;radius=.2997
        rings=[shape.rings(t,n) for t in times];hard=[];data=[[],[]];controls={}
        for j,t in enumerate(times):
            D=read('quarter_return','marked'+str(j));hard.append((D['X'],D['N']))
            for l in (0,1):data[l].append(read('schur_return',f'w{j}_{l}'))
        base=data[0][0]['W'];s=data[0][0]['s']
        compact_options=[]
        for bow in o['compact_bends']:
            W=shape.transform(base,0,(1.41,1.76,0,0),bow)
            U=shape.pair_bounds(W,s,*rings[0],o['path_bearings'],o['path_layers'],r)
            compact_options.append((bow,U))
        boxlo=np.array([1.34,-3*np.pi,-2*np.pi,.001,.36,-.14,-.14,.001,.36,-.14,-.14])
        boxhi=np.array([1.60, 3*np.pi, 2*np.pi,.86,1.09,.14,.14,.86,1.09,.14,.14])
        # Compact target radius plus its lateral offset is always <=1.09+sqrt(2)*.14<1.29.
        catalog=[];rows=[]
        for pole in o['terminal_norms']:
            best=None
            for height in o['heights']:
                for ph in np.arange(o['bearings'])*2*np.pi/o['bearings']:
                    for yaw in np.arange(o['yaws'])*2*np.pi/o['yaws']:
                        L0,L1=shape.lower(1.,(height,pole,ph,yaw),*rings[-1])
                        for bow,U in compact_options:
                            a0=shape.gap(U[0],L0);a1=shape.gap(U[1],L1)
                            score=max(a0['relative_error'],a1['relative_error'])
                            if best is None or score<best[0]:
                                best=(score,[height,ph,yaw]+list(bow)+[.12,.72,0.,0.],a0,a1)
            row=dict(terminal_norm=pole,initial_error_lower=float(best[0]),controls=best[1],same_side=best[2],opposite_caps=best[3]);catalog.append(row)
            x=np.array(best[1]);x=np.clip(x,boxlo+1e-7,boxhi-1e-7)
            rows.append(x)
        doc.update(catalog=catalog,geometric_trials=len(o['terminal_norms'])*len(o['heights'])*o['bearings']*o['yaws']*len(compact_options));write()
        def reduced(D,m,h):
            s0=D['s'];z=np.linspace(0,s0[-1,0],m)
            i=np.unique(np.r_[np.argmin(abs(s0[:,0,None]-z),axis=0),0,len(s0)-1])
            ids=np.linspace(0,s0.shape[1],h,endpoint=False).astype(int)
            return D['W'][:,i][:,:,ids],s0[i][:,ids]
        def worst(values,k):
            v=np.asarray(values).ravel()
            return np.sort(np.partition(v,-k)[-k:])
        def eval_fit(pole,x):
            out=[];baseG=None;Y=[]
            for j,t in enumerate(times):
                old,sv=work[j];p,b=design(t,pole,x);W=shape.transform(old,t,p,b);Y.append(W)
                if baseG is None:baseG=shape.gram(W)
                C=np.linalg.inv(np.linalg.cholesky(baseG));eig=np.linalg.eigvalsh(C@shape.gram(W)@C.swapaxes(-1,-2))
                if j:out.extend(1.00*worst(abs(np.log(np.maximum(1e-15,eig)))/2,12))
                stats=shape.ball_and_curvature(W,shape.hard_pose(t,p,small[j]),radius)
                k=shape.previous.geom.geometry(W.reshape(6,-1,3))[3]
                out.extend(.75*worst(np.maximum(0.,abs(k)*radius-1),9))
                out.extend(1.3*np.maximum(0.,[v['excess']/radius for v in stats['ordered_balls']]))
            # Both full-circle distance directions, including paths between opposite polar caps.
            for orig,tgt in ((0,4),(4,0)):
                po,_=design(times[orig],pole,x);pt,_=design(times[tgt],pole,x)
                L,P=small_rings[orig];c,d,theta=shape.pose(times[orig],po)
                cs,sn=np.cos(theta),np.sin(theta);Q=P.copy()
                Q[:,:2]=Q[:,:2]@np.array([[cs,sn],[-sn,cs]])+c;Q[:,2]+=d
                U=shape.pair_bounds(Y[orig],work[orig][1],L,Q,16,7,r)
                test=shape.lower(times[tgt],pt,*small_rings[tgt])
                for u,v in zip(U,test):
                    rat=np.divide(v,u,out=np.zeros_like(v),where=u>0)
                    out.extend(2.5*worst(np.maximum(0,(rat**2-1)/(rat**2+1)),10))
            return np.asarray(out)
        work=[reduced(v,*o['work']) for v in data[0]]
        small=[(X[::8],N[::8]) for X,N in hard];small_rings=[]
        for L,P in rings:small_rings.append((L[::2],np.vstack((P[:-1:2],P[-1:]))))
        for ib,(pole,x) in enumerate(zip(o['terminal_norms'],rows)):
            initial=eval_fit(pole,x)
            sol=least_squares(lambda z:eval_fit(pole,z),x,bounds=(boxlo,boxhi),max_nfev=o['steps'],diff_step=4e-5,
                             xtol=4e-6,ftol=2e-5,gtol=1e-5,x_scale=np.array([.16,1.,1.,.4,.4,.15,.15,.4,.4,.15,.15]))
            x=sol.x;family=dict(terminal_norm=pole,compact_in_ball=1.4985,hausdorff_lower=pole-1.4985,controls=x.tolist(),
                  positions_searched=int(sol.nfev),initial_cost=float(initial@initial/2),final_cost=float(sol.cost),layouts=[])
            doc['families'].append(family);write()
            for l,frames in enumerate(data):
                worlds=[];upper=[];lower=[];stats=[]
                for j,(t,D) in enumerate(zip(times,frames)):
                    orig=D['W'];p,b=design(t,pole,x);W=shape.transform(orig,t,p,b)
                    s,u=D['s'],D['u'];h=shape.hard_pose(t,p,hard[j]);stat=shape.ball_and_curvature(W,h,radius)
                    stat['peak_material']=[float(a.ravel()[stat['peak_node']]) for a in (s,u)]
                    stat['hard_trace_error']=[np.max(abs(W[:,i]-shape.rigid_port(orig[:,i],t,p,top)),axis=(1,2)).tolist()
                                              for i,top in ((0,False),(-1,True))]
                    stat['field']=save(f'opposite-poles-{ib}-{j}-{l}.npz',W=W,s=s,u=u)
                    worlds.append(W);stats.append(stat)
                    L,P=rings[j];c,d,theta=shape.pose(t,p);cs,sn=np.cos(theta),np.sin(theta);Q=P.copy()
                    Q[:,:2]=P[:,:2]@np.array([[cs,sn],[-sn,cs]])+c;Q[:,2]+=d
                    upper.append(shape.pair_bounds(W,s,L,Q,*o['held_paths'][l],r))
                    lower.append(shape.lower(t,p,L,P))
                G=shape.gram(worlds[0]);rr=[shape.relative(G,Y) for Y in worlds]
                gap=[]
                for k in range(2):
                    U=np.min([v[k] for v in upper],axis=0);L=np.max([v[k] for v in lower],axis=0)
                    g=shape.gap(U,L);i,j=g['indices']
                    g['upper_frame']=int(np.argmin([v[k][i,j] for v in upper]));g['lower_frame']=int(np.argmax([v[k][i,j] for v in lower]));gap.append(g)
                family['layouts'].append(dict(physical=stats,initial_induced_relative_ranges=rr,conditional_path_gaps=gap,
                    reference=save(f'true-initial-form-{ib}-{l}.npz',G=G,s=frames[0]['s'],u=frames[0]['u'])))
                write()
        doc['status']='complete';doc['scope']='Continuous placements preserve and rigidly transport the whole hard pieces. Actual complete spatial fields were measured at five phases and two layouts. Reach-conditional chord chains use finite proposed surface stations. The initial induced tensor belongs to each selected family. Full continuous tube and metric verification remain open.';write()
    except BaseException as e:
        doc.update(status='partial',issue=repr(e));write();raise


if __name__=='__main__':main()
