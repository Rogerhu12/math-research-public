"""Pay all signed Fourier/physical Gram rows on the new shoulder, including the full former collar."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from coupled_prefix_metric import upper,powers
from cartesian_band_domain import read,sha
from geometry_f9f458c8_q20_metric_algebra import numerators,iv_column,restrict_power,affine
from interval_tail_metric import add, rational_interval
from interval_prefix_metric import polynomial_l1_range
from cartesian_rim_registration import table
from tensor_interval_geometry import mul,sub,exact,up,dn
from coupled_cap_metric import field


def hull(a):
    degree=a[0].shape[0]-1
    controls=[]
    for k in range(degree+1):
        v=exact(np.zeros(a[0].shape[1]))
        for j in range(k+1):
            weight=rational_interval(F(math.comb(k,j),math.comb(degree,j)))
            v=add(v,mul((a[0][j],a[1][j]),weight))
        controls.append(v)
    return np.min([x[0] for x in controls],axis=0),np.max([x[1] for x in controls],axis=0)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('tensor','original','physical','center','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--quarter',type=int,default=384);p.add_argument('--start',type=int);p.add_argument('--stop',type=int)
    a=p.parse_args();meta=read(a.tensor.with_suffix('.json'));base=read(a.physical);core=read(a.center)
    assert sha(a.tensor)==meta['arrays']==core['sources']['tensor'] and sha(a.original)==meta['original']
    assert base['physical_metric_transfer_paid'] and core['center']['validated_inverse_brackets']==512
    with np.load(a.tensor) as z,np.load(a.original) as study:
        for name in ('knots','radius_jets','chart_E0','chart_Epp','chart_warp','physical_end','lift_width'):assert np.array_equal(z[name],study[name])
        k=z['knots'];J=z['jets'];rad=z['radius_jets'];end=F(z['physical_end'].item());e=F(z['chart_warp'].item())
        width=F(z['lift_width'].item());odd=z['odd'];even=z['even']
    norm=[[F(v) for v in row] for row in core['center']['full_circle_norms']]
    centers=sum(x*y for x,y in zip([F(15,8)/width,F(2),width/4],norm[0]))
    centert=sum(x*y for x,y in zip([F(1),F(2,5)*width,width**2/20],norm[1]))
    cb=table(a.quarter);ct=cb(2,0);bank={}
    def trigs(n,kind):
        if (n,kind) not in bank:
            fr=2*(np.arange(n)-n//2)
            bank[n,kind]=tuple(np.stack(t) for t in zip(*[cb(int(f),kind) for f in fr]))
        return bank[n,kind]
    first=0 if a.start is None else a.start;stop=len(k)-1 if a.stop is None else a.stop;maxall=F(0);worst=None
    for i in range(first,stop):
        start,end0=F(k[i]),F(k[i+1]);h=end0-start
        cart=powers(k[i:i+2],J[:,:,i:i+2]);rp=powers(k[i:i+2],rad[:,:,i:i+2])
        cuts=sorted(set([start,end0]+[x for x in (3*end/4,width) if start<x<end0]))
        for lo,hi in zip(cuts,cuts[1:]):
            a0=(lo-start)/h;dh=(hi-lo)/h
            input=restrict_power(cart,a0,dh);r=restrict_power(rp,a0,dh)
            phase=[e] if hi<=3*end/4 else [e*x for x in affine([1,0,0,-10,15,-6],4*lo/end-3,4*(hi-lo)/end)]
            n=numerators(input,iv_column(phase),r,hi-lo,odd,even)[:3]
            bounds=[]
            for arr,kind in zip(n,[0,1,0]):
                b=hull(arr);result=field(tuple(v[:,None] for v in b),trigs(len(b[0]),kind))
                bounds.append(np.maximum(abs(result[0]),abs(result[1]))[0])
            ar,br,cr=bounds
            rmin=F(float(hull(r)[0][0]))
            ebox=hull(iv_column(phase))
            lowrho=sub(exact(1.),mul(ebox,ct))[0];assert np.min(lowrho)>0 and rmin>0
            minr=dn(float(rmin));scale=dn(lowrho*lowrho)
            red=up(np.maximum(up(ar+up(br/minr)),up(up(cr/dn(minr**2))+up(br/minr)))/scale)
            u=F(float(red.max()))
            if lo<width:
                assert len(phase)==1
                lift=centers+centert/(rmin*(1-abs(e)))
                u+=2*(1+u)*lift+lift**2
            u=u*F(base['metric_transfer_norm_upper'])+F(base['diagonal_metric_difference_upper'])
            if u>maxall:maxall=u;worst=[i,int(np.argmax(red))]
        if (i+1-first)%60==0:print(i+1,upper(maxall),flush=True)
    out=dict(source=sha(Path(__file__)),tensor=sha(a.tensor),original=sha(a.original),physical_transfer=sha(a.physical),analytic_center=sha(a.center),
             fixed_metric=meta['metric'],spans=[first,stop],quarter=a.quarter,worst=worst,
             continuous_original_Gram_upper=upper(maxall),entire_shoulder=(first==0 and stop==len(k)-1),within_threshold=maxall<F(1,10**6))
    a.out.write_text(json.dumps(out,indent=2)+'\n');print(out['continuous_original_Gram_upper'],worst)


if __name__=='__main__':main()
