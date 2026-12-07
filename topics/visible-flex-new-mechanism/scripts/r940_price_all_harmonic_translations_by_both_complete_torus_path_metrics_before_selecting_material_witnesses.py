"""Price both intrinsic chord gates on whole smooth tori, before committing any endpoint labels."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial.distance import cdist

cfg = json.loads(Path(sys.argv[1]).read_text())
out = Path(sys.argv[2])
out.mkdir(parents=True, exist_ok=True)
mod = Path(cfg["geometry_source"]).read_text()
scope = {"__name__": "reused_free_core"}
exec(compile(mod.rsplit("\nsearch()", 1)[0], cfg["geometry_source"], "exec"), scope)
H=scope['H']
phys=scope['physical']
ng=scope['ng']
q=np.load('previous/complete-intrinsic-and-extrinsic-nine-time-fields.npz')
controls=q['shape_controls']
ts=np.linspace(0,1,len(controls))
stencil=[(i,j) for i in range(0,6) for j in range(-5,6)
         if (i>0 or j>0) and i*i+j*j<=26 and np.gcd(abs(i),abs(j))==1]


def path_lens(p,d,z,b,scale,order=5):
    points,weights=np.polynomial.legendre.leggauss(order)
    values=0.
    for s,w in zip((points+1)/2,weights/2):
        _,a,c=phys(p+s*d,z,b)
        values=values+w*np.linalg.norm(a*d[...,0,None]+c*d[...,1,None],axis=-1)
    return values*scale


def get_state(i,n,m):
    t=i/8
    row=np.array([np.interp(t,ts,controls[:,j]) for j in range(controls.shape[1])])
    z=row[:ng];b=.018*t
    scale=(H.AREA/H.area(z,b,40))**.5
    p=H.grid(n).reshape(-1,2)
    x=phys(p,z,b)[0]*scale
    nodes=np.arange(n*n).reshape(n,n)
    src=[]; dst=[]; weights=[]
    for di,dj in stencil:
        ne=np.roll(nodes,(-di,-dj),axis=(0,1)).ravel()
        d=H.TAU*np.array([di,dj])/n
        ww=path_lens(p,d,z,b,scale)
        src.append(nodes.ravel());dst.append(ne);weights.append(ww)
    a=np.concatenate(src);b_ids=np.concatenate(dst);w=np.concatenate(weights)
    graph=coo_matrix((np.r_[w,w],(np.r_[a,b_ids],np.r_[b_ids,a])),shape=(n*n,n*n)).tocsr()
    rate=len(q['material'])//m
    raw=q['preimages'][i,::rate,::rate].reshape(-1,2)
    world=q['world'][i,::rate,::rate].reshape(-1,3)
    near=np.floor(n*raw/H.TAU+.5).astype(int)%n
    ni=nodes[near[:,0],near[:,1]]
    dd=(p[ni]-raw+np.pi)%H.TAU-np.pi
    legs=path_lens(raw,dd,z,b,scale)
    routes=dijkstra(graph,indices=ni,directed=False)[:,ni]+legs[:,None]+legs[None,:]
    np.fill_diagonal(routes,0)
    bare=cdist(world,world)
    # Actual marked positions published by the previous run use (0,pi),(pi,pi), not the shifted grid.
    reg=H.Mesh(64).solve(z)
    anchor=np.array([[0.,np.pi],[np.pi,np.pi]])
    am=reg.invert(anchor+t*(np.array(cfg['initial_harmonic_translation'])+row[ng:]))
    aw=scale*phys(am,z,b)[0]
    near=np.floor(n*am/H.TAU+.5).astype(int)%n
    nn=nodes[near[:,0],near[:,1]]
    ll=path_lens(am,(p[nn]-am+np.pi)%H.TAU-np.pi,z,b,scale,12)
    U=dijkstra(graph,indices=nn[0],directed=False)[nn[1]]+sum(ll)
    d=(am[1]-am[0]+np.pi)%H.TAU-np.pi
    routes_raw=[]
    for du in (-H.TAU,0,H.TAU):
        for dv in (-H.TAU,0,H.TAU):
            dl=d+np.array([du,dv])
            base=am[0]+np.arange(64)[:,None]*dl/64
            routes_raw.append(path_lens(base,dl/64,z,b,scale,5).sum())
    return dict(world=world,routes=routes,bare=bare,
                stats=dict(t=t,selected_pair_world=np.linalg.norm(aw[0]-aw[1]),selected_graph=min(U,min(routes_raw)),
                           selected_direct=min(routes_raw),greatest_detour_upper=(routes-bare).max(),
                           largest_bare=bare.max()),idx=ni,legs=legs)


def rigid_registration(x,y):
    xc=x-x.mean(0);yc=y-y.mean(0)
    u,s,v=np.linalg.svd(xc.T@yc,full_matrices=False)
    vec=xc@u@v-yc
    return np.mean(np.sum(vec**2,axis=-1))**.5,np.linalg.norm(vec,axis=-1).max()


def run(n,m,phases):
    states={i:get_state(i,n,m) for i in phases}
    init=states[0]; rows=[]; raw=[]; pos=np.arange(m*m).reshape(m,m)
    for i,state in states.items():
        for di in range(m):
            for dj in range(m):
                perm=np.roll(pos,(-di,-dj),axis=(0,1)).ravel()
                d=state['bare'][np.ix_(perm,perm)]
                route=state['routes'][np.ix_(perm,perm)]
                j0=np.argmax(d-init['routes'])
                j1=np.argmax(init['bare']-route)
                gate=max((d-init['routes']).flat[j0],(init['bare']-route).flat[j1])
                rms,upper=rigid_registration(init['world'],state['world'][perm])
                g=dict(phase=i,harmonic_shift=[di,dj],two_route_violation=gate,
                       pair_lower=abs(d-init['bare']).max()/2,rms_lower=rms,rigid_sup_upper=upper,
                       extremal_indices=[list(np.unravel_index(j0,d.shape)),list(np.unravel_index(j1,d.shape))])
                rows.append(g)
        sel=[v for v in rows if v['phase']==i and v['two_route_violation']<1e-8]
        raw.append(dict(phase=i,surviving=len(sel),maximum_surviving_rms=max([v['rms_lower'] for v in sel],default=-1),
                        maximum_surviving_sup_upper=max([v['rigid_sup_upper'] for v in sel],default=-1),
                        maximum_surviving_pair_lower=max([v['pair_lower'] for v in sel],default=-1),
                        zero_shift=next(v for v in rows if v['phase']==i and v['harmonic_shift']==[0,0])))
    summary=dict(material_grid=m,path_grid=n,summary=raw,states=[x['stats'] for x in states.values()])
    H.output(out/f'entire-two-way-intrinsic-prices-{n}-{m}.json',summary)
    H.output(out/f'every-material-registration-{n}-{m}.json',rows)
    np.savez_compressed(out/f'the-actual-intrinsic-path-and-chord-matrices-{n}-{m}.npz',
                        **{f'{k}-{i}':s[k] for i,s in states.items() for k in ['routes','bare','world','idx','legs']})
    print('actual end path checks',n,m,states[0]['stats'],states[8]['stats'],raw[-1],flush=True)


for n,m,idx in cfg['tests']:
    run(n,m,idx)
