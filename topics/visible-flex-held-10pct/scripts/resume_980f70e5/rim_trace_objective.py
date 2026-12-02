"""R14's physical rim identity as a separate finite-dimensional slope and mixed-trace design."""
import numpy as np


class RimObjective:
    def __init__(self, packet, vary_metric, count=2049, *, independent_budget=None):
        self.m = m = len(packet['physical_H'])
        self.n = n = m + (13 if vary_metric else 0)
        theta = np.linspace(0, np.pi/2, count)
        frequency = 2*np.arange(1,m+1)
        C = np.cos(theta[:,None]*frequency)
        S = -np.sin(theta[:,None]*frequency)*frequency
        T = -C*frequency**2
        B = np.column_stack((np.ones(count),C))
        D = np.column_stack((np.zeros(count),S))
        r = float(packet['radius'])
        w = float(packet['background_slope'])
        radius_over_E = r/(1+w*w)
        H = packet['physical_H']
        Hjac = np.c_[np.zeros((m,n-m)), np.eye(m)]
        J0 = packet['Jphysical']
        J1 = packet['actual_shoulder_jacobian']
        if vary_metric:
            J0 = np.c_[packet['columns'],J0]
            J1 = np.c_[np.zeros((3*m+2,13)),J1]
        sides=[]
        for val, J in ((packet['value'],J0),(packet['actual_shoulder_values'],J1)):
            p = np.r_[val[2*m:2*m+1],val[:m]]
            a = np.r_[val[2*m+1:2*m+2],val[m:2*m]]
            dp = np.r_[J[2*m:2*m+1],J[:m]]
            da = np.r_[J[2*m+1:2*m+2],J[m:2*m]]
            A = B@a; dA = B@da
            b = D@p-(S@H)/r; db = D@dp-(S@Hjac)/r
            c = T@H+radius_over_E*(w+B@p); dc = T@Hjac+radius_over_E*(B@dp)
            assert c.min()>0
            e = A*c-b*b
            de = A[:,None]*dc+c[:,None]*dA-2*b[:,None]*db
            sides.append(dict(p=p,dp=dp,a=A,da=dA,b=b,db=db,c=c,dc=dc,e=e,de=de))
        self.annulus,self.shoulder=sides
        d0,d1=sides
        self.error=d1['e']-d0['e']
        self.jac=d1['de']-d0['de']
        self.groups=[]
        for name,L in [('slope_circle',B),('mixed_circle',D)]:
            val=L@(d1['p']-d0['p'])
            derivative=L@(d1['dp']-d0['dp'])
            self.groups.append((name,val,derivative))
        self.baseline=float(np.max(abs(self.error)/d1['c']))
        if independent_budget is None:
            from radial977_joint_design import FIELD
            if packet['field'].item()!=FIELD:
                raise ValueError('A new physical center requires its own independent rim budget')
            independent_budget=1.76682e-8  # outward bound for R177 only
        if not np.isfinite(independent_budget) or independent_budget<=0:
            raise ValueError('Invalid independent rim budget')
        self.budget=float(independent_budget)

    def add_budget(self, constraints, scale):
        # Signed affine constraints on e1-e0, preserving the varying denominator.
        c,dc=self.shoulder['c'],self.shoulder['dc']
        for sign in (1,-1):
            constraints.add((sign*self.jac-self.budget*dc)*scale,
                            self.budget*c-sign*self.error)
        constraints.add(-dc*scale,c-1e-10)

    def linearized_budget_at(self, constraints, scale, center):
        # Recenter the full quadratic residual on the new affine physical traces.
        # This is a local SQP constraint. Its accepted proposal is separately checked.
        h=center*scale
        def terms(side):
            a=side['a']+side['da']@h
            b=side['b']+side['db']@h
            c=side['c']+side['dc']@h
            return a*c-b*b, a[:,None]*side['dc']+c[:,None]*side['da']-2*b[:,None]*side['db']
        e0,j0=terms(self.annulus)
        e1,j1=terms(self.shoulder)
        derivative=(j1-j0)*scale
        intercept=e1-e0-derivative@center
        # Leave three percent between the local linearized guard and the exact candidate guard.
        sigma=.97*self.budget
        for sign in (1,-1):
            constraints.add(sign*derivative-sigma*self.shoulder['dc']*scale,
                            sigma*self.shoulder['c']-sign*intercept)

    def probe(self, delta):
        # For affine traces the source is exactly quadratic in the signed physical parameters.
        A,S=self.annulus,self.shoulder
        def quadratic(side):
            return (side['da']@delta)*(side['dc']@delta)-(side['db']@delta)**2
        c=S['c']+S['dc']@delta
        assert np.min(c)>0
        linear=self.error+self.jac@delta
        exact=linear+quadratic(S)-quadratic(A)
        return dict(affine_trace_independent=float(np.max(abs(exact)/c)),
                    linear_trace_independent=float(np.max(abs(linear)/c)),
                    independent_original_budget=self.budget,
                    origin_independent_sample=self.baseline)
