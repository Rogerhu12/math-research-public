"""Price local zero-node lifts of the selected signed physical response.

This reads the R581 mother stream and the existing response. The older
certificate supplies the independent nodal, gauge, and boundary prices.
"""
from pathlib import Path
import hashlib,json,sys
import numpy as np

here=Path(__file__).resolve().parent
area=Path(sys.argv[1]).resolve()
role=sys.argv[2]
edgefile=area/(role+'.log')
verified=json.loads(next(l.split('MATERIAL47_CERTIFICATE ',1)[1] for l in edgefile.read_text().splitlines() if 'MATERIAL47_CERTIFICATE ' in l))
if verified['kind']!=role or verified['sha']!=hashlib.sha256((area/(role+'.bin')).read_bytes()).hexdigest():
    raise ValueError('original response identity')
rates=np.load(area/'local-rates.npy')
if rates.shape!=(19601,8) or not np.all(np.isfinite(rates)) or np.any(rates<=0):
    raise ValueError('seven input bands and the inverse derivative')
sector=np.array([0,1,3,7,15,24,46])
def build(base):
    class Measure(base):
        def __init__(self,grid,j):
            super().__init__(grid,j)
            self.weak=np.zeros((len(grid)-1,len(j)))
        def add_piece(self,b,p,q,first,last,ix,tx):
            up=np.asarray(p.e)[:,:,0];uq=np.asarray(q.e)[:,:,0]
            np.add.at(self.weak,ix,(last-first)[:,None]*(up*up/self.nu+uq*uq/(self.nu*self.om)))
            super().add_piece(b,p,q,first,last,ix,tx)
        def report(self):
            h=np.diff(self.grid)
            av=np.zeros_like(self.weak)
            for ix,hp,mid,var,er in self.zero_parts:
                np.add.at(av,ix,hp[:,None]*mid)
            av/=h[:,None] # any fixed constant bounds projection off the cell average
            v=np.zeros_like(av);err=np.zeros_like(av)
            for ix,hp,mid,var,er in self.zero_parts:
                np.add.at(v,ix,hp[:,None]*((mid-av[ix])**2+var)/self.nu)
                np.add.at(err,ix,hp[:,None]*((er+2e-12*(np.abs(mid)+np.abs(av[ix])))**2)/self.nu)
            groups=[]
            lo=0
            for hi in sector:
                sl=slice(lo,hi+1);lo=hi+1
                hh=np.sqrt(1+(h*np.sqrt(1+9*hi*hi)/3.14159265358979)**2)*(1+2e-13)
                z=np.sqrt(np.sum(v[:,sl],axis=1))+np.sqrt(np.sum(err[:,sl],axis=1))+hh*np.sqrt(np.sum(self.weak[:,sl],axis=1))
                groups.append(z*(1+4e-11)+1e-225)
            groups=np.stack(groups,axis=1)
            rem=np.linalg.norm(np.sum(groups*rates[:,1:],axis=1))*(1+4e-11)+1e-210
            wn=1.000461*np.linalg.norm(rates[:,:1]*groups)*(1+4e-11)+1e-210
            first=verified['trial'];nodal=verified['nodal']
            eta_remainder=1.000461*4.283e-8*abs(verified['coordinates'][0])
            cost=wn+209199*(1.000461*nodal+rem+eta_remainder+1.60320e-7*(first+wn))
            print('GRADED_MATERIAL47_RESPONSE',json.dumps(dict(state=verified['state'],role=role,
                sha=verified['sha'],nodal=nodal,trial=first,lift=wn,weighted=rem,
                bySector=np.linalg.norm(groups,axis=0).tolist(),error=cost*(1+4e-11),
                bare=(first+cost)*(1+4e-11)),separators=(',',':')))
    return Measure
fn=here/'2026-12-07-e68bc6c3-R580-material47-response-certification.py'
code=fn.read_text().split('sg=np.array(')[0]
old="measure=scope['SplitResidual'](grid,j)"
if code.count(old)!=1: raise ValueError('reference zero-node measurement changed')
code=code.replace(old,"measure=build(scope['SplitResidual'])(grid,j)")
scope=dict(globals(),__file__=str(fn))
exec(compile(code+'\nmeasure.report()\n',str(fn),'exec'),scope)
