"""Rebuild a bilinear marked coordinate chart from its existing periodic potential."""
import numpy as np
from types import SimpleNamespace

import sleeves as S
import harmonic as H

TAU=2*np.pi


def from_potential(sp,beta,scale,x,y,potential):
    sp.activate();D=S.D
    n,m=len(x)-1,len(y)-1
    i,j=np.indices((n,m))
    ids=np.stack([((i+a)%n)*m+(j+b)%m for a,b in ((0,0),(1,0),(0,1),(1,1))],axis=-1).reshape(-1,4)
    left=np.stack(np.meshgrid(x[:-1],y[:-1],indexing='ij'),axis=-1).reshape(-1,2)
    widths=np.stack(np.meshgrid(np.diff(x),np.diff(y),indexing='ij'),axis=-1).reshape(-1,2)
    mesh=SimpleNamespace(n=n,m=m,ids=ids,lo=left,scale=widths)
    field=object.__new__(H.Field);field.beta=beta
    chart=H.Chart(mesh,potential,field,0.)
    def forward(uv):
        z=np.mod(uv,1.0)
        i=np.searchsorted(x,z[0],side='right')-1;j=np.searchsorted(y,z[1],side='right')-1;idx=i*m+j
        f,g=(z-left[idx])/widths[idx]
        return chart.base[idx]+f*chart.e[idx]+g*chart.f[idx]+f*g*chart.h[idx]
    origin=np.array([forward([sp.fixed,0.])[0],(forward([.5,0.])[1]+forward([0.,0.])[1])/2])
    def world(h):
        sp.activate()
        uv,X,N,G,II,T=chart.inverse(h+origin)
        W,NN=D.raw(uv[:,0]*sp.V,uv[:,1]*TAU,0.,beta)
        if np.max(abs(N-NN))>4e-9:raise ArithmeticError('restored normal')
        return W*scale,N,G*scale**2,II*scale
    return dict(world=world,origin=origin.tolist(),jmin=chart.det_min)


def load_states():
    import json
    from pathlib import Path
    folder=Path('old')
    reports=json.loads((folder/'independent-actual-period-cylinder-material-densities.json').read_text())
    layouts=[]
    for j,report in enumerate(reports):
        data=np.load(folder/f'actual-period-cylinder-torus-harmonic-world-fields-{j}.npz',allow_pickle=False)
        actual=[]
        for i,row in enumerate(report['rows']):
            t=row['t'];S.B=2.148;S.SIDE=.36
            sp=S.Spine(row['length'])
            q=from_potential(sp,S.BETA*t,row['scale'],data['v_nodes_'+str(i)],data['u_nodes_'+str(i)],data['periodic_potential_'+str(i)])
            ids=np.arange(0,len(data['registered_labels'])-2,67)
            uv=data['registered_labels'][ids]+t*data['terminal_translation']-np.asarray(q['origin'])
            W,N,G,II=q['world'](uv)
            err=max(np.max(abs(W[:,0]-data['X_'+str(i)][ids])),np.max(abs(N-data['N_'+str(i)][ids])),
                    np.max(abs(G-data['G_'+str(i)][ids]))/3000)
            if err>4e-9:raise ArithmeticError(('retained spatial and material mismatch',j,t,err))
            q.update(t=t,raw_r=S.R*row['scale'])
            actual.append(q)
        print('RESTORED_PERIODIC_FIELDS',j,len(actual),[z['jmin'] for z in actual],flush=True)
        layouts.append(actual)
    return tuple(layouts)
