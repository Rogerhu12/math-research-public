"""Prove the ordered chart after changing every interior height and log-gap control."""
from fractions import Fraction as F
import numpy as np
from flint import arb,ctx
import r938_bound_the_azimuth_and_height_derivatives_of_the_complete_wide_cylindrical_bridge as old


class RowBounds:
    def __init__(self,graph,baseline,certificate,quarter_cells):
        ctx.prec=128
        self.graph=graph
        self.base=np.asarray(baseline)
        self.src=certificate
        self.angle=old.Angular(quarter_cells,2*(baseline.shape[2]-1))
        self.cache={}
        self.t=list(map(F.from_float,map(float,graph.t)))
        self.L=F.from_float(float(graph.L))
        if not certificate['passed'] or len(self.t)!=baseline.shape[1]+6:
            raise ValueError('Inconsistent paid base chart')

    def extrema(self,c):
        # Coefficients supplied as exact rationals, including differences of the two dyadics.
        key=tuple(c)
        if key not in self.cache:
            vals=np.array([float(t) for t in key])
            error=sum((abs(old.q(t-F.from_float(float(v)))) for t,v in zip(key,vals,strict=True)),arb(0))
            cells=self.angle.intervals(old.embedded(vals,False),0)
            self.cache[key]=(min(old.below(z-error) for z in cells),max(old.above(z+error) for z in cells))
        return self.cache[key]

    def __call__(self,C):
        g=self.graph;oldC=self.base;m=C.shape[1]
        if C.shape!=oldC.shape or not np.all(np.isfinite(C)) or any(
                not np.array_equal(C[:,i],oldC[:,i]) for i in [0,1,2,m-3,m-2,m-1]):
            raise ValueError('Hard controls changed or the field is invalid')
        def row(data,a,i):return list(map(F.from_float,map(float,data[a,i])))
        def diff(A,B):return [x-y for x,y in zip(A,B,strict=True)]
        quant=self.src;az={};sp={};top=quant['loggap_upper']
        for i in range(3,m-3):
            if not np.array_equal(C[0,i],oldC[0,i]):
                co=[2*k*z for k,z in enumerate(row(C,0,i))]
                az[i]=old.below(1+old.q(self.extrema(co)[0]))
            if not np.array_equal(C[2,i],oldC[2,i]):
                top=max(top,self.extrema(row(C,2,i))[1])
        base_speed=old.q(quant['directed_height_speed_lower'])
        for i in range(2,m-3):
            if np.array_equal(C[1,i:i+2],oldC[1,i:i+2]):continue
            factor=old.q(5/((self.t[i+6]-self.t[i+1])*self.L))
            v=diff(row(C,1,i+1),row(C,1,i))
            if i in (2,m-4):
                # Frozen exact nonlinear third hard row cancels in the difference.
                orig=diff(row(oldC,1,i+1),row(oldC,1,i))
                lower=base_speed+factor*old.q(self.extrema(diff(v,orig))[0])
            else:
                lower=factor*old.q(self.extrema(v)[0])
            sp[i]=old.below(lower)
        ph=old.q(min([quant['directed_azimuth_derivative_lower'],*az.values()]))
        speed=old.q(min([quant['directed_height_speed_lower'],*sp.values()]))
        report=dict(azimuth=old.below(ph),height_speed=old.below(speed),changed_azimuth_rows=az,
                    changed_height_derivative_rows=sp,loggap_upper=top,passed=bool(ph>0 and speed>0))
        if report['passed']:
            R=old.q(g.radius);lam=old.q(g.lam);H=old.q(quant['hard_abs_orbit_height_upper'])
            low=min(arb(1).lower(),(R/arb(2).sqrt()).lower(),((R**2/(2*(1+H**2)))**(1/(2*lam))).lower())
            lr=arb(low).log()-old.q(top).exp()
            area=ph.log()+speed.log()+(2+lam)*lr-R.log()-(1+lam**2).log()/2
            report.update(log_horizontal_radius_lower=str(lr.lower()),log_area_density_lower=str(area.lower()),
                          physical_ball_radius_exact=str(F.from_float(g.radius)))
        return report
