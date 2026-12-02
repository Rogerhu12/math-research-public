"""Construct nested fixed radial meshes from the physical Darboux principal symbol of both paid M40/M48 annular states."""
import argparse,hashlib,json
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,fl


def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def word(z):return hashlib.sha256(np.ascontiguousarray(z,dtype='<f8').tobytes()).hexdigest()


def make_fields(grid,coef,H,states,angles):
    fields=[]
    for m,pp in states:
        model=Annulus(grid,np.r_[H,np.zeros(m-32)],np.zeros(m),angles);install_background(model,coef)
        fields.append((model,pp))
    return fields


def measure(fields,knots,samples,memo):
    # The polynomial is evaluated on the original saved Hermite cells, including at every new point.
    x=np.linspace(knots[:-1],knots[1:],samples,axis=1).ravel();need=np.asarray(sorted(set(x)-memo.keys()))
    if len(need):
        speeds=np.zeros(len(need))
        for model,spline in fields:
            m=model.M
            for j in range(0,len(need),32):
                sl=slice(j,j+32);t=need[sl];y=spline(t);_,w,A=model.background(t);w=w[:,None];E=1+w*w
                p=y[:,m:]@model.co;ut=y[:,:m]@model.dt[1:];utt=y[:,:m]@model.dtt[1:]
                B=y[:,m:]@model.dt-ut;S=1+p+E*utt;D=1-w*w*(ut*ut+(1+p)**2/E)
                if min(S.min(),D.min())<=0:raise FloatingPointError('Principal chart outside its positive domain')
                speed=(abs(E*B)+np.sqrt(abs(A[:,None])*E*D))/S
                speeds[sl]=np.maximum(speeds[sl],2*m*np.max(speed,axis=1))
        memo.update(zip(need,speeds,strict=True))
    return np.diff(knots)*np.asarray([memo[v] for v in x]).reshape(-1,samples).max(axis=1)


def nested(fields,checking,start,threshold,cache,qa):
    mesh=start.copy();hist=[]
    while True:
        main=measure(fields,mesh,5,cache);denser=measure(checking,mesh,9,qa);mx=np.maximum(main,denser)
        split=np.flatnonzero(mx>threshold);hist.append(dict(nodes=len(mesh),max_5x512=float(max(main)),max_9x1024=float(max(denser)),split=len(split)))
        if not len(split):return mesh,hist
        mids=(mesh[split]+mesh[split+1])/2
        assert np.all((mids>mesh[split])&(mids<mesh[split+1]))
        mesh=np.sort(np.r_[mesh,mids])
        assert np.all(np.diff(mesh)>0) and np.array_equal(mesh[np.searchsorted(mesh,start)],start)


def run(a):
    g=read(a.geometry);rec=read(a.expected if a.expected else a.returns_receipt)
    original_receipt=rec['paid_return_receipt'] if a.expected else sha(a.returns_receipt)
    assert sha(a.field)==rec['field'] and sha(a.geometry)==rec['geometry']
    with np.load(a.field) as z:base=z['x'];H=z['Hphysical'];coef=z['coefficients'];metric=z['geometry'].item()
    assert len(base)==977 and g==specification(g['log_bernstein'],coef) and metric==metric_key(g)
    fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in g['log_bernstein']])
    states=[];binding={}
    for m in (40,48):
        d=a.returns/str(m)/'angular-ring/arc';p=d/'last-unforced-iterate.npz'
        if a.expected:
            binding0=rec['states'][str(m)];expected_state=binding0['state'];expected_source=binding0['source']
        else:
            note=rec['levels'][str(m)];expected_state=note['results']['last_direct']['state'];expected_source=note['artifact_source']
        assert sha(p)==expected_state and sha(d/'source.json')==expected_source
        src=read(d/'source.json');assert src['field']==sha(a.field) and src['metric']==metric
        with np.load(p) as z:
            assert np.array_equal(base,z['x']) and z['metric'].item()==metric and float(z['tau'])==1. and z['native_cut'].item()==src['native_cut']
            states.append((m,CubicHermiteSpline(base,z['y'].T,z['dy'].T)))
        binding[m]=dict(state=sha(p),source=sha(d/'source.json'),cut=src['native_cut'],original_H=src['prescribed_H_hex'])
    fields=make_fields(grid,coef,H,states,512);check=make_fields(grid,coef,H,states,1024)
    cache={};qa={};series={};one,first=nested(fields,check,base,np.pi,cache,qa)
    two,second=nested(fields,check,one,np.pi/2,cache,qa)
    assert len(two)>len(one)>len(base) and np.array_equal(two[np.searchsorted(two,one)],one)
    np.savez_compressed(a.out,original=base,level1=one,level2=two)
    for key,knots,th,history in [('level1',one,np.pi,first),('level2',two,np.pi/2,second)]:
        series[key]=dict(nodes=len(knots),sha256=word(knots),threshold=th,adaptive_history=history,
                minimum_interval=float(np.min(np.diff(knots))),maximum_interval=float(np.max(np.diff(knots))),
                max_original_subdivision=int(np.diff(np.searchsorted(knots,base)).max()))
    a.out.with_suffix('.json').write_text(json.dumps(dict(source=sha(Path(__file__)),npz=sha(a.out),field=sha(a.field),
        geometry=sha(a.geometry),metric=metric,paid_return_receipt=original_receipt,states=binding,
        old_nodes=len(base),old_word_hash=word(base),levels=series),indent=2)+'\n')
    if a.expected:
        assert rec['source']==sha(Path(__file__)) and rec['npz']==sha(a.out)
        assert all(rec['levels'][key]['sha256']==row['sha256'] for key,row in series.items())


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','returns','out'):p.add_argument('--'+key,type=Path,required=True)
    mode=p.add_mutually_exclusive_group(required=True);mode.add_argument('--returns-receipt',type=Path);mode.add_argument('--expected',type=Path)
    run(p.parse_args())
