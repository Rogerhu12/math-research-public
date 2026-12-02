"""Certify only the complete physical inner shoulder through its recorded analytic-cone cut.

The source shoulder keeps an auxiliary right-hand continuation for its saved
C2 chart. That continuation is not part of the domain certified here. The
original target and the field-specific analytic-center certificate are required.
"""
import argparse,json,math,sys
from pathlib import Path
from fractions import Fraction as F
import numpy as np
import tensor_interval_geometry as I
from coupled_prefix_metric import upper,powers
from cartesian_band_domain import sha,read
from geometry_f9f458c8_q20_metric_algebra import numerators,iv_column,restrict_power,affine
from interval_tail_metric import rational_interval
from cartesian_rim_registration import table
from coupled_cap_metric import field


def controls(a):
    n=a[0].shape[0]-1;result=[]
    for k in range(n+1):
        v=I.exact(np.zeros(a[0].shape[1]))
        for j in range(k+1):
            v=I.add(v,I.mul((a[0][j],a[1][j]),rational_interval(F(math.comb(k,j),math.comb(n,j)))))
        result.append(v)
    return I.stack(result)


def halves(B):
    rows=list(zip(*B));left=[rows[0]];right=[rows[-1]]
    while len(rows)>1:
        rows=[I.scale(I.add(v,w),.5) for v,w in zip(rows,rows[1:])];left.append(rows[0]);right.append(rows[-1])
    return I.stack(left),I.stack(right[::-1])


def hull(B):return B[0].min(axis=0),B[1].max(axis=0)


def norm(A,B,C):
    b=np.maximum(abs(B[0]),abs(B[1]));answer=[]
    for x,z in ((A[1],C[1]),(-A[0],-C[0])):
        a=I.exact(x);c=I.exact(z)
        t=I.scale(I.add(a,c),.5)
        d=I.sqrt(I.add(I.square(I.scale(I.sub(a,c),.5)),I.square(I.exact(b))))
        answer.append(I.add(t,d)[1])
    return np.maximum(*answer)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for key in ('tensor','original','physical','center','out'):ap.add_argument('--'+key,type=Path,required=True)
    ap.add_argument('--quarter',type=int,default=768);ap.add_argument('--goal',type=float,default=2e-7);ap.add_argument('--depth',type=int,default=3)
    ap.add_argument('--cut',type=float,default=1.5949426040405668)
    a=ap.parse_args();assert a.quarter>0 and a.depth>=0 and a.goal>0
    meta=read(a.tensor.with_suffix('.json'));phy=read(a.physical);cent=read(a.center)
    assert sha(a.tensor)==meta['arrays']==cent['sources']['tensor'] and sha(a.original)==meta['original']
    assert phy['physical_metric_transfer_paid'] and cent['center']['validated_inverse_brackets']==512
    assert a.cut==meta['inner_end']==meta['analytic_outer_cut']
    with np.load(a.tensor) as z,np.load(a.original) as y:
        for key in ('chart_E0','chart_Epp','chart_warp','physical_end','lift_width'):assert np.array_equal(z[key],y[key])
        k=z['knots'];J=z['jets'];origk=y['knots'];rad=y['radius_jets'];assert np.array_equal(z['knots'][np.searchsorted(z['knots'],origk)],origk)
        end=F(z['physical_end'].item());e=F(z['chart_warp'].item());width=F(z['lift_width'].item());odd=z['odd'];even=z['even']
    where=np.flatnonzero(k==a.cut);assert len(where)==1
    stop=int(where[0]);assert 0<stop<len(k)-1 and F(k[0])==0 and F(a.cut)>width
    assert np.all(np.diff(k)>0) and J.shape[2]==len(k)
    center=[[F(x) for x in t] for t in cent['center']['full_circle_norms']]
    ds=sum(x*y for x,y in zip([F(15,8)/width,F(2),width/4],center[0]))
    dt=sum(x*y for x,y in zip([F(1),F(2,5)*width,width**2/20],center[1]))
    cb=table(a.quarter);ct=cb(2,0);bank={}
    def trig(n,kind):
        if (n,kind) not in bank:
            bank[n,kind]=tuple(np.stack(t) for t in zip(*[cb(2*j,kind) for j in range(-(n//2),n//2+1)]))
        return bank[n,kind]
    modules={I.__name__,upper.__module__,powers.__module__,numerators.__module__,
             rational_interval.__module__,table.__module__,field.__module__}
    dependencies={name:sha(Path(sys.modules[name].__file__)) for name in sorted(modules)}
    signature=dict(source=sha(Path(__file__)),dependencies=dependencies,tensor=sha(a.tensor),original=sha(a.original),
                   physical=sha(a.physical),center=sha(a.center),quarter=a.quarter,
                   goal=float(a.goal).hex(),depth=a.depth,cut=float(a.cut).hex())
    checkpoint=a.out.with_suffix('.spans.json')
    paid=read(checkpoint) if checkpoint.exists() else dict(signature=signature,spans=[])
    assert paid['signature']==signature and len(paid['spans'])<=stop
    worst=None;allmax=F(0);leaves=0
    for i,row in enumerate(paid['spans']):
        assert row['span']==i and row['knots']==[float(k[i]).hex(),float(k[i+1]).hex()]
        bound=F(*map(int,row['upper_exact']));leaves+=row['leaves']
        if bound>allmax:allmax=bound;worst=row['worst']
    def save_checkpoint():
        tmp=checkpoint.with_suffix('.partial')
        tmp.write_text(json.dumps(paid,indent=2,allow_nan=False)+'\n')
        tmp.replace(checkpoint)
    for i in range(len(paid['spans']),stop):
        spanmax=F(0);spanworst=None;spanleaves=0
        s0,s1=F(k[i]),F(k[i+1]);h=s1-s0
        init=powers(k[i:i+2],J[:,:,i:i+2])
        idx=int(np.searchsorted(origk,k[i],side='right'))-1
        l,u=F(origk[idx]),F(origk[idx+1]);assert l<=s0<s1<=u
        parent=powers(origk[idx:idx+2],rad[:,:,idx:idx+2])
        radial=restrict_power(parent,(s0-l)/(u-l),(s1-s0)/(u-l))
        cuts=sorted(set([s0,s1]+[x for x in (3*end/4,width) if s0<x<s1]))
        for lo,hi in zip(cuts,cuts[1:]):
            v=(lo-s0)/h;w=(hi-lo)/h;x=restrict_power(init,v,w);r=restrict_power(radial,v,w)
            phase=[e] if hi<=3*end/4 else [e*z for z in affine([1,0,0,-10,15,-6],4*lo/end-3,4*(hi-lo)/end)]
            n=numerators(x,iv_column(phase),r,hi-lo,odd,even)[:3]
            allc=[controls(t) for t in (*n,r,iv_column(phase))]
            pending=[(allc,0)]
            while pending:
                inputs,depth=pending.pop();boxes=[hull(c) for c in inputs]
                A,B,C=[field(tuple(v[:,None] for v in pair),trig(len(pair[0]),kind)) for pair,kind in zip(boxes[:3],[0,1,0])]
                radius=boxes[3];assert radius[0][0]>0
                rho=I.sub(I.exact(1.),I.mul(boxes[4],ct));assert rho[0].min()>0
                spec=I.up(norm(A,I.div(B,radius),I.div(C,I.square(radius)))/I.square(rho)[0])
                g=F(float(spec.max()))
                if lo<width:
                    assert len(phase)==1
                    lift=ds+dt/(F(radius[0][0])*(1-abs(e)));g+=2*(1+g)*lift+lift**2
                g=g*F(phy['metric_transfer_norm_upper'])+F(phy['diagonal_metric_difference_upper'])
                if g>F(a.goal) and depth<a.depth:
                    children=list(zip(*[halves(c) for c in inputs]))
                    pending.extend((part,depth+1) for part in children)
                else:
                    spanleaves+=1
                    if g>spanmax:spanmax=g;spanworst=[i,int(np.argmax(spec)),depth]
        leaves+=spanleaves
        if spanmax>allmax:allmax=spanmax;worst=spanworst
        paid['spans'].append(dict(span=i,knots=[float(k[i]).hex(),float(k[i+1]).hex()],
             upper_exact=[str(spanmax.numerator),str(spanmax.denominator)],leaves=spanleaves,worst=spanworst))
        if (i+1)%10==0 or i+1==stop:save_checkpoint()
        if (i+1)%50==0 or i+1==stop:print(i+1,stop,upper(allmax),flush=True)
    assert len(paid['spans'])==stop
    out=dict(source=sha(Path(__file__)),dependencies=dependencies,tensor=sha(a.tensor),original=sha(a.original),physical=sha(a.physical),center=sha(a.center),
             fixed_metric=meta['metric'],complete_spans=stop,quarter=a.quarter,leaves=leaves,worst=worst,
             material_domain=[float(k[0]),float(k[stop])],material_cut_binary=float(k[stop]).hex(),
             original_knots_preserved=True,entire_recorded_inner_shoulder=True,entire_closed_surface=False,
             auxiliary_right_continuation_excluded=True,checkpoint=sha(checkpoint),
             full_physical_Gram_upper=upper(allmax),below_requested_goal=allmax<=F(a.goal))
    tmp=a.out.with_suffix('.partial');tmp.write_text(json.dumps(out,indent=2,allow_nan=False)+'\n');tmp.replace(a.out)
    print(out['full_physical_Gram_upper'])


if __name__=='__main__':main()
