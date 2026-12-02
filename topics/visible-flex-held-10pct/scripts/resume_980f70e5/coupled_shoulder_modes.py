"""Turn actual same-profile tensor secants or native full-height variations into C2 shell corrections."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BPoly
from cartesian_band_domain import sha,read


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for x in ('band','tensor','fixed','out'):p.add_argument('--'+x,type=Path,required=True)
    q=p.add_mutually_exclusive_group(required=True);q.add_argument('--other',type=Path);q.add_argument('--directions',type=Path)
    p.add_argument('--core',type=Path);p.add_argument('--taper-width',type=float,default=.25);a=p.parse_args();parent=read(a.band.with_suffix('.json'));assert parent['arrays']==sha(a.band) and parent['tensor']==sha(a.tensor) and parent['fixed_target']==sha(a.fixed)
    with np.load(a.band) as z:th=z['theta'];th=th[:len(th)//4+1];s=z['knots'];assert len(s)>241
    with np.load(a.tensor) as z:k=z['knots'];jj=z['jets'];odd=z['odd'];even=z['even'];width=float(z['lift_width']);end=z['physical_end'].item();target=[z[x] for x in ('physical_peak','turn_caps','chart_warp','physical_end')]
    assert (s[0]>width or (s[0]==0 and a.core)) and s[-1]==end
    spectra=[np.r_[odd],np.r_[odd],np.r_[0,even]];sels=[slice(0,len(odd)),slice(len(odd),2*len(odd)),slice(2*len(odd),None)]
    source={};modes=[];jgrid=np.array([np.where(k==x)[0][0] for x in s]);assert np.all(np.diff(jgrid)==1)
    if a.other:
        d=read(a.other.with_name('tensor-binding.json'));assert d['tensor_sha256']==sha(a.other) and sha(a.other.with_name('fixed-target.json'))==sha(a.fixed)
        with np.load(a.other) as z:
            assert all(np.array_equal(z[x],y) for x,y in zip(('physical_peak','turn_caps','chart_warp','physical_end'),target,strict=True)) and np.array_equal(z['odd'],odd) and np.array_equal(z['even'],even)
            donor=BPoly.from_derivatives(z['knots'],z['jets'].transpose(2,0,1));diff=np.stack([donor(s,j).T for j in range(3)])-jj[:,:,jgrid]
        denom=float(np.max(abs(diff[0,:,-1])));assert denom>0;modes.append(diff/denom);source=dict(donor=sha(a.other),donor_binding=sha(a.other.with_name('tensor-binding.json')),donor_fixed_target=sha(a.other.with_name('fixed-target.json')),unit_scale=denom)
    else:
        src=read(a.directions.with_suffix('.json'));assert sha(a.directions)==src['arrays'] and src['tensor']==sha(a.tensor)
        with np.load(a.directions) as z:
            assert np.array_equal(z['knots'],k) and np.array_equal(z['odd'],odd) and np.array_equal(z['even'],even)
            modes=list(z['cartesian_jets'][...,jgrid]);source=dict(node_directions=src['directions'],physical_directions=sha(a.directions),physical_indices=src['height_indices'])
    if a.core:
        assert a.directions and s[0]==0
        crec=read(a.core.with_suffix('.json'));assert crec['arrays']==sha(a.core) and crec['returned_tensor']==sha(a.directions)
        with np.load(a.core) as z:core=z['coefficients'];ck=z['frequencies'];dc=z['coefficient_dH']
        with np.load(a.tensor) as z:e0=z['chart_E0'].item();assert z['chart_Epp'].item()==0
        source['initial_core']=sha(a.core)
    AZ={}
    for j in range(3):
        for c,freq in enumerate(spectra):
            ang=np.outer(th,freq)+(j-int(c==1))*np.pi/2;AZ[j,c]=np.cos(ang)*freq**j
    x=(s-s[0])/a.taper_width;T=np.clip(x,0,1);b=T**3*(10-15*T+6*T*T);bp=30*T*T*(1-T)**2/a.taper_width;bpp=60*T*(1-T)*(1-2*T)/a.taper_width**2
    if a.core:b[:]=1.;bp[:]=0.;bpp[:]=0.
    cut=s[-241];P=BPoly.from_derivatives([cut,s[-1]],[np.zeros((3,3)),np.eye(3)]);inside=s>=cut
    def basis(j):
        out=np.zeros((len(s),3));out[inside]=P(s[inside],j);return out
    lhs=np.stack([basis(i) for i in range(3)]);result={}
    for kk,jj0 in enumerate(modes):
        f={}
        for order in range(3):
            for ang in range(3):f[order,ang]=np.stack([AZ[ang,c]@jj0[order,ss] for c,ss in enumerate(sels)],axis=-1)
        if a.core:
            from physical_center_jet import lift
            basecopy={k:a[:,0].copy() for k,a in f.items()}
            lift(s,width,f,lambda i,j:basecopy[i,j],ck,core,e0,th,dc[:,kk])
        fields={}
        for (der,ang),name in [((0,0),'v'),((1,0),'ds'),((0,1),'dt'),((2,0),'dss'),((1,1),'dst'),((0,2),'dtt')]:
            raw=b[None,:,None]*f[der,ang]
            if der:raw+=der*bp[None,:,None]*f[der-1,ang]
            if der==2:raw+=bpp[None,:,None]*f[0,ang]
            terminal=np.stack([f[j,ang][:,-1] for j in range(3)],1)
            raw-=np.einsum('rj,tjc->trc',lhs[der],terminal)
            assert np.max(abs(raw[:,-1]))<1e-9
            if not a.core:assert np.max(abs(raw[:,0]))<1e-9
            elif der:assert np.max(abs(raw[:,0]))<1e-8
            else:assert np.max(abs(raw[:,0,2]))<1e-10
            fields[name]=raw
        for key,row in fields.items():result.setdefault(key,[]).append(row)
    raw=a.out.with_suffix('.npz');a.out.parent.mkdir(parents=True,exist_ok=True);np.savez_compressed(raw,theta=th,knots=s,**{k:np.stack(rows,2) for k,rows in result.items()});r=dict(source=sha(Path(__file__)),band=sha(a.band),arrays=sha(raw),tensor=sha(a.tensor),fixed_target=sha(a.fixed),interior_taper_start=float(s[0]),interior_taper_width=a.taper_width,outer_hermite_spans=240,**source,scope='Same-shoulder-metric Cartesian test corrections with zero full boundary two-jets at the shoulder inner support and cap rim. Fields plus original closed family define the candidate without any change in the original g.')
    a.out.write_text(json.dumps(r,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
