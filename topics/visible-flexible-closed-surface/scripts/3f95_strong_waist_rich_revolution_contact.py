"""Apply true peak-contact directions to the two components joined to the rotational shoulders."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np

def load(n):
    spec=importlib.util.spec_from_file_location(n,Path(__file__).with_name(n+'.py'))
    m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    return m

M=load('3f95_strong_waist_rich_revolution_material')
P=M.P
C=load('3f95_strong_waist_rich_normal_contact')

def main():
    a=argparse.ArgumentParser()
    for key in ('parent','reference','warm','out'):a.add_argument(key,type=Path)
    a.add_argument('--sites',type=int,default=88)
    a.add_argument('--steps',type=int,default=14)
    a.add_argument('--angles',type=int,default=83)
    a.add_argument('--damping',type=float,default=2e-7)
    o=a.parse_args();o.out.mkdir(parents=True,exist_ok=True)
    with np.load(o.warm,allow_pickle=False) as z:raw={k:z[k] for k in z.files}
    meta=json.loads(str(raw['identity']))
    base=P.F.Family(o.parent,o.reference,float.fromhex(meta['cap_hex']),float.fromhex(meta['outside_hex']),meta['height_signs'])
    if base.identity!=meta or str(raw['physical'])!=base.physical:raise ValueError('wrong original shoulder')
    s,c,source=P.A.W.tensor(base.m,o.warm)
    ph=P.A.N.Physical(s);c=P.A.unpack(ph,c)
    sets=[P.Grid(base,s,ph,s.spans+n,o.angles+i,off) for n,i,off in ((0,0,0.),(0,3,.5),(16,6,.217))]
    witness=M.Triangle(o.parent)
    def save(c):
        raw['c']=ph.pack(c);np.savez(o.out/'field.npz',**raw)
        return hashlib.sha256(raw['c'].tobytes()).hexdigest()
    save(c)
    P.A.emit('rotational-peak-start',base=base.physical,correction=source,rows=[g.score(c)[0] for g in sets])
    for step in range(o.steps):
        old,sites=C.choose(sets,c,o.sites)
        normal=P.D.System(sets,c,4.,o.damping);best=None
        for dc,info in C.price(normal,sites,(.4,1.6,6.4,25.6)):
            for alpha in (1.,.5,.25,.125,.0625,.025):
                test=c+dc*alpha
                rows=[]
                for g,prior in zip(sets,old):
                    row=g.score(test)[0]
                    if row['peak']>=prior or row['K']>=2.70 or row['support']<=.370 or row['D']>=3.70 or row['offset']>=1.8 or row['rho']<=.40:break
                    rows.append(row)
                if len(rows)!=len(sets):continue
                ratio=max(r['peak']/p for r,p in zip(rows,old))
                if best and ratio>=best[0]:continue
                mat=witness.lower(ph.pack(test),s)
                if mat>M.Q('0.1852'):best=ratio,test,rows,alpha,info,mat
        if not best:
            P.A.emit('rotational-peak-stop',step=step+1,rows=old)
            break
        ratio,c,rows,alpha,info,mat=best
        new=save(c)
        P.A.emit('rotational-peak-step',step=step+1,rows=rows,alpha=alpha,normal=info,ratio=ratio,field=new,triangle_lower=str(mat))
    P.A.emit('rotational-peak-terminal',archive=P.F.C.sha(o.out/'field.npz'),rows=[g.score(c)[0] for g in sets])

if __name__=='__main__':main()
