"""Compare the measured jets of the fully polar-matched explicit candidate with the two R606 tubes."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from r596_known_determinant_taylor import measured_cells

def one(root,name):
    files=list(root.rglob(name))
    if len(files)!=1:raise ValueError(name)
    return files[0]

def read_array(root,name,expected):
    p=one(root,name)
    with p.open('rb') as f:
        if hashlib.file_digest(f,'sha256').hexdigest()!=expected:
            raise ValueError('different signed field: '+name)
    return np.load(p,mmap_mode='r',allow_pickle=False)

def run(root):
    H=json.loads(one(root,'directional-head.json').read_text())
    if H['state']!='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203':
        raise ValueError('different material coordinates')
    grid,known,ends,parameters=measured_cells(root,H)
    nodes=read_array(root/'mesh','nodes.npy','83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff')
    narrow=read_array(root/'narrow','physical-jets.npy','9e0e3e01fe52e5ea8d6403040815a6c68ce60bbd724a368ef6a397f56283c40d')
    ext=json.loads(one(root,'extended-cuts.json').read_text())
    assert ext['weight']==1.04 and ext['width']==2**-16
    assert narrow.shape==(4119,3,2,8,3)
    rows=np.asarray(json.loads(one(root,'jet-allowance.json').read_text()))
    assert rows.shape==(582,10) and np.all(rows[:,2:]>0)
    rf=rows[:,1]-rows[:,0];rad=np.max(narrow[:,0,0,:6],axis=-1)*(1+1e-8)
    # Away from the two nodal collars the actual scalar is the old P6 field.
    # Its basis bubble is (P_k-P_{k-2})/(2k-1); the first two derivatives
    # in local unit time are 2 P_{k-1}, 4 P'_{k-1}.
    val=read_array(root/'responses','values.npy','b7d6d3af015ef008e48d65becfa9345b5457a081b191d17c6e02e9feff89af6d')
    powers=read_array(root/'narrow','collar-powers.npy','0b99409f052ac6ab54c0344f6fec48a1f061822932fc3e9ea94489f7c1e3bef6')
    manifest=json.loads(one(root/'wide','summary.json').read_text())
    body=np.full((len(nodes)-1,2),np.nan)
    for first,last,sha in manifest['interiors']:
        p=next(x for x in (root/'interiors').rglob('summary.json') if json.loads(x.read_text())['first']==first)
        z=read_array(p.parent,'interiors.npy',sha);assert z.shape==(last-first,5,355,3)
        h=np.diff(nodes[first:last+1])
        a=np.abs(z).sum(axis=2);dif=np.abs(val[first+1:last+1]-val[first:last]).sum(axis=1)
        body[first:last,0]=np.max(dif+2*a.sum(axis=1),axis=1)/h
        body[first:last,1]=np.max(np.sum(a*(2*np.arange(2,7)*np.arange(1,6))[None,:,None],axis=1),axis=1)/h**2
    assert np.all(np.isfinite(body)) and np.min(powers)>=20
    body=body*(1+1e-9)+1e-145
    ntot=len(nodes)-1;total=np.zeros((ntot,6));base=np.zeros_like(total)
    slack=np.full((ntot,6),np.inf);slot=np.zeros((ntot,6),dtype=int)
    regularH=np.zeros(ntot);smoothH=np.zeros(ntot);area=np.zeros(ntot);capArea=np.zeros(ntot);supportFraction=np.sum(2.**(-powers.astype(float)),axis=1)*(1+1e-12)
    coverage=nodes[0]
    for m,(l,r,*row) in enumerate(rows):
        if l>coverage+1e-12:raise ValueError('uncovered meridian')
        coverage=max(coverage,r)
        left=max(nodes[0],l);right=min(nodes[-1],r)
        if left>=right:continue
        allowance=np.array(row[:6])*(1-3e-10);iw,u=row[6:]
        # All subsequent triangle estimates are in the unperturbed material metric.
        edges=np.unique(np.r_[left,right,grid[(grid>left)&(grid<right)],nodes[(nodes>left)&(nodes<right)],
                            [t for t in (nodes[0]+ext['width'],nodes[-1]-ext['width']) if left<t<right]])
        for a,b in zip(edges[:-1],edges[1:]):
            k=np.searchsorted(grid,a,'right')-1;i=np.searchsorted(nodes,a,'right')-1
            assert 0<=k<len(known) and 0<=i<ntot and b<=min(grid[k+1],nodes[i+1])
            v,p,t,pp,pt,tt=known[k,:,1]
            price=np.array([v,iw*p,iw*t,iw**2*(pp+u*p),iw**2*(pt+u*t),iw**2*(tt+u*p)])
            lift=np.zeros(6)
            if b<=nodes[0]+ext['width']:lift=np.asarray(ext['fields'][0]['real'][:6])*(1+1e-8)
            if a>=nodes[-1]-ext['width']:lift=np.asarray(ext['fields'][1]['real'][:6])*(1+1e-8)
            true=(price+rad[i]+lift)*(1+1e-8)+1e-145
            outside=iw**2*(body[i,1]+u*body[i,0]);regularH[i]=max(regularH[i],(price[3]+outside+lift[3])*(1+1e-8)/allowance[3])
            smoothH[i]=max(smoothH[i],(price[3]+outside)*(1+1e-8)/allowance[3])
            capArea[i]=max(capArea[i],lift[3]*min(nodes[i+1]-nodes[i],ext['width'])*(1+1e-8))
            area[i]=max(area[i],rad[i,3]*supportFraction[i]*(nodes[i+1]-nodes[i])*(1+1e-8))
            ratio=true/allowance*(1+1e-10)
            slot[i]=np.where(ratio>total[i],m,slot[i])
            total[i]=np.maximum(total[i],ratio)
            base[i]=np.maximum(base[i],price/allowance*(1+1e-9))
            slack[i]=np.minimum(slack[i],allowance-true)
    if coverage<nodes[-1] or np.any(np.isinf(slack)):raise ValueError('incomplete price')
    out=root/'candidate-slot-comparison.npz'
    np.savez_compressed(out,nodes=nodes,ratio=total,knownRatio=base,margin=slack,window=slot,interiorHssRatio=regularH,smoothHssRatio=smoothH,integratedCapHss=capArea,integratedCollarHss=area,rawTime=body)
    print(json.dumps(dict(scope='explicit known t minus narrow three-column C2 trial plus the full wide-polar lift',
         physicalRoot=H['state'],rows=len(rows),minimumInterval=float(rf.min()),maximum=total.max(axis=0).tolist(),
         failures=np.sum(total>1,axis=0).tolist(),knownMaximum=base.max(axis=0).tolist(),worst=total.argmax(axis=0).tolist(),
         interiorHssMaximum=float(regularH.max()),interiorHssFailures=int(np.sum(regularH>1)),collarArea=float(area.max()),smoothHssMaximum=float(smoothH.max()),smoothHssFailures=int(np.sum(smoothH>1)),capArea=float(capArea.max()),
         normalizedEta=float(parameters[0]/16+8.18e-18),sha=hashlib.sha256(out.read_bytes()).hexdigest())),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]))
