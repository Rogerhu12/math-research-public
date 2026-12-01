"""Sharp middle diameter, both normal-ball signs at every label, and directed endpoint bounds for the selected meridian."""
from collections import deque
from fractions import Fraction as Q
from math import atan2,pi,isqrt
from r935_certify_the_two_conjugate_threefold_endpoints_and_the_diameter_of_the_actual_first_image import Body as OriginalBody
from r935_bound_the_non_circular_quartic_diameter_and_two_material_handednesses import (F,basis,combine,trim,add,mul,prange,I,box,SCALE,true_diameter,squared_lower,ceiling_sqrt)


def sixth_gap(l,r,n):
    c1=(1-l)/l;c0=(1-r)/r;a=Q(1,8)
    if n%8:raise ValueError('the imposed zero must be a partition point')
    out=[Q(0),Q(0)]
    for i in range(n):
        z=Q(i,n);u=z+Q(1,n);v=z*z
        upper=-1/(1-v)**2+c1/(1+c0*v)**2-2*c0*v/((1-v)*(1+c1*v))
        side=int(z>=a);moment=abs((u-a)**2-(z-a)**2)/2
        out[side]+=35*moment*max(upper,0)
    return dict(left=str(out[0]),right=str(out[1]),strict_even_sixth_gap=max(out)<1,intervals=n)


def axis_geometry(b,ell,tau,limit):
    e=ell**2;v=1-b;quad=e*v;slope=1+e*(1-2*b)
    z2=max(Q(0),min(Q(1),slope/(2*quad)))
    d2=4*(e*b+slope*z2-quad*z2**2)
    if tau is None:return dict(diameter_squared=str(d2),maximizing_height_squared=str(z2),diameter_upper=str(ceiling_sqrt(d2)))
    h=2*tau
    def contains(z,w):
        Z=z.sq();W=w.sq()
        P=(1-Z)*(b+v*Z)*e;Qw=(1-W)*(b+v*W)*e
        der=2*e*z*(1-2*b-2*v*Z)
        g=(4*P+der.sq()).sqrt().a
        if g<=h:return False
        A=e*(1-2*b-v*(2*Z+(z+w).sq()))
        if g+h*A.a>0 and g-h*A.b>0:return True
        num=(e*(z+w)*(1-2*b-v*(Z+W))).sq().a
        den=(P.sqrt().b+Qw.sqrt().b)**2
        return ((g+h*A.a>0 or (g-h)*num+(g+h*A.a)*den>0) and
                (g-h*A.b>0 or (g+h)*num+(g-h*A.b)*den>0))
    pending=deque([(I(0,1),I(-1,1))]);paid=ok=0
    while pending and paid<limit:
        z,w=pending.popleft();paid+=1
        if contains(z,w):ok+=1;continue
        if z.b-z.a>w.b-w.a:pending.extend((a,w) for a in z.split())
        else:pending.extend((z,a) for a in w.split())
    return dict(tau=str(tau),diameter_squared=str(d2),sphere_cover=not pending,paid=paid,leaves=ok,remaining=len(pending))


class Body(OriginalBody):
    def __init__(self,model,modes,poly,fs,third):
        active=poly if third is None else [p[:-9] for p in poly]
        super().__init__(model,modes,active,fs);self.ell=F(model['aspect'])
        if third is not None:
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
    def radial(self,l,r):
        z=I(l,r);S=1-z.sq();U=self.b+(1-self.b)*z.sq()
        raw=U.sqrt();R=self.ell*raw;s=S.sqrt();inv=I(1/raw.b,1/raw.a);sp=[I(1)]
        for k in range(self.maxk):sp.append(sp[-1]*s)
        A=prange(self.A,l,r);ap=prange(self.Ap,l,r)
        m=self.m;C=(m*(m+1)*z*R*A-S*(R*ap+(m*m-1)*self.ell*(1-self.b)*z*inv*A))*Q(1,m*m)
        vals={key:prange(p,l,r) for key,p in self.rad.items()}
        for key in ((0,1,0),(1,1,1)):vals[key]=vals.get(key,I(0))+R
        vals[2,m,0]=vals.get((2,m,0),I(0))+self.h*C
        return [(axis,k,t,box((v*sp[k]).a,(v*sp[k]).b)) for (axis,k,t),v in vals.items()]


def verify(model,modes,poly,fs,turn,C,reg,cfg,third=None):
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
