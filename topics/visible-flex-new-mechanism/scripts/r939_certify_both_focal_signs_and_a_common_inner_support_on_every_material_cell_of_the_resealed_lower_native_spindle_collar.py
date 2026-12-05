"""Check every closed material cell of the true native lower collar and its inner-parallel support."""
import json
import time
import sys
from pathlib import Path
from types import SimpleNamespace
from hashlib import sha256
import numpy as np
from r939_enclose_cartesian_shared_hermite_cells_in_their_actual_nonuniform_periodic_parameter import I,controls2,surface,cross,dot,length,halfway,split_angular

def test(c,ref,ds,du,rad,theta):
    X,T,U,A,M,C=surface(c,ref,ds,du)
    raw=cross(U,T);area=length(raw)
    if np.any(area.l<=0):
        return np.full((len(ref.l),5),-np.inf)
    N=raw/area[...,None]
    g11,g12,g22=dot(T,T),dot(T,U),dot(U,U)
    k11,k12,k22=dot(N,A),dot(N,M),dot(N,C)
    margins=[]
    for sign in (-1,1):
        r=rad*sign
        h11=g11+r*k11;h12=g12+r*k12;h22=g22+r*k22
        margins.extend([h11.l,(h11*h22-h12.sq()).l])
    y=X-rad*N
    a,c,b,z,bx,by=theta
    flow=N[...,0]*(a*y[...,0]+c*y[...,1]-bx)+N[...,1]*(c*y[...,0]+b*y[...,1]-by)+N[...,2]*z*y[...,2]
    margins.append(flow.l)
    return np.stack(margins,axis=1)

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src,out=map(Path,sys.argv[2:4])
    op=cfg['native_proof'];start=time.perf_counter();report=[]
    def emit(kind,**fields):
        v=dict(kind=kind,seconds=time.perf_counter()-start,**fields)
        report.append(v);(out/'summary.json').write_text(json.dumps(report,allow_nan=False))
        print('REGISTERED_NATIVE_COLLAR',kind,json.dumps(v,allow_nan=False),flush=True)
    name=op['controls'];path=src/name;metadata=src/name.replace('.npz','.json')
    info=json.loads(metadata.read_text())
    ledger=json.loads((src/'retained-files.json').read_text())
    for entry in [f for f in ledger if f['name'] in (name,metadata.name)]:
        v=(src/entry['name']).read_bytes()
        if len(v)!=entry['bytes'] or sha256(v).hexdigest()!=entry['sha256']:raise ArithmeticError(entry['name'])
        emit('control_member',**entry)
    for key in ('actual_classes','released_options','waist_forbidden_component_nonzero_counts_by_all_angular_orders'):
        emit('metadata',field=key,value=info.get(key))
    with np.load(path) as f:
        print('REGISTERED_NATIVE_CONTROL_NAMES',json.dumps({k:list(f[k].shape) for k in f.files}),flush=True)
        P=np.moveaxis(f['native_nodes'],3,2)
        w=SimpleNamespace(table=P,grid=f['native_rad'],angle=f['native_grid'],count=P.shape[1])
        domain={k:(f[k].tolist() if f[k].size<25 else list(f[k].shape)) for k in f.files if k.startswith('domain_')}
    domain.update({k:v for k,v in info.items() if k.startswith('domain_')})
    stop=float(domain['domain_lower_material'])
    emit('native_domain',numerical_domain=domain,knot_endpoints=[float(w.grid[0]),float(w.grid[-1])],stop=stop,
         native_table=list(P.shape),stored_period=float(w.angle[-1]-w.angle[0]))
    with np.load(src/op['potential']) as z:theta=[I(float(v)) for v in z['theta']]
    r=I(op['rnum'])/I(op['rden'])
    counts=dict(initial=0,leaves=0,splits=0,unresolved=0)
    mins=np.full(5,np.inf);failed=[];ring=[]
    def certify(c,ref,ds,du,i,js,code,depth):
        v=test(c,ref,ds,du,r,theta)
        ok=(v>0).all(axis=1)
        if ok.any():
            counts['leaves']+=int(ok.sum());mins[:]=np.minimum(mins,v[ok].min(axis=0))
        ids=np.flatnonzero(~ok)
        if not len(ids):return
        if depth==op['depth']:
            counts['unresolved']+=len(ids)
            failed.extend((int(i),int(js[k]),int(code),*[float(t) for t in v[k]]) for k in ids)
            return
        counts['splits']+=len(ids)
        cc=c[:,:,ids,:];re=ref[ids];u=du[ids]
        radial=depth%2==0
        children=halfway(cc) if radial else split_angular(cc)
        for k,sub in enumerate(children):
            certify(sub,re,ds*.5 if radial else ds,u if radial else u*.5,i,js[ids],code*2+k,depth+1)
    for i in np.flatnonzero((w.grid[:-1]<stop)&(w.grid[1:]>w.grid[0])):
        before=counts.copy()
        for first in range(0,w.count,op['batch']):
            js=np.arange(first,min(first+op['batch'],w.count))
            c,ref,ds,du=controls2(w,int(i),js)
            counts['initial']+=len(js);certify(c,ref,ds,du,int(i),js,1,0)
        ring.append([int(i),float(w.grid[i]),float(w.grid[i+1]),counts['leaves']-before['leaves'],
                     counts['unresolved']-before['unresolved']])
    np.savez_compressed(out/'lower-physical-collar-cell-proof.npz',rings=np.array(ring),unresolved=np.asarray(failed),margin=mins,
                        last_material=stop,rnum=op['rnum'],rden=op['rden'])
    emit('complete',**counts,rational_radius=[op['rnum'],op['rden']],minimum_margins=[float(t) if np.isfinite(t) else None for t in mins],
         full_radial_rings=len(ring),last_full_radial_interval=ring[-1][:3],angular_cells=w.count,all_cells_certified=not failed)

if __name__=='__main__':main()
