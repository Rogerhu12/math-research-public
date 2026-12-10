"""Reprice the fixed P4 pressure matrix using actual coefficient bounds on overlapping material cells."""
import json
from pathlib import Path
import numpy as np
import r634_resolved_cap_pressure_heads as head
from r634_physical_midpoint_seeds import certified_geometry

def local_bounds(work,base,out,actual):
    old=json.loads(head.read(work,'resolved-cap-pressure-heads.json').read_text())
    sources=head.forms
    fields={s:sources.get(base,s,'-turn-trials-00.npz',sources.FILES[s][0]) for s in head.critical.SIDES}
    spans={s:(f['nodes'][0],f['nodes'][-1]) for s,f in fields.items()}
    native,_=sources.bank_bounds(base,spans)
    geo=head.read(work,'full-material-coefficient-budgets.json.gz')
    grid,rates,_=certified_geometry(geo,out/'uniform-F-for-cap.json.gz')
    assert rates.shape==(4119,4)
    extra=json.loads(head.read(work,'additional-turn-pressures.json').read_text())
    result=[]
    for e,s in enumerate(head.critical.SIDES):
        f=fields[s];nodes=f['nodes'];C=f['coefficients'][:,:,:,:16];I=f['modes']
        assert I.tolist()==list(range(64)) and np.array_equal(C[:-1,1],C[1:,0])
        Q=3*I
        old_data=old['head'][e]
        center=np.asarray(old_data['form']);previous=np.asarray(old_data['radius'])
        literal=np.asarray(old_data['literal'])
        max_delta=sources.geometry(base,s)
        br=sorted(native[s],key=lambda v:v[0][0]);start=0
        dim=16;local=np.zeros((dim,dim));numerical=np.zeros_like(local)
        old_geometry=np.zeros_like(local);new_geometry=np.zeros_like(local)
        largest_rate=np.zeros(4);smallest_rate=np.full(4,np.inf)
        for i,(ll,rr) in enumerate(zip(nodes,nodes[1:])):
            while start+1<len(br) and br[start][0][1]<=ll:start+=1
            last=start
            while last+1<len(br) and br[last+1][0][0]<rr:last+=1
            sub=br[start:last+1]
            assert sub[0][0][0]<=ll and rr<=sub[-1][0][1]
            hdr=np.max([v[0][2:] for v in sub],axis=0)
            amp=1.000001*np.max([v[1] for v in sub],axis=0)
            if ll>=grid[0] and rr<=grid[-1]:
                low=np.searchsorted(grid,ll-2e-14,side='right')-1
                high=np.searchsorted(grid,rr+2e-14,side='left')
                # The material mesh is closed; the tiny extra edge padding only
                # over-selects neighbours at its two absolute endpoints.
                sl=slice(max(0,low),min(len(rates),high))
                assert sl.start<sl.stop and grid[sl.start]<=ll and rr<=grid[sl.stop]
                change=np.minimum(max_delta,head.UP*np.max(rates[sl],axis=0)+1e-90)
            else:change=max_delta
            largest_rate=np.maximum(largest_rate,change);smallest_rate=np.minimum(smallest_rate,change)
            width=rr-ll;field=C[i]
            val=np.einsum('ap,aik->pik',sources.V,field)
            der=np.einsum('ap,aik->pik',sources.T,field)/width
            vabs=np.einsum('ap,aik->pik',abs(sources.V),abs(field))
            tabs=np.einsum('ap,aik->pik',abs(sources.T),abs(field))/width
            def norm(v):return np.sqrt(np.sum((width/(2*np.arange(5)+1))[:,None,None]*v*v,axis=(0,1)))
            t=norm(der)+1e-12*norm(tabs)+1e-80
            y=norm(val)+1e-12*norm(vabs)+1e-80
            a=norm(val*Q[None,:,None])+1e-12*norm(vabs*Q[None,:,None])+1e-80
            def slots(t,a,y):return np.array([np.outer(t,t),np.outer(t,a)+np.outer(a,t),np.outer(a,a),np.outer(y,y)])
            raw=slots(t,a,y);guard=slots(norm(tabs),norm(vabs*Q[None,:,None]),norm(vabs))
            weight=lambda d,v:np.einsum('k,kij->ij',d,v)
            local+=weight(change+11*hdr+1e-15+81*2e-8*amp,raw)
            numerical+=weight(amp,guard)
            old_geometry+=weight(max_delta,raw);new_geometry+=weight(change,raw)
        cut=f['outerHeight'][:,:16];cutnorm=np.sqrt(((np.sqrt(1+Q*Q))[:,None]*cut**2).sum(axis=0))
        with np.load(head.read(work/'free',s+'-cap-trial-and-all-primitive.npz')) as p:
            first=p['zeroEnergy']
        with np.load(head.read(work,extra[s]['file'],extra[s]['sha256'])) as p:
            assert np.array_equal(p['orders'],np.arange(5,16))
            eps=np.r_[first,p['energyDual']]
        j=np.arange(16);pad=(4e-13,4e-12)[e];capdef=(.00015,.00012)[e]
        err=1.00001*(local+1e-8*numerical+1e-12)
        err+=1.00001*(capdef*np.outer(cutnorm,cutnorm)+pad*(3.3*9*np.outer(j,j)+66))
        rad=np.minimum(previous,head.UP*(err+np.outer(eps,eps))+1e-95)
        abshead=head.UP*(abs(center-literal)+rad+(abs(center)+abs(literal)+1)*1e-10)+1e-80
        bands=[np.linalg.norm(abshead[l:h+1],axis=0)*head.UP+1e-80
               for l,h in zip(head.critical.FREQ,head.critical.ENDS) if h<16]
        old_data.update(radius=rad.tolist(),absolute=abshead.tolist(),bands=np.asarray(bands).tolist())
        result.append(old_data)
        print('MATERIAL_HEAD_COMPONENTS',s,json.dumps(dict(oldRate=max_delta.tolist(),
              minRate=smallest_rate.tolist(),maxRate=largest_rate.tolist(),signedMismatch=np.max(abs(center-literal),axis=0).tolist(),
              oldRadius=np.max(previous,axis=0).tolist(),newRadius=np.max(rad,axis=0).tolist(),
              oldGeometry=np.diag(old_geometry).tolist(),newGeometry=np.diag(new_geometry).tolist(),
              modalBounds=np.round(abshead,12).tolist())),flush=True)
    return result

if __name__=='__main__':
    import sys
    head.low_bounds=local_bounds
    head.main(*map(Path,sys.argv[1:]))
