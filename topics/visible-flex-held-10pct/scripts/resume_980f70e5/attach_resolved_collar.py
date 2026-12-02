"""Join an actual preceding inner annulus to both signed jets of a resolved outer collar and preserve every fixed target radius."""
import argparse,json,hashlib
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from smallcut_c2_representative import SharedJetQuintic

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('cap','collar','inner-rim','field','out'):p.add_argument('--'+name,type=Path,required=True)
    p.add_argument('--widths',default='.07,.025,.004');a=p.parse_args();meta=read(a.cap.with_suffix('.json'));cert=read(a.collar.with_suffix('.json'));edge=read(a.inner_rim.with_suffix('.json'))
    assert meta['arrays']==sha(a.cap) and cert['arrays']==sha(a.collar) and edge['arrays']==sha(a.inner_rim)
    assert meta['new_common_raw']==cert['raw']==edge['raw'] and meta['field']==sha(a.field)
    with np.load(a.cap) as z:data={k:z[k] for k in z}
    k=data['knots'];oo=data['odd'];ee=data['even'];J=data['jets']
    with np.load(a.collar) as z:rad=z['knots'];C=z['jets'];o=z['odd'];e=z['even']
    with np.load(a.inner_rim) as z:assert np.array_equal(C[:,:,0],z['jets']) and np.array_equal(o,z['odd']) and np.array_equal(e,z['even']) and z['radius']==rad[0]
    assert k[-1]==rad[-1] and np.array_equal(oo,o[:len(oo)]) and np.array_equal(ee,e[:len(ee)])
    T=SharedJetQuintic(k,J);b=rad[0];kr=np.r_[k[k<b-1e-12],b];n=len(oo);m=len(o)
    base=np.concatenate([J[:,:,k<b-1e-12],np.stack([T(np.array([b]),der) for der in range(3)])],axis=2)
    pad=np.zeros((3,3*m+1,len(kr)));pad[:,:n]=base[:,:n];pad[:,m:m+n]=base[:,n:2*n];pad[:,2*m:2*m+n+1]=base[:,2*n:]
    gap=C[:,:,0]-pad[:,:,-1];left=[]
    for j,ww in enumerate(map(float,a.widths.split(','))):
        u=kr[np.argmin(abs(kr-(b-ww)))];assert kr[0]<u<b;left.append(u);zeros=np.zeros_like(gap);end=zeros.copy();end[j]=gap[j]
        lift=BPoly.from_derivatives([u,b],[zeros,end]);sel=(kr>=u)&(kr<=b)
        for d in range(3):pad[d,:,sel]+=lift(kr[sel],d)
    assert len(left)==3;pad[:,:,-1]=C[:,:,0]
    data.update(knots=np.r_[kr[:-1],rad],jets=np.concatenate((pad[:,:,:-1],C),axis=2),odd=o,even=e)
    arr=a.out.with_suffix('.npz');np.savez_compressed(arr,**data)
    meta.update(arrays=sha(arr),prior=sha(a.cap),resolved_collar=sha(a.collar),collar_inner=sha(a.inner_rim),collar_cut=float(b).hex(),
        matching_starts=[float(u).hex() for u in left],endpoint_difference_L1=[float(np.sum(abs(v))) for v in gap],
        scope='Actual polar Cartesian fixed-target annulus with stored exact finite .280 common two-jet and complete original .295 physical radius.')
    a.out.write_text(json.dumps(meta,indent=2)+'\n');print(meta['arrays'],meta['endpoint_difference_L1'])
if __name__=='__main__':main()
