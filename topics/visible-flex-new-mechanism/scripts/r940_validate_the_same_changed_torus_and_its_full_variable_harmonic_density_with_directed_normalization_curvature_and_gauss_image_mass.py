"""Re-evaluate both the returned physical world and its newly deformed intrinsic metric, with an interval normalization."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from nonlinear_intrinsic import IntrinsicTrial
from entire_intrinsic_density import FourierTorus,PI
from entire_target_chart import TargetChart,field,rigorous_lipschitz
from canonical_joint_normal import report


class JointTrial(IntrinsicTrial):
    def __init__(self,p):
        super().__init__(p)
        self.field=dict(np.load(p/'new-common-density-and-returned-physical-torus-direction.npz'))
        self.source=dict(np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz'))
        self.certificates=[]

    def target(self,h):
        f=self.field;c=self.source
        a,b=np.asarray(c['H'][0])+h*f['shared_period_area_increment'][:2]
        A=float(c['area']*np.exp(h*f['shared_period_area_increment'][2]))
        r=float(np.nextafter(f['cap']*(1+h*float(f['relative_cap']))/10.,np.inf))
        weights=c['density_coefficients']+h*f['density_increment']
        k=c['density_frequencies'];cc,ss=np.split(weights,2)
        intrinsic=FourierTorus(k,cc,ss,(a,b),A)
        Z=intrinsic.normalizer();ck=intrinsic.curvature(r,Z,start=32,last=1024)
        ix,iy=np.indices((40,40),dtype=int)
        _,P=intrinsic.values(2*ix+1,2*iy+1,80)
        sign=np.sign(.5*(P[0]+P[1])).astype(int)
        lb=intrinsic.positive_mass(40,sign,Fraction(1,2),Fraction(1,2))[0]
        H=np.array([[a,b],[b,(1+b*b)/a]])
        ze=.5*(Z[0]+Z[1])
        t=TargetChart(k,weights,np.linalg.inv(H),A,ze)
        # Normalization of the mathematically defined density uses the integral Z.
        # The eigenvalues printed with ze must be multiplied by the exact ratio Z/ze.
        zrel=[np.nextafter(Z[0]/ze,-np.inf),np.nextafter(Z[1]/ze,np.inf)]
        du=h*f['extra_chart_coefficients'];freq=f['extra_chart_frequency'];L=rigorous_lipschitz(freq,du)
        if L>=1:raise ArithmeticError('degree-one chart admissibility failed')
        v,D=field(self.q,freq,du);g=t.metric(self.q+v,(np.eye(2)+D)@self.J)
        record=dict(step=float(h),H00=float(a),H01=float(b),exact_area_of_analytic_metric=A,
            normalized_density_integral=Z,ratio_exact_to_numeric_spectrum=zrel,radius=r,
            curvature=ck,positive_mass_lower=float(lb),last_material_lipschitz=[L.numerator,L.denominator],
            intrinsic_pass=ck['unresolved']==0 and lb>4*PI[1])
        self.certificates.append(record)
        print('whole true intrinsic metric for new physical proposal',h,ck['unresolved'],ck['accepted_max'],lb,zrel,flush=True)
        return g,dict(whole_chart_positive=True,curvature_and_positive_mass=record)


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    F=JointTrial(p)
    ts=np.unique(np.r_[F.original['time'],F.field['times'],(np.arange(19)+.249)/19])
    steps=(0.,1./32,.125,.375,1.)
    ans=F.price(ts,steps,out)
    report(out,'whole-joint-nonlinear-physical-and-intrinsic-torus-results.json',
           dict(times=len(ts),material_sites=len(F.registered),geometric_sites=len(F.geom),
                certificates=F.certificates,rows=ans))
    report(out,'all-nonlinear-local-cartesian-world-steps-with-one-spatial-tensor-and-a-shared-harmonic-measure.json',
           dict(time_count=len(ts),true_material_points=len(F.registered),true_geometry_points=len(F.geom),rows=ans))

if __name__=='__main__':main()
