"""Actual positive-region jet groups from the immutable R608 candidate tape."""
import hashlib,json,sys
from pathlib import Path
import numpy as np

def one(root,name):
    hits=list(root.rglob(name))
    if len(hits)!=1:raise ValueError((name,len(hits)))
    return hits[0]
def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def run(root,notes,out):
    tape=one(root,'candidate-slot-comparison.npz')
    if sha(tape)!='6aaa234a831c20fa327dfacb99c3ddb9dc194c4b10890e8b663fbf1d56f7c2f6':
        raise ValueError('different R608 physical candidate')
    allowance=one(root,'jet-allowance.json')
    rows=np.array(json.loads(allowance.read_text()),float)
    if rows.shape!=(582,10):raise ValueError('incomplete coefficient partition')
    with np.load(tape,allow_pickle=False) as f:
        nodes=f['nodes'];actual=f['ratio'];smooth=f['smoothHssRatio']
        narrow=f['integratedCollarHss'];caps=f['integratedCapHss']
    if nodes.shape!=(4120,) or actual.shape!=(4119,6):raise ValueError('wrong material mesh')
    if np.any(actual<0) or np.any(smooth<0):raise ValueError('unsigned upper bound')
    md=json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    groups=np.array(md['groups'])
    end=11.969690529955187
    # Contains both true roots for the entire explicit R608 parameter window.
    positives=[(0.,4.671418214869),(6.230920331054,end)]
    def bounds(l,r,side,use_smooth):
        l=max(l,positives[side][0]);r=min(r,positives[side][1])
        ans=np.zeros(6)
        if r<=l:return ans
        cover=l
        for i in np.flatnonzero((nodes[:-1]<r)&(nodes[1:]>l)):
            a=max(l,nodes[i]);b=min(r,nodes[i+1])
            if a>cover+1e-12:raise ValueError('missing original physical element')
            cover=max(cover,b)
            jj=np.flatnonzero((rows[:,0]<b)&(rows[:,1]>a))
            if len(jj)==0:raise ValueError('no allowance over an actual element')
            cuts=np.unique(np.r_[a,b,rows[jj,0],rows[jj,1]])
            cuts=cuts[(cuts>=a)&(cuts<=b)]
            for c,d in zip(cuts[:-1],cuts[1:]):
                keep=jj[(rows[jj,0]<=c)&(rows[jj,1]>=d)]
                if len(keep)==0:raise ValueError('uncovered allowance subinterval')
                v=actual[i].copy()
                if use_smooth:v[3]=smooth[i]
                # Every selected allowance individually bounds this point
                # after multiplication by the saved elementwise maximum ratio.
                a6=np.min(rows[keep,2:8],axis=0)
                ans=np.maximum(ans,v*a6*(1+1e-7)+1e-140)
        if cover<r-1e-12:raise ValueError('incomplete positive region')
        return ans
    modes={}
    for smooth_flag in (False,True):
        middle=np.zeros((96,6))
        polar=[]
        for side in (0,1):
            for i in range(96):
                middle[i]=np.maximum(middle[i],bounds(groups[i],groups[i+1],side,smooth_flag))
            h=(3.0599999999 if side else 2.3999999999)/240
            polar.append([bounds(end-(i+1)*h if side else i*h,end-i*h if side else (i+1)*h,side,smooth_flag).tolist() for i in range(240)])
        modes['regular' if smooth_flag else 'actual']={'jets':middle.tolist(),'s':polar[0],'n':polar[1]}
    masses=[]
    for l,r in positives:
        mask=(nodes[:-1]<r)&(nodes[1:]>l)
        masses.append({'narrowHssIntegral':float(narrow[mask].sum()*(1+1e-7)+1e-140),
                       'polarHssIntegral':float(caps[mask].sum()*(1+1e-7)+1e-140),
                       'elements':int(mask.sum())})
    result={'scope':'R607 actual complete positive branches; full R608 |xi|<=1.715474e-7 window',
        'candidateSHA256':sha(tape),'allowanceSHA256':sha(allowance),
        'positiveIntervals':positives,'modes':modes,'supportedHessianMasses':masses}
    out.write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('R607_POSITIVE_INPUT',json.dumps({'sha256':sha(out),'masses':masses,'allowanceSHA256':sha(allowance)}),flush=True)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
