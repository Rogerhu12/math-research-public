"""Build a finite Hermite annulus from one spatial propagation at a chosen actual laboratory Fourier degree."""
import argparse,json
from pathlib import Path
import numpy as np
from cartesian_band_domain import sha,read

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('arc','flow','out'):p.add_argument('--'+k,required=True,type=Path)
    p.add_argument('--lab',type=int,required=True)
    p.add_argument('--radial',type=int,choices=(1,2),default=1)
    a=p.parse_args();meta=read(a.arc.with_suffix('.json'));flow=read(a.flow.with_suffix('.json'))
    assert meta['arrays']==flow['rim']==sha(a.arc) and flow['arrays']==sha(a.flow)
    with np.load(a.arc) as orig,np.load(a.flow) as data:
        base=orig['knots'];k=data['knots'];J=data['jets'];m=len(data['odd']);n=len(orig['odd']);lab=a.lab
        low=base[base>=k[0]];assert low[0]==k[0] and low[-1]==k[-1] and n<=lab<=m
        if a.radial==1:r=low
        else:r=np.unique(np.r_[low,(low[:-2]+np.diff(low)[:-1]/2)])
        pos=np.searchsorted(k,r);assert np.array_equal(k[pos],r)
        jj=np.concatenate((J[:,:lab,pos],J[:,m:m+lab,pos],J[:,2*m:2*m+lab+1,pos]),axis=1)
        def pad(X):
            out=np.zeros((3,3*lab+1));out[:,:n]=X[:,:n];out[:,lab:lab+n]=X[:,n:2*n];out[:,2*lab:2*lab+n+1]=X[:,2*n:];return out
        jj[:,:,-1]=pad(orig['jets'][:,:,-1]);term=pad(orig['terminal_shoulder'])
        raw=a.out.with_suffix('.npz');np.savez_compressed(raw,knots=r,jets=jj,odd=data['odd'][:lab],even=data['even'][:lab],rs=orig['rs'],terminal_shoulder=term)
    ans={**meta,'source':sha(Path(__file__)),'arrays':sha(raw),'arc':sha(a.arc),'flow':sha(a.flow),'lab':lab,'radial':a.radial,'lower_radius':float(r[0]),'scope':'Only the stated material annulus; terminal physical jets include the exact shoulder division.'}
    a.out.write_text(json.dumps(ans,indent=2)+'\n')
if __name__=='__main__':main()
