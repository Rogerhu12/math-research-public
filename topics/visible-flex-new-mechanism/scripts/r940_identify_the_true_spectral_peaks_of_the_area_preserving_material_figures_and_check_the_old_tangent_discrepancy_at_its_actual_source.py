"""Read saved full tensors and independently differentiate only previously selected material points."""
import json
import sys
from pathlib import Path

import numpy as np
import atlas
import entire


def run(cfg,old,out):
    out.mkdir(parents=True,exist_ok=True);o=entire.Body(cfg['body']);A=atlas.Atlas(o,cfg)
    budget={'labels':[2818,14379,2024],'diameter_pair':[5058,12744]}
    pm=atlas.labels(A,budget);rows=[]
    for t in cfg['times']:
        for dense in (False,True):
            f=np.load(next(old.rglob(f'actual-whole-area-material-map-{t:.7f}-{int(dense)}.npz')))
            e=f['relative_eigen'];s=f['source_s'];u=f['source_u'];z=f['registered_s'];v=f['registered_u']
            am=np.max(abs(e-1),axis=1);j=int(np.argmax(am));G=f['reference_tangent'];H=f['world_tangent']
            by=[float(max(am[(s>=a)&(s<=b)],default=0.)) for a,b in zip(A.edge[:-1],A.edge[1:])]
            idx=np.unique(np.r_[j,np.linspace(0,len(s)-6,18,dtype=int),np.arange(len(s)-5,len(s))])
            def position(q,w):
                y,_=A.to(q,w,0.)
                y,_=atlas.transport(A,pm,y,t,(cfg['fine'] if dense else cfg['work'])[2])
                qr,wr=A.inverse(y,t);return A.position(qr,wr,t)[0]
            fd=[];steps=[]
            for n in range(2):
                h=np.minimum(.02*np.minimum(s[idx],A.end-s[idx]),2e-6) if n==0 else np.full(len(idx),2.e-6)
                dq=h if n==0 else 0;du=h if n==1 else 0
                a=(position(s[idx]+dq,u[idx]+du)-position(s[idx]-dq,u[idx]-du))/(2*h[:,None])
                diff=np.linalg.norm(a-H[idx,:,n],axis=1)/(1+np.linalg.norm(H[idx,:,n],axis=1))
                k=int(np.argmax(diff));b=idx[k]
                dd=A.pc(s[idx],1);true=np.asarray(A.density(s[idx])).T
                d2=A.pc(z[idx],1);truet=np.asarray(A.density(z[idx])).T
                fd.append(dict(derivative=n,relative=float(diff[k]),index=int(b),source=[s[b],u[b]],
                       registered=[z[b],v[b]],original_area_antiderivative_derivative=(dd[k]-true[k]).tolist(),
                       mapped_area_antiderivative_derivative=(d2[k]-truet[k]).tolist(),peak_fd=float(diff[np.flatnonzero(idx==j)[0]])))
            row=dict(time=t,held=dense,peak=float(am[j]),peak_index=j,source=[s[j],u[j]],registered=[z[j],v[j]],
              source_piece=int(np.searchsorted(A.edge,s[j])-1),target_piece=int(np.searchsorted(A.edge,z[j])-1),
              actual_source_speed=np.linalg.norm(G[j],axis=0).tolist(),actual_final_speed=np.linalg.norm(H[j],axis=0).tolist(),
              per_piece=by,fd=fd)
            rows.append(row);print('TRUE_SAVED_AREA_SPECTRUM_PEAK_AND_DIFFERENTIAL',json.dumps(row),flush=True)
    (out/'actual_material_extrema_and_the_physical_density_derivatives.json').write_text(json.dumps(rows,indent=1)+'\n')


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
