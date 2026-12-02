"""Complete two-latitude, two-parameter interval evaluation with five genuine time fibers."""
import argparse
from copy import copy
from fractions import Fraction as Q
import importlib
import json
import math
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np

P=importlib.import_module('2026-12-02-2f975-fixed-c3-two-parameter-ring-proof')
M=importlib.import_module('2026-12-02-2f975-fixed-c3-five-time-columns')

class Circle(P.Circle):
    def __init__(self,f,native,ref,over,arc,temp):
        first=copy(f);first.c=np.concatenate((f.c[0],f.c[1]),axis=1)
        super().__init__(first,native,ref,over,arc,temp)
        self.f=f;s=f.s;phy=f.phy;n=phy.n
        for fiber in f.c[2:]:
            for group in (fiber[:,:n],np.column_stack((np.zeros(len(fiber)),fiber[:,n:]))):
                work=np.zeros((s.nr,n));work[f.ix]=group
                path=temp/f'part-{len(self.parts)}.npz'
                np.savez(path,c=phy.pack(work),spans=s.spans,ks=s.ks,equator_multiplicity=3,eps=f.m.eps,roots=f.m.bs)
                self.parts.append(P.K.Local(path,self.ar))
    def row(self,upper,prep,idx,n):
        ph,pars=prep
        base,a,b,cw,sw=super().row(upper,(ph,pars[:4]),idx,n)
        p=2*idx+1;den=6*n
        ta=P.table(p,den,self.f.s.ks);to=P.table(p,den,self.f.s.ks,True)
        fields=[a,b]
        for i in (4,6,8):
            c,d=P.T.jets(pars[i],ta),P.T.jets(pars[i+1],to)
            fields.append([[x+y for x,y in zip(ax,bx,strict=True)] for ax,bx in zip(c,d,strict=True)])
        return base,fields,cw,sw
    def check(self,upper,rows,phases,nh):
        base,fields,cw,sw=rows;p=2*phases+1;den=12*nh
        def trig(k,cos):return P.trigbox(p,den,k,cos)[:,None]
        y=P.warp(base,cw,sw,trig(1,True),trig(1,False),P.ratio(Q(self.f.base.k)))
        wt=[P.I(1),trig(3,True),trig(3,False),trig(6,True),trig(6,False)]
        out=[[y[i][j]+sum((a*f[i][j] for a,f in zip(wt,fields,strict=True)),P.I(0)) for j in range(3)] for i in range(6)]
        _,v,u,a,m,d=out;n=tuple((1 if upper else -1)*z for z in P.S.cross(v,u))
        l,b,h=(P.S.dot(n,z) for z in (a,m,d))
        return l.h,h.h,(l*h-b.square()).l

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('native','reference','overlay','field','out'):p.add_argument(k,type=Path)
    p.add_argument('--arc',type=int,default=8192);p.add_argument('--body',type=int,default=768)
    p.add_argument('--time',type=int,default=24);p.add_argument('--depth',type=int,default=4)
    a=p.parse_args();f=M.load(a.native,a.reference,a.overlay,a.field)
    rec=dict(field=f.physical,archive=M.S.sha(a.field),metric=f.metric_id,source=M.S.sha(__file__),
             interval_source=M.S.sha(P.__file__),arc=a.arc,body=a.body,time=a.time,history=[])
    with TemporaryDirectory() as temp:
        e=Circle(f,a.native,a.reference,a.overlay,a.arc,Path(temp))
        for upper in (False,True):
            prep=e.prep(upper);n=a.body;h=a.time;pending={i:list(range(h)) for i in range(n)}
            bounds=[-math.inf,-math.inf,math.inf];paid=Q(0)
            for depth in range(a.depth+1):
                groups={};left={};miss=0
                for i,t in pending.items():groups.setdefault(tuple(t),[]).append(i)
                for ts,ws in groups.items():
                    for start in range(0,len(ws),96):
                        w=np.array(ws[start:start+96]);rb=e.row(upper,prep,w,n)
                        for st in range(0,len(ts),32):
                            t=np.array(ts[st:st+32]);l,z,d=e.check(upper,rb,t,h)
                            good=(l<0)&(z<0)&(d>0)
                            if good.any():
                                paid+=Q(int(good.sum()),n*h)
                                bounds=[max(bounds[0],float(l[good].max())),max(bounds[1],float(z[good].max())),
                                        min(bounds[2],float(d[good].min()))]
                            for it,iw in np.argwhere(~good):
                                miss+=1
                                for nw in (2*w[iw],2*w[iw]+1):left.setdefault(int(nw),[]).extend([2*t[it],2*t[it]+1])
                if paid+Q(miss,n*h)!=1:raise ArithmeticError('space-time mass gap')
                row=dict(chart=0 if upper else 5,depth=depth,unpaid=miss,paid=str(paid),
                         bounds=[x if np.isfinite(x) else None for x in bounds])
                rec['history'].append(row);print(json.dumps(row),flush=True)
                tmp=a.out.with_suffix('.tmp');tmp.write_text(json.dumps(rec));tmp.replace(a.out)
                if not miss:break
                n*=2;h*=2;pending=left
if __name__=='__main__':main()
