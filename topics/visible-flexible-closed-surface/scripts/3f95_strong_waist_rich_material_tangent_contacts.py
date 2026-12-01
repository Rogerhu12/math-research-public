"""Price signed metric peaks tangentially to the physical equatorial triangle constraint."""
import argparse
import importlib.util
from pathlib import Path
import numpy as np
from scipy.linalg import cho_solve_banded

sp=importlib.util.spec_from_file_location('contact',Path(__file__).with_name('3f95_strong_waist_rich_revolution_contact.py'))
R=importlib.util.module_from_spec(sp);sp.loader.exec_module(R)
C=R.C


def price(op,cases,trusts):
    dc,checks,sc,fac=op.solve_banded(return_factor=True)
    nr,nm=op.shape
    b=np.array([item[0] for item in cases])
    A=np.stack([(np.outer(r[5],r[7])+np.outer(r[6],r[8])).ravel()/peak for _,peak,r in cases])
    m=price.material
    def solve(z):
        return sc[:,None]*cho_solve_banded((fac,True),sc[:,None]*z,check_finite=False)
    w=solve(m[:,None])[:,0]
    den=m@w
    if den<=0:raise ArithmeticError('material row in nullspace')
    dual=solve(A.T)
    dual-=np.outer(w,(m@dual)/den)
    K=A@dual
    K=(K+K.T)/2
    displacement=dc.ravel()-w*(m@dc.ravel())/den
    unit=max(np.median(np.diag(K)),1e-30)
    for lift in (0.,.00004,.00016):
        for off in (0.,.125,.5):
            baseline=off*displacement+lift*w/den
            intercept=b+A@baseline
            for trust in trusts:
                weights,info=C.A.G.pairwise_simplex(K/unit,intercept,trust)
                direction=baseline-trust/unit*(dual@weights)
                actual=float(m@direction)
                if abs(actual-lift)>2e-8:raise ArithmeticError(('material covector',lift,actual))
                yield direction.reshape(nr,nm),dict(trust=trust,newton_offset=off,expected_triangle_change=lift,
                    actual_linear_change=actual,**checks,**info)


def main():
    # The candidate tensors have exact native D3 symmetry. For six labels on the
    # reflection axes the difference of triangle circumradii is high minus low.
    # The 0 and pi evaluations have opposite world x sign for the radius.
    init=R.P.A.N.Physical.__init__
    def remember(self,s):
        init(self,s)
        kx=self.angular(np.array([0.,np.pi]),0)[:,:,0].sum(axis=0)
        price.material=np.outer(s.bs(np.array([.5]))[0],kx).ravel()
    R.P.A.N.Physical.__init__=remember
    R.C.price=price
    R.main()

if __name__=='__main__':main()
