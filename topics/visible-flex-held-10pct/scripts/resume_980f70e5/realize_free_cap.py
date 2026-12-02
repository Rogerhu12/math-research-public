"""Install a normal/tangent correction as a shared-jet Cartesian Hermite field on the actual fixed-material cap."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from arc_port_jet import sha
from clamped_cap_fit import frames
from readback_closed_step import eval_field
from smallcut_c2_representative import SharedJetQuintic


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('cap','correction','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--angles',type=int,default=768)
    a=p.parse_args()
    meta=json.loads(a.cap.with_suffix('.json').read_bytes())
    assert meta['arrays']==sha(a.cap)
    with np.load(a.cap) as z:data={k:z[k] for k in z.files}
    with np.load(a.correction) as z:
        assert z['cap'].item()==sha(a.cap)
        Q=z['coeff'];kn=z['knots'];comp=z['components'];freq=z['frequencies']
    k=data['knots'];odd=data['odd'];even=data['even']
    assert kn[0] in k and kn[0]>=k[13] and kn[-1]==k[-1] and a.angles>3*max(odd[-1],even[-1]) and a.angles%4==0
    rep=SharedJetQuintic(k,data['jets']);th=np.arange(a.angles)*2*np.pi/a.angles
    fn=lambda rad,i,j:eval_field(rep,rad,i,th,odd,even,False,j)
    X={(i,j):fn(k,i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))}
    F,Fs,_=frames(X[1,0],X[0,1],X[2,0],X[1,1],X[0,2]);del X
    B=BSpline(kn,np.eye(len(kn)-6),5,extrapolate=False)
    B0,B1,B2=[np.nan_to_num(B(k,d)[:,3:]) for d in range(3)]
    q=np.outer(th,freq);A=np.where(comp[None,:]==1,np.sin(q),np.cos(q))
    dl=[np.zeros((3,len(odd)*2+len(even)+1,len(k)))[0] for _ in range(3)]
    for c in range(3):
        ind=comp==c;tmp=A[:,ind]@Q[:,ind].T
        u,us,uss=[tmp@Bv.T for Bv in (B0,B1,B2)]
        # All values and first derivatives come from the genuine Cartesian first/second jets.
        # The shared derivative of the frame's radial derivative is fixed by this two-sided
        # nonuniform quadratic rule. The newly defined quintic, including its actual Gram,
        # is checked from its own output arrays.
        fss=np.gradient(Fs[c],k,axis=1,edge_order=2)
        for d,dt in enumerate((u[...,None]*F[c],
                               us[...,None]*F[c]+u[...,None]*Fs[c],
                               uss[...,None]*F[c]+2*us[...,None]*Fs[c]+u[...,None]*fss)):
            co=np.fft.rfft(dt,axis=0)/a.angles
            dl[d]+=np.concatenate((2*co[odd,:,0].real,-2*co[odd,:,1].imag,co[0:1,:,2].real,2*co[even,:,2].real),axis=0)
    old=data['jets'][:,:,[0,-1]].copy()
    for d in range(3):
        assert np.all(dl[d][:,0]==0)
        data['jets'][d]+=dl[d]
    assert np.array_equal(old[:,:,0],data['jets'][:,:,0])
    data['terminal_shoulder']=data['jets'][:,:,-1]*float(data['rs'])**np.arange(3)[:,None]
    assert all(np.count_nonzero(block[:,k<=kn[0]])==0 for block in dl)
    out=a.out.with_suffix('.npz');np.savez_compressed(out,**data)
    meta.update(arrays=sha(out),source=sha(Path(__file__)),prior=sha(a.cap),geometric_correction=sha(a.correction),angular_quadrature=a.angles,
                scope='Actual shared-jet Hermite chart after one fixed-material Cartesian tangent/normal correction; the interior cap is unchanged below the fitted support and this unconstrained trial proposes its own new rim.')
    a.out.write_text(json.dumps(meta,indent=2)+'\n');print(sha(out))

if __name__=='__main__':main()
