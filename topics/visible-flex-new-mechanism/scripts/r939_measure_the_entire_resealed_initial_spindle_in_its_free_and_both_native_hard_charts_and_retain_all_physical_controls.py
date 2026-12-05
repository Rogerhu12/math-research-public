"""Measure the corrected initial closed spindle in three actual charts and retain its source controls."""
import hashlib
import json
import sys
import time
from pathlib import Path
from types import SimpleNamespace
import numpy as np
import r939_reseal_the_actual_initial_spindle_supports_and_native_shoulder_in_the_same_object_used_by_every_movie_time as shared
from r939_measure_all_nine_times_of_the_same_resealed_reference_spindle_and_record_its_two_actual_open_hard_disks import saved, diameter
from r939_export_all_numeric_support_controls_and_shared_native_jets_of_the_corrected_reference_without_new_geometry import dump

def direct(W):
    T=np.moveaxis(W[1:3],0,1)
    N=np.cross(W[2],W[1])
    N=N/np.linalg.norm(N,axis=1)[:,None]
    H=np.stack((W[3],W[4],W[4],W[5]),axis=1).reshape(-1,2,2,3)
    G=T@T.transpose(0,2,1)
    L=np.linalg.inv(np.linalg.cholesky(G))
    II=-np.einsum('ni,nabi->nab',N,H)
    return dict(W=W,G=G,II=II,N=N,K=np.linalg.eigvalsh(L@II@L.transpose(0,2,1)))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    folder,out=map(Path,sys.argv[2:4])
    op=cfg['initial_sections']
    begin=time.perf_counter()
    records=[]
    def emit(kind,**fields):
        rec=dict(kind=kind,seconds=time.perf_counter()-begin,**fields)
        records.append(rec)
        (out/'summary.json').write_text(json.dumps(records,allow_nan=False))
        print('REGISTERED_INITIAL_SECTIONS',kind,json.dumps(rec,allow_nan=False),flush=True)
    initial=shared.original.restore_initial(cfg,folder)
    definition=json.loads((folder/cfg['shared_actual_spindle_definition']).read_text())
    support,shoulder=shared.attach(initial,definition)
    meta=dump(SimpleNamespace(support=support,shoulder=shoulder),out)
    emit('source_controls',native_shape=list(shoulder.nodes.shape),lower_material=float(support.p.lower_material),**meta)
    with np.load(folder/op['potential']) as f:
        t=f['theta']
    A=np.array([[t[0],t[1],0],[t[1],t[2],0],[0,0,t[3]]])
    b=np.array([t[4],t[5],0.])
    eig=np.linalg.eigvalsh(A)
    if eig.min()<=0:raise ValueError('The retained spatial potential is not positive definite')
    cap=support.p.raw.right
    xbridge=np.unique(np.r_[np.linspace(0.,1.,139),np.linspace(.008,.058,65),np.linspace(.86,.96,21)])
    snative=np.unique(np.r_[0.,float(support.p.lower_material),shoulder.rad[(shoulder.rad>0)&(shoulder.rad<support.p.lower_material)],
                                 np.linspace(0.,float(support.p.lower_material),40)])
    capdist=cap.S*cap.alpha
    strata=[('bridge',xbridge,317,.37,lambda x,u:saved(initial.eval(x,u,True))),
            ('lower_hard',snative,373,.21,lambda x,u:direct(shoulder.raw(x,u))),
            ('upper_hard',np.linspace(0.,capdist,53,endpoint=False),367,.63,lambda x,u:direct(cap.intrinsic(x,u)))]
    allX=[];nm=0
    for region,rad,na,phase,read in strata:
        xx,aa=np.meshgrid(rad,2*np.pi*(np.arange(na)+phase)/na,indexing='ij')
        x,u=xx.ravel(),aa.ravel()
        pieces=[read(x[i:i+2500],u[i:i+2500]) for i in range(0,len(x),2500)]
        f={k:np.concatenate([v[k] for v in pieces],axis=1 if k=='W' else 0) for k in pieces[0]}
        if not all(np.isfinite(y).all() for y in f.values()):raise ArithmeticError(region+' nonfinite physical geometry')
        X=f['W'][0];N=f['N'];r=op['radius'];margin=np.sum(N*((X-r*N)@A.T-b),axis=1)
        im=int(margin.argmin());ik,iv=np.unravel_index(abs(f['K']).argmax(),f['K'].shape)
        ev=np.linalg.eigvalsh(f['G'])
        if ev.min()<=0:raise ArithmeticError(region+' degenerate material chart')
        np.savez_compressed(out/f'corrected-initial-{region}-full-physical-jets.npz',x=x,u=u,margin=margin,**f)
        emit('region',region=region,points=len(x),curvature=float(abs(f['K'][ik,iv])),k_material=[float(x[ik]),float(u[ik])],
             k_position=X[ik].tolist(),flow=float(margin[im]),flow_material=[float(x[im]),float(u[im])],
             minimum_metric_eigenvalue=float(ev.min()),maximum_radius=float(np.linalg.norm(X,axis=1).max()))
        allX.append(X)
        nm+=len(x)
    # At the pole the meridian and azimuth directions have limiting principal curvatures.
    allX.append(np.array([[0.,0.,cap.H]]))
    X=np.vstack(allX);X=np.vstack((X,X*np.array([1.,1.,-1.])))
    d,i,j=diameter(X)
    np.savez_compressed(out/'corrected-initial-certified-source-potential-and-sampled-diameter-pair.npz',A=A,b=b,X=X[[i,j]])
    emit('complete',new_two_jet_points=nm,sampled_diameter=float(d),chosen_radius=op['radius'],
         potential_eigenvalues=eig.tolist(),sampled_diameter_positions=X[[i,j]].tolist(),pole_flow=float(A[2,2]*(cap.H-op['radius'])),
         cap_S=float(cap.S),cap_h=next((float(getattr(cap,key)) for key in ("h","factor") if isinstance(getattr(cap,key,None),(int,float,np.floating))),None),cap_cut=float(cap.alpha),continuous_curvature_and_reach_certified=False)
    files=[]
    for p in sorted(out.glob('*')):
        if p.name!='summary.json':files.append(dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest()))
    (out/'retained-files.json').write_text(json.dumps(files))

if __name__=='__main__':main()
