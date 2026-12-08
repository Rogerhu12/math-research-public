"""Directed geometry of the five accepted physical layers on the saved material clock."""
import json,pathlib
from fractions import Fraction
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist,squareform
import r940_certify_the_repaired_torus_initial_diameter_at_stationary_support_points_and_both_actual_endpoint_displacements as rep
from r940_bound_the_bishop_rotation_of_the_moving_spine_in_a_single_regular_spherical_chart import NorthBoundary
mark=rep.mark;A=rep.A;pi=rep.pi;Q=mark.Q
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def length(a):return sum(x**2 for x in a).sqrt()
def box(z):return mark.bx(*mark.show(z),Q)
class Layer:
    def __init__(self,book,x):
        sites=book['sites'];v=book['final'].reshape(4,-1,3);weights=[1,x,4*x*(1-x),4*x*(1-x)*(2*x-1)]
        ctrl=np.r_[np.full(3,.030),np.full(len(sites),.046)]
        self.C=[[mark.r(ctrl[i])*dot(weights,[mark.r(v[k,i,j]) for k in range(4)]) for j in range(3)] for i in range(len(ctrl))]
        self.scales=[mark.r(s) for s in sites[:,2]]
        self.grad=length(sum(self.C[:3],[]))/4+(-A(1)/2).exp()*sum(length(c)/d for c,d in zip(self.C[3:],self.scales))
        self.hess=sum(length(c)/d**2 for c,d in zip(self.C[3:],self.scales))
    def point(self,y):
        B=[v/4 for v in y]
        for p,w in zip(self.center,self.scales):
            B.append((-sum((a-b)**2 for a,b in zip(p,y))/(2*w**2)).exp())
        return [a+dot(B,col) for a,col in zip(y,zip(*self.C))]
class Scene:
    def __init__(self,book,tick,model,n):
        x=A(tick);self.b=NorthBoundary(7*x/10,n);self.l=dot(rep.Hphi(x),[mark.r(u) for u in book['scale']])
        old=rep.geom.polynomial(model,book['parent'],x);f=1-mark.r(book['blend'])*(1-x)**2
        self.cf=[v*f if i<39 else v for i,v in enumerate(old)]
        self.layer=Layer(book,x);self.layer.center=[self.basem(Fraction(float(t)),2*pi*mark.r(u)) for t,u,_ in book['sites']]
    def basem(self,t,u):return [self.l*v for v in self.b.marked(t,u,self.cf)]
    def marked(self,t,u):return self.layer.point(self.basem(t,u))
    def linear(self,x,ignored):return self.layer.point([self.l*y for y in self.b.linear(x,self.cf)])
def main():
    book=np.load(next(pathlib.Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    P=rep.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([rep.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    last=book['six'][-1,:,:,0,:];ms,mu=last.shape[:2];pts=last.reshape(-1,3);hh=ConvexHull(pts).vertices
    distances=squareform(pdist(pts[hh]));row,col=np.unravel_index(distances.argmax(),distances.shape)
    material=[(Fraction(int(i)//mu,ms),Fraction(int(i)%mu,mu)) for i in hh[[row,col]]]
    geob=[]
    for j in range(128):
        layer=Layer(book,mark.bx(j,j+1,128));geob.append([mark.show(layer.grad)[1],mark.show(layer.hess)[1]])
    grad=A(max(c[0] for c in geob))/Q;hs=A(max(c[1] for c in geob))/Q
    assert grad<1
    weak=(1-grad)**2/( (1+grad)/(A(29084965)/10**8)+hs)
    records=[]
    for n,m,arc in ((768,152,8192),(1024,224,16384)):
        b0=Scene(book,0,model,arc);b1=Scene(book,1,model,arc)
        _,dl,detail=rep.true_diameter(b0,b0.cf,n,m)
        cf=b0.cf;norm=sum(length(cf[3*i:3*i+3]) for i in range(3,13));w=A(21)/10
        L=b0.l*(1+length(cf[:9])+norm*(-A(1)/2).exp()/w);H=b0.l*norm/w**2
        LT=(1+b0.layer.grad)*L;HT=b0.layer.hess*(L**2)+(1+b0.layer.grad)*H
        du=A(detail['center_width'][1])/Q+(LT+HT)*A(detail['squared_intrinsic_cover'][1])/Q+2*A(detail['representative_error'])/rep.Q
        old=[]
        for scene in (b0,b1):
            a,b=[scene.marked(Fraction(k,8),A(0)) for k in (1,5)]
            old.append(length([x-y for x,y in zip(a,b)]))
        a,b=[b1.marked(t,2*pi*u.numerator/u.denominator) for t,u in material]
        far=length([x-y for x,y in zip(a,b)])
        macro=abs(old[1]-old[0])/2;image=(far-du)/2
        rec=dict(initial_D_lower=mark.show(dl)[0],initial_D_upper=mark.show(du)[1],macro_lower=mark.show(macro)[0],
                 image_lower=mark.show(image)[0],terminal_chord=mark.show(far)[0],conical_cover=detail)
        records.append(rec)
        if du<A(948)/100 and macro>3*du/10 and image>0:break
    out=dict(unit=Q,records=records,global_field_slope_upper=mark.show(grad)[1],global_field_hessian_upper=mark.show(hs)[1],
             weak_whole_time_reach_lower=mark.show(weak)[0],material_far=[[[q.numerator,q.denominator] for q in xy] for xy in material])
    with open('directed-five-local-world-updates-initial-geometry-and-displacements.json','w') as fp:json.dump(out,fp)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
