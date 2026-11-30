"""Refine only the true radial intervals whose closed Gram cover still exceeds a fixed comparison."""
import argparse
import hashlib
import importlib.util
import json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np


def module(name):
    spec=importlib.util.spec_from_file_location(name,Path(__file__).with_name(name+'.py'))
    obj=importlib.util.module_from_spec(spec);spec.loader.exec_module(obj)
    return obj


C=module('3f95_short_waist_cooriented_correlated')
B,M,S,I=C.B,C.M,C.S,C.I
sha=lambda path:hashlib.sha256(Path(path).read_bytes()).hexdigest()


def check(parent,coeff,spans,chart,table,cn,sn,factor):
    up=chart%2==0; flat=chart>=2
    low=spans[-1][1]<=Q(21,100)
    early=spans[-1][1]<=S.d
    cap=spans[0][0]>=Q(706,1000) and spans[-1][1]<=Q(906,1000)
    vals=[]
    for deriv,rows in ((False,[((a+b)/2,(a+b)/2) for a,b in spans]),(True,spans)):
        v=S.rows([B.box(a,b) for a,b in rows])
        p=M.parts(parent,rows,up,flat,early)
        delta=B.physical(B.extra(p,v,flat,low,cap),cn,sn)
        jets=B.T.jets(coeff.params(rows,p,up,flat),table)
        vals.append(M.sheet(p,cn,sn,[B.H.plus(z,d) for z,d in zip(jets,delta)],None,deriv))
    (cen,_,_),(dv,e,g)=vals
    h=S.rows([B.rat((b-a)/2) for a,b in spans])
    dx=I(-h.h,h.h)
    a,b,c=[z+dx*d for z,d in zip(cen,dv)]
    a=a/e;b=b/(e*g).sqrt();c=c/g
    spec=((a+c).square().sqrt()+((a-c).square()+4*b.square()).sqrt())/(2*factor)
    upper=np.max(spec.h,axis=1)
    assert upper.shape==(len(spans),) and np.isfinite(upper).all()
    return upper


def main():
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('--rad',type=int,required=True)
    p.add_argument('--angles',type=int,required=True);p.add_argument('--arc',type=int,required=True)
    p.add_argument('--goal',type=Q,required=True);p.add_argument('--prior',type=Path);p.add_argument('--out',type=Path,required=True)
    o=p.parse_args();n=o.angles;rad=o.rad;target='R395-original-angular-mean'
    with np.load(o.field,allow_pickle=False) as z:
        assert str(z['physical_parent'])=='13b7ec9a' and str(z['target'])==target
    coeff=B.T.Coeff(o.field,o.arc);M.exact_at(coeff.arc);parent=S.F.Bound()
    d=2*max(4,len(coeff.ks));factor=1-(S.D.PI*d/n).square()/2
    assert n>d and factor.l>0
    for edge in (S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4),Q(21,100),Q(706,1000),Q(906,1000)):
        assert (edge*rad).denominator==1,edge
    identity=dict(archive=sha(o.field),field=coeff.sha,target=target,goal=str(o.goal),arc=o.arc,
                  sources=[sha(f.__file__) for f in (C,B,M,B.T,B.H,S)]+[sha(__file__)])
    prior=None;paid=0.;old_width=Q(0);past=0
    if o.prior:
        prior=json.loads(o.prior.read_text());assert prior['identity']==identity
        assert 2*prior['rad']==rad and n>=prior['angles']
        frontier={tuple(x) for x in prior['unpaid']};assert len(frontier)==len(prior['unpaid'])
        assert all(0<=j<4 and 0<=i<prior['rad'] for j,i in frontier)
        old_width=Q(prior['paid_width']);assert old_width+Q(len(frontier),prior['rad'])==4
        paid=prior['paid_upper'];past=prior['cumulative_angle_cells']
    table=M.table(n,coeff.ks);cn,sn=[M.trig(n,3,v) for v in (True,False)];unpaid=[];seen=0;whole=paid
    for j in range(4):
        features={}
        ids=range(rad) if prior is None else sorted(2*i+k for chart,i in frontier if chart==j for k in range(2))
        for i in ids:
            l,h=Q(i,rad),Q(i+1,rad)
            features.setdefault((h<=S.d,h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000)),[]).append(i)
        for group in features.values():
            for start in range(0,len(group),8):
                ii=group[start:start+8];spans=[(Q(i,rad),Q(i+1,rad)) for i in ii]
                upper=check(parent,coeff,spans,j,table,cn,sn,factor)
                for i,u in zip(ii,upper):
                    seen+=1;whole=max(whole,float(u))
                    if Q(float(u))<o.goal:paid=max(paid,float(u))
                    else:unpaid.append((j,i))
    assert seen==(4*rad if prior is None else 2*len(frontier))
    width=old_width+Q(seen-len(unpaid),rad)
    assert width+Q(len(unpaid),rad)==4
    v=dict(identity=identity,rad=rad,angles=n,whole_upper=whole,paid_upper=paid,paid_width=str(width),unpaid=unpaid,
           remaining=len(unpaid),current_angle_cells=seen*n,cumulative_angle_cells=past+seen*n,complete=not unpaid)
    o.out.write_text(json.dumps(v))
    print(json.dumps({k:y for k,y in v.items() if k not in ('unpaid','identity')}),flush=True)


if __name__=='__main__':main()
