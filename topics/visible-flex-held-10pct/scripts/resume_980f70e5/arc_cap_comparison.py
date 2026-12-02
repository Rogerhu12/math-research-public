"""Contrast an actual old-rim spectral witness with a complete fixed-metric bound on the changed cap."""
import argparse,json,math
from fractions import Fraction as F
from pathlib import Path
import mpmath as mp
import numpy as np
from arc_port_jet import sha


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('old-shoulder','old-cap','new-cap','field','spectrum','out'):p.add_argument('--'+k,required=True,type=Path)
    a=p.parse_args();M=mp.iv;M.dps=85
    def iv(x):return M.mpf(x.numerator)/x.denominator
    def read(v):return json.loads(v.read_bytes())
    with np.load(a.old_shoulder) as src,np.load(a.old_cap) as cap,np.load(a.field) as fd:
        J=src['jets'][:,:,-1];odd=src['odd'];even=src['even']
        assert np.array_equal(J,cap['terminal_shoulder'])
        rs=F(cap['rs'].item());R=iv(F(fd['R'].item()));W=iv(F(fd['W'].item()))
    g=read(a.new_cap.with_suffix('.json'));s=read(a.spectrum)
    assert g['fixed_metric']==s['metric']==read(a.old_cap.with_suffix('.json'))['fixed_metric']
    assert g['field']==sha(a.field) and g['arrays']==s['cap']==sha(a.new_cap)
    th=M.pi*13/32;n=len(odd)
    def jet(rad,ang):
        row=[iv(F(x)/rs**rad) for x in J[rad]]
        digs=[]
        for comp,(ks,cs) in enumerate(zip((odd,odd,[0,*even]),(row[:n],row[n:2*n],row[2*n:]))):
            tot=M.mpf(0)
            for k,v in zip(ks,cs):
                k=int(k)
                if comp==1:val=k*M.cos(k*th) if ang else M.sin(k*th)
                else:val=-k*M.sin(k*th) if ang else M.cos(k*th)
                tot+=v*val
            digs.append(tot)
        return digs
    v,t=jet(1,0),jet(0,1)
    dot=lambda x,y:sum(a*b for a,b in zip(x,y))
    E=1+W*W;A=dot(v,v)/E-1;B=dot(v,t)/(M.sqrt(E)*R);C=dot(t,t)/R**2-1
    mean=(A+C)/2;dif=M.sqrt(((A-C)/2)**2+B**2)
    lo=max(math.nextafter(float(abs(z).a),-math.inf) for z in (mean-dif,mean+dif))
    hi=max(math.nextafter(float(abs(z).b),math.inf) for z in (mean-dif,mean+dif))
    new=s['whole_continuous_cap_metric']
    ans=dict(source=sha(Path(__file__)),old_shoulder=sha(a.old_shoulder),old_cap=sha(a.old_cap),new_cap=sha(a.new_cap),
             new_cap_spectrum=sha(a.spectrum),fixed_metric=s['metric'],angle='13*pi/32',old_boundary_norm=[lo,hi],
             new_whole_cap_bound=new,decreased=(new<lo),guaranteed_factor=math.nextafter(new/lo,math.inf))
    a.out.write_text(json.dumps(ans,indent=2)+'\n');print(ans)

if __name__=='__main__':main()
