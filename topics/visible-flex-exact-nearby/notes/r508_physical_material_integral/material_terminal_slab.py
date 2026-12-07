"""Time-uniform material compression of the principal field and metric symbols."""
from pathlib import Path
import argparse,json
import numpy as np
from material_terminal_directed import Basis,EPS
from r508_material_scalar import Scalar,AngleField,Ball,ballstack
from r508_material_taylor import Taylor,poly
from r508_material_field import scalar_fields,centered


class PhysicalField(AngleField):
    def __init__(self,z,b):
        self.Z=z;self.N=b.n;self.basis=b.v,b.dy,b.dyy
        self.J,self.JJ=b.J,b.JJ;self.last=-1;self.bubbles=self.project(ballstack([z.ca,z.cb]))


def on_cell(AF,row,l,r):
    z=AF.Z;i=np.searchsorted(z.times,l,side='right')-1
    if not (z.times[i]<=l and r<=z.times[i+1]):raise ValueError('crossed scalar knot')
    regime='before' if r<=5.05 else ('after' if l>=6 else 'within')
    if l<5.05<r or l<6.<r:raise ValueError('crossed moment bubble boundary')
    (v,a,aa),(p,pa,_)=scalar_fields(AF,i,l,r,regime)
    x=centered(l,r,Ball(z.times[i]))/(Ball(z.times[i+1])-Ball(z.times[i]))
    q=poly([AF.base(i)[0].at(k+2) for k in range(6)],x)
    if regime=='within':
        t=centered(l,r,Ball(5.05))/(Ball(6.)-Ball(5.05))
        psi=t*t*t*(1-t)*(1-t)*(1-t)
        q=q+psi*AF.bubbles[0].at(0)+psi*(2*t-1)*AF.bubbles[0].at(1)
    L,R=Ball(row['l']),Ball(row['r']);width=R-L
    uref=Taylor.affine(((Ball(l)-L)+(Ball(r)-R))/width,(Ball(r)-Ball(l))/width)
    def metric(key,ix):
        f=poly([Ball.endpoints(lo,hi) for lo,hi in row[key]],uref)
        f.e=(f.e+row['remainder'][ix])*(1+EPS)+1e-270
        return f
    u,k,lw=metric('u',0),metric('k',1),metric('lw',2)
    w=lw.exp();ww=w*w;X=(q-u*p)/ww-1;C=(aa+u*p)/ww-1;M=(pa-u*a)/ww
    W=2*v-(p*p+a*a)/ww;rt=W.sqrt();f=(W*rt).recip()
    return C*f,-M*f,X*f,2*k*f,-rt.recip(),-2*f*(ww*(X+C)+2*k*v),-(p*C-a*M)*f


def bound(A,b,selected):
    n=b.n;S=[18,3,20,45,1.33,850,210];lo=[];hi=[];op=[];coefficient=[]
    for k,f in enumerate(A):
        g=[]
        for z in f.a:
            c=Ball(np.broadcast_to(z.c,(n,)),0.)
            g.append(b.fft(c,708,0,k==1))
        # All errors are charges on the complete multiplication matrix.
        point=np.max(f.e+sum(x.r for x in f.a))*(1+16*EPS)
        radius=(np.mean(f.e+sum(x.r for x in f.a))*(1+(n+16)*EPS)
                +sum(x.r for x in g)+9.692e-26*S[k])*(1+32*EPS)+1e-200
        al=abs(g[0].c[selected]);rest=sum(abs(x.c[selected]) for x in g[1:])
        guard=32*EPS*(al+rest+radius)+1e-220
        lo.append(float(np.maximum(0.,al-rest-radius-guard).sum()*(1-(len(al)+20)*EPS)-1e-190))
        hi.append(float((al+rest+radius+guard).sum()*(1+(len(al)+20)*EPS)+1e-190))
        # Fourier transform arithmetic and the continuous alias act on each
        # orthonormal product mode; the analytic Taylor remainder above acts
        # before the exact isometric grid transform, without a mode factor.
        # A normalized FFT is a product of unitary two-point butterflies.
        # Q160 twiddles rounded to binary64 and complex arithmetic cost
        # <128u per stage in Euclidean norm. Reflecting one retained half
        # and taking its Fourier l1 cost <sqrt(2*1417)<54.
        scale=sum(float(np.max(np.abs(x.c))) for x in f.a)
        fft_fee=54*128*(2.0**-53)*13*scale
        op.append(float((point+fft_fee+710*9.692e-26*S[k])*(1+32*EPS)+1e-190))
        coefficient.append(float(radius))
    return np.array(lo),np.array(hi),np.array(op),np.array(coefficient)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('area',type=Path);p.add_argument('clock',type=Path)
    p.add_argument('--left',type=float);p.add_argument('--right',type=float)
    p.add_argument('--max-pieces',type=int);p.add_argument('--subdivide',type=int,default=1);p.add_argument('--uniform-goal',type=float,default=1e-8)
    p.add_argument('--depth',type=int,default=8)
    a=p.parse_args();rows=sorted([json.loads(z) for z in a.clock.read_text().splitlines()],key=lambda r:r['l'])
    if not rows or any(b['l']!=h['r'] for h,b in zip(rows,rows[1:])):raise ValueError('broken metric cover')
    z=Scalar(a.area/'meta.json',a.area/'jets.bin');b=Basis(4096);AF=PhysicalField(z,b)
    start=max(rows[0]['l'],a.left) if a.left is not None else rows[0]['l']
    end=min(rows[-1]['r'],a.right) if a.right is not None else rows[-1]['r']
    if not start<end:raise ValueError('empty time range')
    boxes=0;parents=0;splits=0;floor=np.full(7,np.inf);ceiling=np.zeros(7);largest=np.zeros(7);eps=np.zeros(7);coef=np.zeros(7);last=start
    def visit(row,l,r,d):
        global boxes,splits,floor,ceiling,largest,eps,coef,last
        lo,hi,e,er=bound(on_cell(AF,row,l,r),b,np.arange(97,709))
        if max(e[:4])>a.uniform_goal and d<a.depth:
            c=(l+r)/2;splits+=1;visit(row,l,c,d+1);visit(row,c,r,d+1);return
        if l!=last:raise ValueError('missing time cover')
        last=r;boxes+=1;floor=np.minimum(floor,lo);ceiling=np.maximum(ceiling,hi)
        largest=np.maximum(largest,lo);eps=np.maximum(eps,e);coef=np.maximum(coef,er)
    for row in rows:
        l=max(start,row['l']);r=min(end,row['r'])
        if l>=r:continue
        knots=np.unique(np.r_[l,z.times[(z.times>l)&(z.times<r)],r])
        for a0,b0 in zip(knots,knots[1:]):
            parts=np.linspace(a0,b0,a.subdivide+1);parents+=1
            for x,y in zip(parts,parts[1:]):visit(row,float(x),float(y),0)
        if a.max_pieces and parents>=a.max_pieces:break
    if not a.max_pieces and last!=end:raise ValueError('incomplete requested cover')
    print(json.dumps(dict(start=start,end=last,boxes=boxes,coveredParents=parents,splits=splits,
       maximumPrincipalCompressionError=eps.tolist(),singleCoefficientRemainder=coef.tolist(),
       allTimeTailLower=floor.tolist(),largestAttainedTailLower=largest.tolist(),allTimeTailUpper=ceiling.tolist())))
