"""Read two new true polar poses, the continuously moving physical surfaces between them, and their one actual initial material metric."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.distance import cdist
import r939_transport_the_actual_outer_height_sections_past_two_moving_spindle_rims_and_register_the_new_surface_on_its_own_initial_metric as physical
import r939_read_sixteen_moving_center_bridges_after_lowering_the_terminal_pole_and_transporting_each_complete_physical_height_field as prior

def ballcloud(X,N,r):
    X=np.concatenate((X,X*np.array([1.,1.,-1.])));N=np.concatenate((N,N*np.array([1.,1.,-1.])))
    pairs=[];tree=cKDTree(X)
    for sgn in (-1.,1.):
        _,j=tree.query(X+sgn*r*N,k=10);i=np.broadcast_to(np.arange(len(X))[:,None],j.shape).ravel();j=j.ravel()
        D=X[j]-X[i];d=np.linalg.norm(D,axis=1);sel=d>.00003;i,j=i[sel],j[sel];D=D[sel]
        gap=r-np.linalg.norm(D-sgn*r*N[i],axis=1);k=np.argmax(gap)
        pairs.append(dict(sign=sgn,penetration=max(0.,float(gap[k])),source=int(i[k]),target=int(j[k]),distance=float(np.linalg.norm(D[k]))))
    Y=X[ConvexHull(X).vertices];diam=max(np.max(cdist(Y[i:i+256],Y)) for i in range(0,len(Y),256))
    return dict(balls=pairs,diameter=float(diam),origin_radius=float(np.max(np.linalg.norm(X,axis=1))),initial_width_extent=float(np.max(abs(X[:,1]))))

def main():
    pa=argparse.ArgumentParser()
    for k in ('config','input','out'):pa.add_argument('--'+k,type=Path,required=True)
    a=pa.parse_args();cfg=json.loads(a.config.read_bytes());q=cfg['outer_transport'];a.out.mkdir(exist_ok=True)
    time0=time.perf_counter_ns();doc=dict(status='constructing new outer surfaces',frames=[])
    def write():
        doc['elapsed_ns']=time.perf_counter_ns()-time0;(a.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def put(name,**v):
        f=a.out/name;np.savez_compressed(f,**v);raw=f.read_bytes();return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    try:
        def inp(slot,key):return prior.before.read(a.input/slot,cfg[slot][key])
        native=inp('native','samples');nets=[inp('joint_return','net'+str(j)) for j in range(5)];acc=[inp('moment_return','amp'+str(j))['amp'] for j in range(5)]
        F=physical.transport.Family(native,cfg['shifted']['ring'],nets,acc,cfg['moving_center_spectra'],.48,q)
        G0={};ar0={};rad=q['base_roll_radius']
        for j in q['sixteenths']:
            t=j/16;old,lab,st=F.field(t);B=physical.Bridge(old,q);D=B.body
            rr=dict(time=t,source=st,material=[],status='pending');doc['frames'].append(rr);write()
            try:
                nodes=np.r_[np.linspace(0.,1.,q['z_rows']),[-.001,.001,.004,.993,.997,.9987,1.001]]
                theta=2*np.pi*np.arange(q['angle_rows'])/q['angle_rows']
                top=physical.cut(D,theta,F.r).a[0];lo=q['lower_probe']
                h,U=np.meshgrid(nodes,theta,indexing='ij');z=lo+(top[None,:]-lo)*h;z=z.ravel();U=U.ravel()
                A=B.section(z,U);X,N,K,turn=physical.normal_data(A,z,U)
                k=np.unravel_index(np.argmax(abs(K)),K.shape);ix=k[0]
                hx,hn=prior.base.earlier.cloud(F.wide,D,native)
                rr.update(physical_chart=dict(minimum_horizontal_radius=float(A[5].min()),minimum_horizontal_support=float(A[0].min()),
                    maximum_normal_turn=float(turn.max()),minimum_normal_turn=float(turn.min()),peak=float(abs(K[k])),
                    peak_height_angle=[float(z[ix]),float(U[ix])],actual_cut_height_range=[float(top.min()),float(top.max())]),
                    actual_outer_field=put(f'new-physical-outer-{j}.npz',z=z,theta=U,H=A,X=X,N=N,K=K))
                Xall=np.concatenate((X,hx));Nall=np.concatenate((N,hn))
                if j==0:
                    stat=ballcloud(Xall,Nall,rad);rad=max(rad,stat['diameter']/10);doc['initial_sampled_diameter_lower']=stat['diameter'];doc['tested_radius']=rad
                rr['world']=ballcloud(Xall,Nall,rad);write()
                if A[5].min()<=0 or A[0].min()<=0:rr['status']='Physical section orientation failed';write();continue
                if j not in q['material_sixteenths']:rr['status']='Physical surface read';write();continue
                for l,(nr,nu) in enumerate(q['layouts']):
                    xs=np.unique(np.r_[0.,1.,(np.arange(nr)+(.201 if l==0 else .619))/nr,.004,.013,.031,.967,.986,.997])
                    x,u=np.meshgrid(xs,2*np.pi*(np.arange(nu)+(.13 if l==0 else .411))/nu,indexing='ij')
                    W,chart=prior.field(B,lab,x,u);G=prior.base.earlier.gram(W);area=prior.area(W,x)
                    if j==0:G0[l]=G.copy();ar0[l]=area
                    if l not in G0:raise ArithmeticError('The initial material field was unavailable for this layout')
                    eig=prior.base.earlier.relative(G0[l],W);meas=prior.base.earlier.old.earlier.energy.metrics(W,(hx,hn),rad)
                    left=F.wide.raw(np.full(nu,F.wide.ta),u[0]+D.beta);right=D.cap.upper(np.full(nu,1.68),u[0],1.68)
                    scale=np.array([1.,1.68,1.,1.68**2,1.68,1.])[:,None,None]
                    rr['material'].append(dict(metric_eigenvalues=eig,area=area,area_ratio=area/ar0[l],chart=chart,world=meas,
                        hard_six=[abs(W[:,v]-T*scale).max(axis=(1,2)).tolist() for v,T in ((0,left),(-1,right))],
                        field=put(f'new-physical-material-{j}-{l}.npz',W=W,G=G,x=x,u=u)));write()
                rr['status']='complete';write()
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:rr.update(status='partial',issue=repr(e));write()
        doc.update(status='complete with per-frame status',scope='All finite comparisons use the changed initial pose and its own induced material tensors on the same two actual layouts. The convex sections, ordered ball graph, diameter and sizes at sampled times are measured, not interval-certified.');write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise
if __name__=='__main__':main()
