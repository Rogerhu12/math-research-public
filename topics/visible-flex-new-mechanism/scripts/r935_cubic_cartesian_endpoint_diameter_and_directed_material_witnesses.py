"""Add the true cubic endpoint columns to the full-space directed initial diameter and material witnesses."""
from math import atan2,pi,isqrt
from fractions import Fraction as Q
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (Body as PolarBody,F,combine,basis,trim,add,mul,true_diameter,squared_lower,ceiling_sqrt,SCALE)


class Body(PolarBody):
    def __init__(self,model,modes,poly,fs,third):
        super().__init__(model,modes,[p[:-9] for p in poly],fs)
        q=[sum(F(p[i]) for p in poly) for i in range(len(poly[0])-9,len(poly[0]))]
        C=basis(max(len(f.coef) for group in third for f in group),'C')
        for k,ps in zip((2,6),third):
            p=[combine([F(v) for v in poly0.coef],C) for poly0 in ps]
            for axis in range(3):
                a,b,c=q[axis],q[3+axis],q[6+axis]
                for n,j,sign in ((k+1,0,1),(k-1,1,-1)):
                    for s,v in ((0,a),(1,sign*b)):
                        key=(axis,n,s);self.rad[key]=trim(add(self.rad.get(key,[0]),mul(p[j],v)))
                key=(axis,k,0);self.rad[key]=trim(add(self.rad.get(key,[0]),mul(p[2],c)))
        self.maxk=max(k for axis,k,s in self.rad)


def verify(model,modes,poly,fs,third,turn,C,reg,cfg):
    body=Body(model,modes,poly,fs,third)
    D,active=true_diameter(body,*cfg['diameter_cells']);report=[]
    for v in reg['components']:
        x=[];y=[];w=[F(t) for t in v['weights']];w=[t/sum(w) for t in w]
        err=Q(0);tags=[]
        for ix in v['indices']:
            n=C.labels[ix];z=max(Q(-1),min(Q(1),F(n[2])))
            pp=Q(round(atan2(n[1],n[0])/(2*pi)*2**30),2**30)
            tags.append([str(z),str(pp)])
            xx=body.point(z,pp);yy=body.point(z,pp-turn)
            for arr,pos in ((x,xx),(y,yy)):arr.append([(q.a+q.b)/2 for q in pos])
            err=max(err,sum(ceiling_sqrt(sum(((q.b-q.a)/2)**2 for q in pos)) for pos in (xx,yy)))
        val=squared_lower(x,y,w,v['parity'])
        low=max(Q(0),Q(isqrt(val.numerator*SCALE*SCALE//val.denominator),SCALE)-err)
        report.append(dict(parity=v['parity'],lower=str(low),position_error=str(err),tags=tags,weights=[str(t) for t in w]))
    low=min(Q(r['lower']) for r in report);return dict(D_initial_upper=str(D),diameter_boxes=cfg['diameter_cells'],
          diameter_active_cells=active,by_handedness=report,material_over_true_D_lower=str(low/D),
          strict_material_qualification=low>=Q(3,10)*D)
