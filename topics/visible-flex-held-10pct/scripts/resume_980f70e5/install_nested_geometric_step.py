"""Install a normal/tangent correction as a shared-jet Cartesian Hermite field on the actual fixed-material shoulder."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from arc_port_jet import sha
from geometric_gram_step import frames
from physical_center_jet import lift
from readback_closed_step import eval_field
from smallcut_c2_representative import SharedJetQuintic


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('shoulder','correction','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--angles',type=int,default=640);p.add_argument('--near-edge',type=float,default=.20)
    a=p.parse_args()
    meta=json.loads(a.shoulder.with_suffix('.json').read_bytes())
    assert meta['arrays']==sha(a.shoulder)
    with np.load(a.shoulder) as z:data={k:z[k] for k in z.files}
    with np.load(a.correction) as z:
        assert z['shoulder'].item()==sha(a.shoulder)
        Q=z['coeff'];kn=z['knots'];comp=z['components'];freq=z['frequencies']
    oldk=data['knots'];odd=data['odd'];even=data['even']
    # Preserve every original knot and add genuine radial degrees of freedom on the sharp port collar.
    middle=(oldk[:-1]+oldk[1:])/2
    added=list(middle[middle>oldk[-1]-a.near_edge]);current=np.sort(np.r_[oldk,added])
    for value in np.unique(kn):
        if np.min(abs(current-value))>1e-6:added.append(value)
    k=np.sort(np.r_[oldk,added]);assert np.all(np.diff(k)>0)
    oldidx=np.searchsorted(k,oldk);assert np.array_equal(k[oldidx],oldk)
    data['knots']=k
    assert kn[0]==k[0] and kn[-1]==k[-1] and a.angles>3*max(odd[-1],even[-1]) and a.angles%4==0
    rep=SharedJetQuintic(oldk,data['jets'])
    for key in ('jets','radius_jets'):
        old=data[key];poly=SharedJetQuintic(oldk,old)
        data[key]=np.stack([poly(k,i) for i in range(3)])
        data[key][:,:,oldidx]=old
    th=np.arange(a.angles)*2*np.pi/a.angles
    fn=lambda rad,i,j:eval_field(rep,rad,i,th,odd,even,False,j)
    X={(i,j):fn(k,i,j) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))}
    lift(k,float(data['lift_width']),X,lambda i,j:fn(k[:1],i,j)[:,0],data['core_frequencies'],data['core_coefficients'],float(data['chart_E0']),th)
    F,Fs,_=frames(X[1,0],X[0,1],X[2,0],X[1,1],X[0,2]);del X
    B=BSpline(kn,np.eye(len(kn)-6),5)
    B0,B1,B2=[B(k,d)[:,3:-3] for d in range(3)]
    q=np.outer(th,freq);A=np.where(comp[None,:]==1,np.sin(q),np.cos(q))
    dl=[np.zeros((len(odd)*2+len(even)+1,len(k))) for _ in range(3)]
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
        assert np.all(dl[d][:,[0,-1]]==0)
        data['jets'][d]+=dl[d]
    assert np.array_equal(old,data['jets'][:,:,[0,-1]])
    out=a.out.with_suffix('.npz');np.savez_compressed(out,**data)
    meta.update(arrays=sha(out),source=sha(Path(__file__)),prior=sha(a.shoulder),geometric_correction=sha(a.correction),angular_quadrature=a.angles,
                nested_original_knots=len(oldk),nested_actual_knots=len(k),scope='Actual shared-jet Hermite chart after one fixed-material Cartesian tangent/normal correction; center and common rim two-jets remain exactly clamped.')
    a.out.write_text(json.dumps(meta,indent=2)+'\n');print(sha(out))

if __name__=='__main__':main()
