"""One exact area-projected world and its two calibrated positive primitive equations."""
from fractions import Fraction as Q
from r894_certified_mass_energy_on_registered_tangent_boxes import I,PI,interval
from r933_directed_shared_hermite_and_fourier_density import (
    Piecewise,scalar,composition,product,pscale,total,real)
from r933_directed_two_area_inverses_and_physical_gram import (
    ExactChart as Prior,mean,selector,global_column_floor,free,anchored,chebyshev,ZERO,ONE)
from r935_directed_area_on_the_shared_r937_core import spatial_six
from r935_analytic_hard_Hermite_data_on_the_R937_core import exact_density


def calibrated(W,reference):
    data=W.density_data();raw=dict(cuts=data['uncalibrated_cuts'],receipt=data['receipt'])
    delta=Q(float(W.rule['delta']));U=exact_density(raw,delta)
    e=Q(float(data['calibration']['epsilon']))
    cuts=sorted(set(U.cuts)|{e,1-e});u=U.refined(cuts)
    S={(3,0):real(10),(4,0):real(-15),(5,0):real(6)}
    w=[];h2=[];v=[];v2=[]
    for a,b,z in zip(cuts[:-1],cuts[1:],u.fields,strict=True):
        if b<=e:f=composition(S,a/e,(b-a)/e)
        elif a>=1-e:f=composition(S,(1-a)/e,-(b-a)/e)
        else:f=scalar(1)
        square=total(z,scalar(-delta));wf=product(f,square)
        w.append(f);h2.append(square);v.append(wf);v2.append(product(f,wf))
    A0=u.column[0][0]
    p=Piecewise(cuts,v).column[0][0];c=Piecewise(cuts,v2).column[0][0]
    if p.lo<=0 or c.lo<=0 or (A0-2*p+c).hi>=reference.lo:
        raise ArithmeticError('refine original reference mass or positive calibration moments')
    diff=reference-A0
    s=diff/(p+(p.sq()+c*diff).sqrt())
    if s.lo<=-1:raise ArithmeticError('positive calibration branch is unresolved')
    return Piecewise(cuts,[total(scalar(delta),product(h,product(g,g))) for h,g in
        ((h,total(scalar(1),pscale(f,s))) for h,f in zip(h2,w,strict=True))]),s


def local_free(labels,values,a,b):
    whole=[];v0=[];out={}
    for (k,i),v in zip(labels,values,strict=True):
        if not v:continue
        if isinstance(i,int):
            whole.append((k,i));v0.append(v);continue
        aa,bb,j=i;aa=Q(float(aa));bb=Q(float(bb))
        if b<=aa or a>=bb:continue
        if a<aa or b>bb:raise ValueError('local primitive straddles a support boundary')
        # free differentiates with respect to its own global argument z.
        # Taking (bb-aa)*256 times that primitive in u leaves 256*d/dz.
        out=total(out,free([(k,j)],[256*v],(a-aa)/(bb-aa),(b-aa)/(bb-aa)))
    return total(out,free(whole,v0,a,b))


class ExactChart(Prior):
    def __init__(self,W,reference,physical_amplitude,frozen=None):
        self.input_world=W;self.reference_area=reference;self.amplitude=physical_amplitude
        self.params=[Q(float(v)) for v in W.q];self.modes=W.desc['labels']
        self.U,self.calibration=calibrated(W,reference)
        e=Q(float(W.rule['edge_window']));delta=Q(float(W.rule['delta']))
        extra={Q(float(x)) for k,s in W.density_family() if not isinstance(s,int) for x in s[:2]}
        cuts=sorted(set(self.U.cuts)|{e,1-e}|extra|(set(frozen.m.cuts) if frozen else set()))
        self.U=self.U.refined(cuts)
        self.m=mean(self.U) if frozen is None else frozen.m.refined(cuts)
        w,lost=selector(self.m,e)
        # The two continuous calibrated totals are the very same integral of the
        # original world. Their difference is exactly zero before interval evaluation.
        fl=global_column_floor(self.U,delta)
        if min(fl,reference.lo)<=lost.hi:raise ArithmeticError('calibrated endpoint loss too wide')
        cols={(0,j):z for j,z in self.U.column.items() if j}
        labels=W.density_family()
        controls=[Q(float(v)) for v in W.area[:len(labels)]]
        self.positive=delta*min(1,(fl-lost.hi)/(reference.hi-lost.lo))-sum(
            abs(v)*((Q(1,16)+Q(i*i,128)) if isinstance(i,int) else 256*(Q(1,16)+Q(i[2]*i[2],128))) for (k,i),v in zip(labels,controls,strict=True))
        if self.positive<=0:raise ArithmeticError('real calibrated redistribution unresolved')
        self.N=Piecewise(cuts,[total(f,product(v,cols),local_free(labels,controls,a,b))
            for f,v,a,b in zip(self.m.fields,w.fields,cuts[:-1],cuts[1:],strict=True)])
        x={(1,0):real(1)};s5={(3,0):real(10),(4,0):real(-15),(5,0):real(6)}
        twist=pscale(s5,2*PI*W.rule['winding']);shell=anchored(x,3);t=total(pscale(x,2),scalar(-1))
        for j,v in enumerate(W.area[len(labels):]):
            twist=total(twist,pscale(product(shell,chebyshev(j,t)),64*Q(float(v))))
        self.twist=Piecewise([Q(0),Q(1)],[twist])

    def six(self,x,turn):return spatial_six(x,turn,self.modes,self.params,self.amplitude)
