"""Adaptive full Gram cover at the empirical high-frequency waist, using the true strict parent point."""
import argparse,hashlib,importlib.util,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np

sp=importlib.util.spec_from_file_location('correlated',Path(__file__).with_name('3f95_short_waist_correlated_radial.py'))
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)
S,T,I=C.S,C.T,C.I


def main():
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('reference',type=Path)
    p.add_argument('--parent',type=Path);p.add_argument('--parent-receipt',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    p.add_argument('--rad',type=int,default=1024);p.add_argument('--angles',type=int,nargs='+',default=[384,512,768,1024,1536,2048,2048])
    p.add_argument('--stop-at-lower',action='store_true');p.add_argument('--goal',type=float)
    p.add_argument('--arc',type=int,default=65536);o=p.parse_args();ref=T.Coeff(o.reference,o.arc);c=T.Coeff(o.field,o.arc)
    for z in (ref,c):C.exact_at(z.arc)
    pp=json.loads(o.parent_receipt.read_text());script_sha=hashlib.sha256(Path(C.__file__).read_bytes()).hexdigest()
    parent=o.parent if o.parent is not None else o.reference
    parent_coefficient=hashlib.sha256(np.load(parent)['c'].tobytes()).hexdigest()
    if (pp['field'],pp['reference'],pp['archive'],pp['source'])!=(parent_coefficient,ref.sha,hashlib.sha256(parent.read_bytes()).hexdigest(),script_sha):
        raise ValueError('the strict true point must match the actual parent position and its separately frozen reference')
    raw=np.load(o.reference);m=len(ref.ks);coef=raw['c'].reshape(ref.n+ref.mult-2,2*m+1,3)
    if np.any(coef[:,:m+1,1]!=0) or np.any(coef[:,m+1:][:,:,[0,2]]!=0):raise ValueError('reflection of full reference')
    goal=float(np.nextafter(pp['lower'],-np.inf));assert goal>0
    if o.goal is not None:
        if not np.isfinite(o.goal) or o.goal<=0:raise ValueError('positive finite requested bound required')
        goal=min(goal,o.goal)
    edges=sorted({Q(i,o.rad) for i in range(o.rad+1)}|{S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    pending=[(a,b,l,h) for a,b in [(True,False),(False,False),(True,True),(False,True)] for l,h in zip(edges,edges[1:])]
    paid_mass=Q(0);paid_upper=0.;whole_low=0.;root=S.F.Bound();history=[]
    for level,n in enumerate(o.angles):
        if not pending:break
        deg=2*max(len(c.ks),len(ref.ks),4);factor=1-(S.D.PI*deg/n).square()/2
        if n<=deg or factor.l<=0:raise ValueError('angular Bernstein denominator')
        tables=[C.table(n,z.ks) for z in (c,ref)]
        cn,sn=C.trig(n,3,True),C.trig(n,3,False);unpaid=[];level_max=0.;tested=0
        for top,flat in [(True,False),(False,False),(True,True),(False,True)]:
            for early in (True,False):
                rows=[(l,h) for a,b,l,h in pending if (a,b)==(top,flat) and (h<=S.d)==early]
                for j in range(0,len(rows),8):
                    sub=rows[j:j+8];mid=[((l+h)/2,(l+h)/2) for l,h in sub]
                    vals=[]
                    for index,seq in enumerate((mid,sub)):
                        ph=C.parts(root,seq,top,flat,early)
                        jets=[T.jets(z.params(seq,ph,top,flat),tb) for z,tb in zip((c,ref),tables)]
                        vals.append(C.sheet(ph,cn,sn,*jets,der=index==1))
                    (cen,e0,g0),(dv,e,g)=vals
                    whole_low=max(whole_low,C.raylow(cen[0]/e0,cen[1]/(e0*g0).sqrt(),cen[2]/g0))
                    width=S.rows([C.rat((h-l)/2) for l,h in sub]);dx=I(-width.h,width.h)
                    a,b,f=[v+dx*d for v,d in zip(cen,dv)];a=a/e;b=b/(e*g).sqrt();f=f/g
                    spec=((a+f).square().sqrt()+((a-f).square()+4*b.square()).sqrt())/(2*factor)
                    for v,(l,h) in zip(np.max(spec.h,axis=1),sub):
                        tested+=1;v=float(v)
                        if not np.isfinite(v):raise ArithmeticError('nonfinite Gram bound')
                        level_max=max(level_max,v)
                        if v<=goal:
                            paid_mass+=h-l;paid_upper=max(paid_upper,v)
                        else:unpaid.append((top,flat,l,h,v))
        if tested!=len(pending) or paid_mass+sum((h-l for _,_,l,h,_ in unpaid),Q(0))!=4:
            raise ArithmeticError('incomplete four-chart partition')
        row=dict(level=level,angles=n,tested=tested,unpaid=len(unpaid),upper=max(level_max,paid_upper),lower=whole_low,
                 paid_upper=paid_upper,paid_mass=str(paid_mass));history.append(row);print('strict actual forest',row,flush=True)
        if not unpaid:pending=[];break
        pending=[(a,b,ll,hh) for a,b,l,h,v in unpaid for ll,hh in [(l,(l+h)/2),((l+h)/2,h)]]
        if o.stop_at_lower and whole_low>=goal:break
    report=dict(field=c.sha,reference=ref.sha,archive=hashlib.sha256(o.field.read_bytes()).hexdigest(),
         reference_archive=hashlib.sha256(o.reference.read_bytes()).hexdigest(),parent=parent_coefficient,parent_archive=pp['archive'],parent_true_lower=pp['lower'],strict_goal=goal,whole=not pending,
         upper=(paid_upper if not pending else history[-1]['upper']),lower=whole_low,history=history,
         final_unpaid_original_rows=0 if not pending else len(unpaid),
         actual_unpaid=[] if not pending else [[a,b,str(l),str(h),v] for a,b,l,h,v in unpaid])
    o.out.write_text(json.dumps(report));print('strict actual final',json.dumps({k:v for k,v in report.items() if k not in ('actual_unpaid','history')}),flush=True)
if __name__=='__main__':main()
