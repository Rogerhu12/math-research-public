"""Re-evaluate actual physical steps using the new intrinsic target and its independently certified chart."""
from pathlib import Path
from fractions import Fraction
import numpy as np
from nonlinear_world import NonlinearFamily
from entire_target_chart import TargetChart,field,rigorous_lipschitz
from canonical_joint_normal import report


class IntrinsicTrial(NonlinearFamily):
    def __init__(self,path):
        released_member='common-period-and-area-released-time-local-shape-direction.npz'
        if (path/released_member).exists():
            self.field_member=released_member
        super().__init__(path)
        c=np.load(path/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
        self.original_H=c['H'].copy()
        self.original_area=float(c['area'])
        self.field_normalizer=float(c['normalizer'])
        self.intrinsic=TargetChart(c['density_frequencies'],c['density_coefficients'],
                                   np.linalg.inv(c['H']),float(c['area']),float(c['normalizer']))
        z=self.registered
        self.q=z.copy()
        self.J=np.broadcast_to(np.eye(2),(len(z),2,2)).copy()
        self.previous_chart=[]
        for coef in c['chart_layers']:
            lim=rigorous_lipschitz(c['chart_frequencies'],coef)
            if lim>=1:raise ArithmeticError('old chart not certified')
            self.previous_chart.append(float(lim))
            v,D=field(self.q,c['chart_frequencies'],coef)
            self.q=self.q+v
            self.J=(np.eye(2)+D)@self.J

    def target(self,h):
        k=self.field['extra_chart_frequency']
        c=h*self.field['extra_chart_coefficients']
        L=rigorous_lipschitz(k,c)
        if L>=1:raise ArithmeticError('new chart increment not certified')
        v,D=field(self.q,k,c)
        inc=np.asarray(self.field.get('shared_period_area_increment',np.zeros(3)))
        a,b=self.original_H[0]+h*inc[:2]
        H=np.array([[a,b],[b,(1.+b*b)/a]])
        self.intrinsic.M=np.linalg.inv(H)
        self.intrinsic.density_scale=self.original_area*np.exp(h*inc[2])/self.field_normalizer
        target=self.intrinsic.metric(self.q+v,(np.eye(2)+D)@self.J)
        return target,dict(positive=True,previous_factors=[1-x for x in self.previous_chart],
                           exact_last_factor=[(1-L).numerator,(1-L).denominator])


def main():
    path=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    F=IntrinsicTrial(path)
    ts=np.unique(np.r_[F.original['time'],F.field['times'],(np.arange(19)+.249)/19])
    ans=F.price(ts,(0.,1./32,.125,.375,1.),out)
    report(out,'all-nonlinear-local-cartesian-world-steps-with-one-spatial-tensor-and-a-shared-harmonic-measure.json',
           dict(time_count=len(ts),true_material_points=len(F.registered),true_geometry_points=len(F.geom),rows=ans))


if __name__=='__main__':main()
