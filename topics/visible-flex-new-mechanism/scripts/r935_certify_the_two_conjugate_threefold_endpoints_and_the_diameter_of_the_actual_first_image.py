"""Rational enclosures of the same threefold Cartesian meridian body on its two conjugate legs."""
from fractions import Fraction as Q
from math import atan2,pi,isqrt
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (Body as OriginalBody,F,basis,combine,trim,add,mul,I,prange,box,SCALE,ceiling_sqrt,true_diameter,squared_lower)


class Body(OriginalBody):
    def __init__(self,model,modes,poly,fs):
        self.b=F(model['b']);self.m=int(model['m']);m=self.m;h=2*m
        q=[sum(F(row[i]) for row in poly) for i in range(len(poly[0]))]
        self.h=q[0];L=basis(max(len(model['A']),max(j for j,k,n in modes)+1),'L')
        self.A=combine([F(c) for c in model['A']],L);self.Ap=[i*self.A[i] for i in range(1,len(self.A))] or [0]
        self.rad={}
        def addterm(axis,k,t,p):self.rad[axis,k,t]=trim(add(self.rad.get((axis,k,t),[0]),p))
        for i,(j,k,t) in enumerate(modes):
            for axis in range(3):addterm(axis,k,t,mul(L[j],q[1+3*i+axis]))
        C=basis(max(len(f.coef) for f in fs),'C')
        p=[combine([F(a) for a in f.coef],C) for f in fs]
        for axis in range(3):
            a,b,c=q[-9+axis],q[-6+axis],q[-3+axis]
            for k,j in ((1,0),(h+1,1),(h-1,2)):
                addterm(axis,k,0,mul(p[j],a));addterm(axis,k,1,mul(p[j],-b if k==h-1 else b))
            addterm(axis,0,0,mul(p[3],c));addterm(axis,h,0,mul(p[4],c))
        SA=add(self.A,[0,0]+mul(self.A,-1))
        for i,t,sg in ((0,0,1),(1,1,-1)):
            addterm(i,m-1,t,mul(SA,sg*self.h*Q(m+1,2*m)))
            addterm(i,m+1,t,mul(self.A,self.h*Q(m-1,2*m)))
        addterm(2,0,0,[0,1]);self.maxk=max(k for axis,k,t in self.rad)
    def radial(self,l,r):
        z=I(l,r);S=1-z.sq();U=self.b+(1-self.b)*z.sq()
        R=U.sqrt();s=S.sqrt();inv=I(1/R.b,1/R.a);sp=[I(1)]
        for k in range(self.maxk):sp.append(sp[-1]*s)
        A=prange(self.A,l,r);ap=prange(self.Ap,l,r)
        m=self.m;C=(m*(m+1)*z*R*A-S*(R*ap+(m*m-1)*(1-self.b)*z*inv*A))*Q(1,m*m)
        vals={key:prange(p,l,r) for key,p in self.rad.items()}
        for key in ((0,1,0),(1,1,1)):vals[key]=vals.get(key,I(0))+R
        vals[2,m,0]=vals.get((2,m,0),I(0))+self.h*C
        return [(axis,k,t,box((v*sp[k]).a,(v*sp[k]).b)) for (axis,k,t),v in vals.items()]


def verify(model,modes,poly,fs,turn,C,reg,cfg):
    body=Body(model,modes,poly,fs)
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
