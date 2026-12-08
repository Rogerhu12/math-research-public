"""Certify the actual returned three-layer image instead of transferring endpoint
chords or focal data from another physical state."""
import math,json
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.spatial import ConvexHull
from scipy.spatial.distance import squareform,pdist
import r940_certify_the_initial_diameter_and_both_terminal_displacements_after_the_five_returned_local_world_updates as parent
mark,rep,A=parent.mark,parent.rep,parent.A;Q=mark.Q;pi=mark.pi

class Third:
    def __init__(self,field,k):
        self.C=[[mark.r(c) for c in row] for row in field['controls'][k]]
        self.scales=[mark.r(c) for c in field['width']]
        self.grad=parent.length(sum(self.C[:3],[]))/4+(-A(1)/2).exp()*sum(parent.length(row)/w for row,w in zip(self.C[3:],self.scales))
        self.hess=sum(parent.length(row)/(w*w) for row,w in zip(self.C[3:],self.scales))
    def point(self,x):return parent.Layer.point(self,x)
class Actual:
    def __init__(self,book,field,k,model,n):
        self.base=parent.Scene(book,k,model,n);self.cf=self.base.cf
        self.layer=Third(field,0 if k==0 else -1);self.layer.center=[
            self.base.marked(Fraction(float(s)),2*pi*mark.r(u)) for s,u in field['site']]
    def marked(self,s,u):return self.layer.point(self.base.marked(s,u))
    def linear(self,x,cf):return self.layer.point(self.base.linear(x,cf))

def main():
    z=np.load(next(Path('.').rglob('repaired-whole-torus-after-strict-localized-world-fields.npz')))
    f=np.load(next(Path('.').rglob('whole-torus-coupled-period-pressure-and-rolling-update.npz')))
    if not np.array_equal(z['final'],f['original_world']):raise ValueError('physical parent mismatch')
    P=rep.pa.bsh.prep(384,12288);model=mark.mov.PeriodicMovie([rep.pa.RegularOracle(P,0.,0.,6)],24,12,P[3])
    # Bernstein coefficients enclose all intermediate times. The Hessian
    # envelope of the radial Gaussian is exactly 1/width**2.
    layers=[Third(f,j) for j in range(len(f['controls']))]
    L3=A(max(mark.show(v.grad)[1] for v in layers))/Q
    H3=A(max(mark.show(v.hess)[1] for v in layers))/Q
    if not L3<1:raise ArithmeticError('global ambient inverse not certified')
    weak=(1-L3)**2/((1+L3)/(A(19148335)/10**8)+H3)
    samples=f['six'][-1,:,:,0].reshape(-1,3);uv=f['material_coordinates']
    ids=ConvexHull(samples).vertices;i,j=np.unravel_index(squareform(pdist(samples[ids])).argmax(),(len(ids),len(ids)))
    # These two actual labels include the one-eighth turn in the saved layout.
    fmarks=[[Fraction(float(x)) for x in uv[idx]] for idx in ids[[i,j]]]
    rows=[]
    for n,m,arc in ((640,136,8192),(896,192,16384)):
        zero=Actual(z,f,0,model,arc);end=Actual(z,f,1,model,arc);b=zero.base;cf=zero.cf
        _,lo,stats=rep.true_diameter(zero,cf,n,m)
        sn=sum(parent.length(cf[3*j:3*j+3]) for j in range(3,13));width=A(21)/10
        L=b.l*(1+parent.length(cf[:9])/4+(-A(1)/2).exp()*sn/width);H=b.l*sn/(width*width)
        for layer in (b.layer,zero.layer):
            H=layer.hess*L**2+(1+layer.grad)*H
            L=(1+layer.grad)*L
        D=A(stats['center_width'][1])/Q+(L+H)*A(stats['squared_intrinsic_cover'][1])/Q+2*A(stats['representative_error'])/rep.Q
        ds=[]
        for S in (zero,end):
            x,y=[S.marked(Fraction(t,8),A(0)) for t in (1,5)]
            ds.append(parent.length([u-v for u,v in zip(x,y)]))
        x,y=[end.marked(s,2*pi*A(u.numerator)/u.denominator) for s,u in fmarks]
        terminal=parent.length([u-v for u,v in zip(x,y)]);macro=abs(ds[1]-ds[0])/2
        rows.append(dict(grid=[n,m,arc],initial_D_lower=mark.show(lo)[0],initial_D_upper=mark.show(D)[1],
            terminal_chord_lower=mark.show(terminal)[0],image_lower=mark.show((terminal-D)/2)[0],
            material_lower=mark.show(macro)[0],required_material_upper=mark.show(3*D/10)[1],cone=stats))
        if D<A(949)/100 and macro>3*D/10 and terminal>D:break
    out=dict(unit=Q,records=rows,slope_upper=mark.show(L3)[1],hessian_upper=mark.show(H3)[1],
             weak_whole_reach=mark.show(weak)[0],far_labels=[[[q.numerator,q.denominator] for q in pair] for pair in fmarks])
    with open('actual-dynamic-radius-world-torus-directed-geometry.json','w') as fp:json.dump(out,fp)
    print('RESULT '+json.dumps(out,separators=(',',':')))
if __name__=='__main__':main()
