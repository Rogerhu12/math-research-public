"""Finite positive shoulder clock with the exact prescribed rational central mass."""
from fractions import Fraction as Q
from r895_complete_positive_material_clock import PhysicalClock, ends, primitive, product


class ExactCentralClock(PhysicalClock):
    def __init__(self, law, exact_mass):
        exact_mass = Q(exact_mass)
        lo, hi = ends(law.length)
        if not lo <= exact_mass <= hi:
            raise ValueError("prescribed exact central mass is outside its original interval")
        super().__init__(law)
        old_mass = self.prefix[-2]
        old_free = Q(self.record["free_speed"])
        weights = ([0]*6, [0,0,0,1,1,1], [1]*6, [1,1,1,0,0,0], [0]*6)
        gains = [product([1,1,1], row) for row in weights]
        widths = [b-a for a,b in zip(self.knots[:5], self.knots[1:6], strict=True)]
        gain = sum(width*sum(row)/len(row) for width,row in zip(widths,gains,strict=True))
        delta = (exact_mass-old_mass)/gain
        for i, row in enumerate(gains):
            self.controls[i] = [x+delta*w for x,w in zip(self.controls[i],row,strict=True)]
        self.prefix, self.coeff = [Q(0)], []
        for a,b,row in zip(self.knots[:-1],self.knots[1:],self.controls,strict=True):
            if min(row)<=0:
                raise ArithmeticError("nonpositive prescribed-mass finite clock control")
            antiderivative = primitive(row)
            self.coeff.append(antiderivative)
            self.prefix.append(self.prefix[-1]+(b-a)*antiderivative[-1])
        if self.prefix[-2] != exact_mass:
            raise ArithmeticError("finite central mass differs from the actual rational material")
        for i,(left,right) in enumerate(zip(self.controls[:-1],self.controls[1:],strict=True)):
            dl = (len(left)-1)*(left[-1]-left[-2])/(self.knots[i+1]-self.knots[i])
            dr = (len(right)-1)*(right[1]-right[0])/(self.knots[i+2]-self.knots[i+1])
            if left[-1]!=right[0] or dl!=dr:
                raise ArithmeticError("finite material speed or its derivative differs at a join")
        self.right = exact_mass-Q(2,5)
        self.left = self.right-Q(1,8)
        self.total = self.prefix[-1]
        self.record.update(true_chosen_central_mass=str(exact_mass),
              prior_interval_midpoint=str(old_mass),exact_central_mass_adjustment=str(exact_mass-old_mass),
              free_speed=str(old_free+delta),shared_free_adjustment=str(delta),
              finite_speed_controls=[[str(x) for x in row] for row in self.controls],
              finite_primitive_prefix=list(map(str,self.prefix)),finite_whole_length=str(self.total),
              right_cut=str(self.right),left_cut=str(self.left))
