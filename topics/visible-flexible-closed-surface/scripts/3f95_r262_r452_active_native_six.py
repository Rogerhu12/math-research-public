"""Stream certified native R452 six-jets in the actual corotating material cells.

The caller supplies material x endpoints as rational strings and azimuth cell
indices. No physical controls, intervals or per-cell outputs are published.
"""
import argparse
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import module_from_spec,spec_from_file_location
import json
from pathlib import Path
import numpy as np


def module(name):
    path=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,path)
    obj=module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj


G=module('3f95_r262_actual_r447_exterior_geometry')
B,M,T,S,I,rat=G.B,G.M,G.T,G.S,G.I,G.rat
FIELD='8ac9e49a0b6ce3a146817e7a418dd76bacf3f397897d4b31f7d9825e51a65e4a'
ARCHIVE='ad723dcf526ca963ad34e5c0d4090e916e42d93f0922e2bdd4dc40d4446d13e0'
FAMILY='0d57aa078722ddc8b0f5c5e89859d3dfbf16a02efdbdd091d932ac515743f0ad'


class Exterior:
    def __init__(self,archive,arc=16000):
        if sha256(Path(archive).read_bytes()).hexdigest()!=ARCHIVE:raise ValueError('not the R452 exterior archive')
        self.c=T.Coeff(archive,arc);M.exact_at(self.c.arc)
        if self.c.sha!=FIELD:raise ValueError('not the fitted R452 coefficients')
        self.root=S.F.Bound()
        self.angle=None
        self.az=None

    def one(self,j,x,half,n):
        lo,hi=map(Q,x)
        if not 0<=lo<=hi<=1 or j not in (0,1,4,5) or half not in (0,1) or n<8:
            raise ValueError('invalid original material cell')
        dv={0:Q(-1),1:Q(-6,5),4:Q(6,5),5:Q(1)}[j]
        v0={0:Q(1),1:Q(1),4:Q(-1,5),5:Q(0)}[j]
        left,right=sorted((v0+dv*lo,v0+dv*hi))
        if not 0<=left<=right<=1:raise ValueError('split the flat at physical r=1.02 first')
        cuts=sorted({left,right}|{k for k in (S.d,Q(21,100),Q(706,1000),Q(906,1000)) if left<k<right})
        subs=[(left,right)] if left==right else list(zip(cuts,cuts[1:]))
        if self.angle!=(half,n):
            self.az=T.angle_table(n,self.c.ks,half,0)
            self.cs,self.sn=[S.D.trig_table(n,3,flag)*((-1)**(3*half)) for flag in (True,False)]
            self.angle=(half,n)
        cn,sn=self.cs,self.sn
        flat=j in (1,4);upper=j in (0,1);parts=[]
        for a,b in subs:
            sub=[(a,b)];v=S.rows([S.box(a,b)])
            phys=M.parts(self.root,sub,upper,flat,b<=S.d)
            r,rv,rvv,z,zv,zvv,B0,B1,B2,C0,C1,C2=phys
            e=rat(S.eps)
            original=((r-3*e*B0*cn,e*B0*sn,z+e*C0*cn),
                (rv-3*e*B1*cn,e*B1*sn,zv+e*C1*cn),
                (8*e*B0*sn,r,-3*e*C0*sn),(rvv-3*e*B2*cn,e*B2*sn,zvv+e*C2*cn),
                (8*e*B1*sn,rv,-3*e*C1*sn),(24*e*B0*cn-r,8*e*B0*sn,-9*e*C0*cn))
            first=B.physical(B.extra(phys,v,flat,b<=Q(21,100),a>=Q(706,1000) and b<=Q(906,1000)),cn,sn)
            second=T.jets(self.c.params(sub,phys,upper,flat),self.az)
            factors=(Q(1),dv,Q(1),dv*dv,dv,Q(1))
            jets=[]
            for native,seed,delta,factor in zip(original,first,second,factors):
                full=B.H.plus(B.H.plus(native,seed),delta)
                jets.append([value*rat(factor) for value in full])
            parts.append(jets)
        result=[]
        for k in range(6):
            slot=[]
            for d in range(3):
                low,high=[],[]
                for jet in parts:
                    val=jet[k][d]
                    low.append(np.broadcast_to(val.l,(1,n))[0])
                    high.append(np.broadcast_to(val.h,(1,n))[0])
                slot.append(I(np.min(low,axis=0),np.max(high,axis=0)))
            result.append(slot)
        return result


def write(exterior,requests,out):
    with Path(out).open('w') as target:
        for request in requests:
            j=int(request['j']);x=list(map(Q,request['x']))
            n=int(request['n']);half=int(request['half'])
            jets=exterior.one(j,x,half,n)
            for idx in request['indices']:
                if not 0<=idx<n:raise ValueError('azimuth index out of range')
                enc=[[[float(value.l[idx]),float(value.h[idx])] for value in slot] for slot in jets]
                row=dict(j=j,x=[str(v) for v in x],half=half,n=n,i=idx,
                         native=FAMILY,archive=ARCHIVE,field=FIELD,corotating_rate=1,six=enc)
                target.write(json.dumps(row,separators=(',',':'),allow_nan=False)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for key in ('exterior','requests','output'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--arc',type=int,default=16000)
    a=p.parse_args()
    write(Exterior(a.exterior,a.arc),json.loads(a.requests.read_text()),a.output)
