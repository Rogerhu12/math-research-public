"""Directed material coefficients for the two distinct complete R907 collars."""
from bisect import bisect_left, bisect_right
from fractions import Fraction as Q
from functools import lru_cache

from r871_enneper_interval_equations import DEN, I, val, union, exp_minus

T = Q(3, 4)
ON = Q(1, 200)
WIDTH = Q(1, 200)
MATERIAL = {
    'R901-original-short': (Q(2, 5), Q(1001, 200000)),
    'R907-changed-long': (Q(1, 2**18), Q(3, 25)),
}


def endpoints(box):
    return Q(box.lo, DEN), Q(box.hi, DEN)


def hull(boxes):
    if not boxes:
        raise ArithmeticError('empty R907 material range')
    return I(min(box.lo for box in boxes), max(box.hi for box in boxes))


def radius_reference(s):
    if s == 0:
        return val(T)
    goal = T + T**3/3 + s
    low, high = T, T + s/(1+T*T)
    for _ in range(76):
        mid = (low+high)/2
        if mid+mid**3/3 < goal:
            low = mid
        else:
            high = mid
    return union(low, high)


def transition(s):
    if s <= ON:
        return (Q(0),)*4
    t = min((s-ON)/WIDTH, Q(1))
    extra = max(Q(0), s-ON-WIDTH)
    f = t**3*(10-15*t+6*t*t)
    fp = 30*t*t*(1-t)**2/WIDTH
    j1 = WIDTH*t**4*(Q(5, 2)-3*t+t*t)
    j = WIDTH**2*t**5*(Q(1, 2)-t/2+t*t/7)
    return j+j1*extra+extra*extra/2, j1+extra, f, fp


class Collar:
    def __init__(self, material, bins):
        if material not in MATERIAL or not isinstance(bins, int) or bins < 8:
            raise ValueError('two marked R907 inputs and an explicit integration count are required')
        self.name = material
        self.c, self.end = MATERIAL[material]
        self.knots = sorted({self.end*i/bins for i in range(bins+1)} |
                            {x for x in (ON, ON+WIDTH/2, ON+WIDTH) if 0 < x < self.end})
        self.mass = [val(0)]
        self.rho_nodes = [val(T)]
        for left, right in zip(self.knots, self.knots[1:]):
            self.mass.append(self.mass[-1]+(right-left)*self.ratio_derivative(left, right))
            self.rho_nodes.append(self.radius_at_node(right, self.mass[-1]))
        self.lower = [x.lo for x in self.rho_nodes]
        self.upper = [x.hi for x in self.rho_nodes]
        if any(a>=b for v in (self.lower,self.upper) for a,b in zip(v,v[1:])):
            raise ArithmeticError('increase precision for this material partition')
        self.coefficient_table=[self.physical(a,b) for a,b in zip(self.knots,self.knots[1:])]
        self.exterior=self.physical(self.end,self.end)


    def store_table(self):
        def rows(table):
            return [{k:v.pack() for k,v in row.items()} for row in table]
        return dict(material=self.name,knots=list(map(str,self.knots)),
                    mass=[v.pack() for v in self.mass],rho=[v.pack() for v in self.rho_nodes],
                    coefficients=rows(self.coefficient_table),exterior=rows([self.exterior])[0])

    @classmethod
    def restore(cls,name,record):
        if record['material']!=name or name not in MATERIAL:
            raise ValueError('different paid R907 material table')
        obj=cls.__new__(cls);obj.name=name;obj.c,obj.end=MATERIAL[name]
        obj.knots=list(map(Q,record['knots']))
        def box(x):
            return I(*map(int,x))
        obj.mass=list(map(box,record['mass']));obj.rho_nodes=list(map(box,record['rho']))
        obj.lower=[v.lo for v in obj.rho_nodes];obj.upper=[v.hi for v in obj.rho_nodes]
        obj.coefficient_table=[{k:box(z) for k,z in m.items()} for m in record['coefficients']]
        obj.exterior={k:box(z) for k,z in record['exterior'].items()}
        if (obj.knots!=sorted(set(obj.knots)) or obj.knots[0]!=0 or obj.knots[-1]!=obj.end
            or len(obj.knots)!=len(obj.mass) or len(obj.knots)!=len(obj.rho_nodes)
            or len(obj.knots)!=1+len(obj.coefficient_table)):
            raise ValueError('invalid authenticated original radial partition')
        return obj

    @staticmethod
    @lru_cache(maxsize=32768)
    def ref(s):
        return radius_reference(s)

    @lru_cache(maxsize=65536)
    def coefficients(self, a, b):
        if not 0<=a<=b<=self.end:
            raise ValueError('outside specified R907 arclength')
        r = union(self.ref(a), self.ref(b))
        x = r.sq()
        m = 1+x
        de = r*m
        de1 = (1+3*x)/m
        de2 = 4*r/(m.sq()*m)
        de3 = 4*(1-5*x)/(m.sq().sq()*m)
        ja, da, fa, pa = transition(a)
        jb, db, fb, pb = transition(b)
        j, jt, f = union(ja,jb), union(da,db), union(fa,fb)
        top = max(pa,pb,Q(15,8)/WIDTH if a<=ON+WIDTH/2<=b else 0)
        fp = union(min(pa,pb),top)
        d = de-self.c*j
        ds = de1-self.c*jt
        dss = de2-self.c*f
        reduced = -(self.c*(j*de3+d*fp+(3*de1-4)*f+3*jt*dss))/(2*d*dss)
        return r, de, d, ds, dss, reduced, j

    def ratio_derivative(self, a, b):
        _, de, d, _, _, _, j = self.coefficients(a,b)
        return self.c*j/(de*d)

    def radius_at_node(self, s, log_ratio):
        if log_ratio.lo < 0:
            raise ArithmeticError('negative integrated material deficit')
        factor = 1/union(exp_minus(log_ratio.hi),exp_minus(log_ratio.lo))
        return self.ref(s)*factor

    @lru_cache(maxsize=32768)
    def radius(self, s):
        if not 0<=s<=self.end:
            raise ValueError('outside specified collar')
        i = bisect_right(self.knots,s)-1
        a = self.knots[i]
        if s==a:
            return self.rho_nodes[i]
        x = self.mass[i]+(s-a)*self.ratio_derivative(a,s)
        return self.radius_at_node(s,x)

    @lru_cache(maxsize=8192)
    def physical(self, a, b):
        r=union(self.radius(a),self.radius(b))
        _,_,d,ds,dss,reduced,_=self.coefficients(a,b)
        scale=d/r
        k=scale.sq()*(dss/d).sqrt()
        return dict(radius=r,D=d,Ds=ds,scale=scale,k=k,ur=(ds-1)/r,lr=scale*reduced)

    def transport(self, r):
        """u_rho and (log k)_rho, with the R907 tangent extension past the true endpoint."""
        out=[]
        if r.lo<=T*DEN:
            x=r.meet(union(0,T))
            out.append((2*x/(1+x.sq()),val(0)))
        cap=self.rho_nodes[-1]
        if r.hi>=T*DEN and r.lo<=cap.hi:
            # Every possible arclength preimage lies in one of these original
            # cells. Using outward endpoint bounds preserves ambiguous boundary points.
            first=max(0,bisect_left(self.upper,r.lo)-1)
            stop=min(len(self.coefficient_table),bisect_right(self.lower,r.hi))
            if first<stop:
                cells=self.coefficient_table[first:stop]
                out.append((hull([c['ur'] for c in cells]),hull([c['lr'] for c in cells])))
        if r.hi>=cap.lo:
            out.append((self.exterior['ur'],self.exterior['lr']))
        return hull([z[0] for z in out]).meet(union(0,Q(112,100))),hull([z[1] for z in out]).meet(union(-Q(4,1000),0))
