"""Initialize the finite outer polar disk at the prescribed exact inner Cartesian port and bind both physical endpoints."""
import argparse,json,hashlib
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from smallcut_c2_representative import SharedJetQuintic

def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def read(p):return json.loads(p.read_bytes())
def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cap','inner','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--snap-gap',type=float,default=0.);p.add_argument('--widths',default='.10,.05,.012');p.add_argument('--height-offset',help='Optional additional free vertical translation as exact rational',default='0')
    a=p.parse_args();meta=read(a.cap.with_suffix('.json'));inner=read(a.inner);assert meta['arrays']==sha(a.cap) and meta['fixed_metric']==inner['physical_metric']
    with np.load(a.cap) as z:data={k:z[k] for k in z.files}
    old=data['knots'];J=data['jets'];o=data['odd'];e=data['even'];b=float(Q(inner['radius']));assert Q(b)==Q(inner['radius']) and old[0]<b<old[-1]
    rep=SharedJetQuintic(old,J);widths=[float(x) for x in a.widths.split(',')];assert len(widths)==3 and min(widths)>0 and max(widths)<old[-1]-b
    ends=[old[np.argmin(abs(old-(b+w)))] for w in widths];assert all(b<v<old[-1] for v in ends)
    kr=np.r_[b,old[old>b+a.snap_gap]];ref=np.stack([np.concatenate([rep(kr[i:i+50],q) for i in range(0,len(kr),50)],axis=1) for q in range(3)])
    idx=np.searchsorted(old,kr[1:]);ref[:,:,1:]=J[:,:,idx]
    # Set the angle mean of the new inner rim to the actual prior mean; the exact constant translates the full analytic inner disk.
    ks=[o,o,np.r_[0,e]];rows=[]
    for levels in inner['port']:
        out=[]
        for fs,mm in zip(levels,ks):
            z={int(k):Q(v) for k,v in fs};assert set(z).issubset(set(map(int,mm)))
            out.extend(z.get(int(k),Q(0)) for k in mm)
        rows.append(out)
    mean=2*len(o);delta=Q(ref[0,mean,0])-rows[0][mean]+Q(a.height_offset);rows[0][mean]+=delta
    raw=np.array(rows,dtype=float);gap=raw-ref[:,:,0];F=ref.copy()
    for j,h in enumerate(ends):
        left=np.zeros_like(gap);left[j]=gap[j];zero=np.zeros_like(left)
        lift=BPoly.from_derivatives([b,h],[left,zero]);sel=(kr>=b)&(kr<h)
        for q in range(3):F[q,:,sel]+=lift(kr[sel],q)
    F[:,:,0]=raw
    assert np.array_equal(F[:,:,-1],J[:,:,-1]);data.update(knots=kr,jets=F)
    output=a.out.with_suffix('.npz');tmp=output.with_suffix('.partial')
    with tmp.open('wb') as fp:np.savez_compressed(fp,**data)
    tmp.replace(output);meta.update(arrays=sha(output),prior=sha(a.cap),inner_port=sha(a.inner),inner_height_shift=str(delta),inner_radius=str(Q(b)),
        initialization_ends_hex=[float(h).hex() for h in ends],initialization_widths=list(map(float,np.array(ends)-b)),initialization_jet_gap=np.max(abs(gap),axis=1).tolist(),
        exact_boundary_correction='The signed rational jet from inner port plus its vertical translation is the definition. First-span storage rounding must be enclosed prior to certification.',
        install_source=sha(Path(__file__)),scope='Actual finite Cartesian annulus between the analytic Taylor inner port and the original common outer rim.')
    a.out.write_text(json.dumps(meta,indent=2)+'\n');print(meta['arrays'],meta['initialization_jet_gap'])
if __name__=='__main__':main()
