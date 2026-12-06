"""Read the two actual positive-time images at the strongest common-metric discrepancies."""
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree

import r940_recover_the_complete_spindle_with_both_changed_endpoint_images_and_its_actual_new_initial_reference_metric as endpoint
import r940_change_the_actual_initial_and_terminal_spindle_simultaneously_on_nine_common_material_meshes_with_one_new_induced_reference as fit

pa=endpoint.paired
read=pa.read


def compare(A,B):
    L=np.linalg.inv(np.linalg.cholesky(A))
    vals,ev=np.linalg.eigh(L@B@L.transpose(0,2,1))
    v=ev.transpose(0,2,1)@L
    k=np.maximum(vals[:,1],1/vals[:,0])
    return (k-1)/(k+1),vals,v


def strongest(tab):
    scores,lam,v=compare(tab[1]['G'],tab[2]['G'])
    ids=np.argsort(scores)[::-1];centers=[]
    for k in ids:
        q=[float(tab[0]['x'][k]),float(tab[0]['u'][k])]
        if any((q[0]-c[0])**2+(np.sin((q[1]-c[1])/2)/np.pi)**2<.048**2 for c in centers):continue
        centers.append(q)
        if len(centers)==4:break
    return centers


def neighborhood(sets):
    kept=[]
    for c in sets:
        if not any((c[0]-v[0])**2+(np.sin((c[1]-v[1])/2)/np.pi)**2<.035**2 for v in kept):kept.append(c)
    xs=[];us=[]
    for x,u in kept:
        for r in (.006,.019,.047):
            i=np.arange(9)[:,None];j=np.arange(13)[None,:]
            q=np.broadcast_to(x+r*(i-3.87)/4,(9,13)).ravel()
            a=(u+2*np.pi*r*((j-6.13)/6+.016*np.sin(i+.17))).ravel()%(2*np.pi)
            valid=(q>.001)&(q<.999)
            xs.extend(q[valid]);us.extend(a[valid])
    return np.array(xs),np.array(us),kept


def main(cfg,src,out):
    start=time.perf_counter();rows=[]
    def emit(event,**kw):
        rec=dict(event=event,seconds=time.perf_counter()-start,**kw);rows.append(rec)
        (out/'summary.json').write_text(json.dumps(rows,allow_nan=False))
        print('REGISTERED_TWO_POSITIVE_TIME_MATERIAL_AND_WORLD_FOOTPRINTS',json.dumps(rec),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=endpoint.registered(pc,src);bare=M.parent.parent;T=bare.ts
    r0=[read(src/f'accepted-joint-reference-{i+2}.npz') for i in (0,1)]
    r1=[read(src/f'paired-nine-time-world-7-{i}.npz') for i in (0,1)]
    r2=[read(src/f'accepted-joint-actual-new_8_{i}.npz') for i in (0,1)]
    centers=[]
    for trip in zip(r0,r1,r2,strict=True):centers+=strongest(trip)
    x,u,chosen=neighborhood(centers)
    normal=-1.
    for j in (0,7,8):
        d=pa.evaluated(M,T[j],x,u,normal)
        np.savez_compressed(out/f'new-pairwise-extremal-neighborhood-{j}.npz',**d,time=T[j])
        if j==0:r0.append(d)
        elif j==7:r1.append(d)
        else:r2.append(d)
        emit('local_world',j=j,points=len(x),signed_k=[float(d['K'].min()),float(d['K'].max())])
    # A new independent full physical shell at the penultimate time is needed
    # for local ambient corrections to that image as well as pure relabelings.
    bx,bu,bw=pa.layout(56,117,.4471)
    sh=pa.evaluated(bare,T[7],bx,bu,normal)
    np.savez_compressed(out/'new-penultimate-physical-shell-for-pairwise-surgery.npz',**sh,weights=bw,time=T[7])
    emit('penultimate_bare',points=len(bx),signed_k=[float(sh['K'].min()),float(sh['K'].max())])
    for j in (7,8):
        H=bare.hard(T[j]);P,d=bare.clearance(H[:2],1.49,.723,192,29)
        np.savez_compressed(out/f'actual-positive-pair-hard-clearance-{j}.npz',X=H[0],N=H[1],cover=P,fill=d)
    for i,(a,b,c) in enumerate(zip(r0,r1,r2,strict=True)):
        score,ev,v=compare(b['G'],c['G'])
        order=np.argsort(score)[::-1][:18];zz=[]
        for k in order[:3]:
            z={}
            for j,m in ((7,b),(8,c)):
                h=read(out/f'actual-positive-pair-hard-clearance-{j}.npz')
                w=m['W'][:,k];d=min(cKDTree(h['cover']).query(w[0])[0]-float(h['fill']),cKDTree(h['X']).query(w[0])[0])
                z[str(j)]=dict(X=w[0].tolist(),N=m['N'][k].tolist(),cap_distance_lower_estimate=float(d),curvature=m['K'][k].tolist())
            zz.append(dict(id=int(k),x=float(a['x'][k]),u=float(a['u'][k]),relative_spectrum=ev[k].tolist(),
                           any_reference_epsilon=float(score[k]),endpoints=z))
        np.savez_compressed(out/f'actual-positive-pair-active-rays-{i}.npz',ids=order,x=a['x'][order],u=a['u'][order],score=score[order],
                            lam=ev[order],rays=v[order],g0=a['G'][order],G7=b['G'][order],G8=c['G'][order])
        emit('pair',layout=i,top=float(score.max()),coordinates=zz)
    emit('complete',neighborhood_centers=chosen,new_two_jet_points=3*len(x)+len(bx),
         old_surface_points_recomputed=0,initial_reference='18e99d55')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
