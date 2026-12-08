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


def on_cell(AF,row,l,r,kw=None,physical=False):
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
    if physical:
        return w,u,k,p,a,W,C,M,X,f,v,q
    values=(C*f,-M*f,X*f,2*k*f,-rt.recip(),-2*f*(ww*(X+C)+2*k*v),-(p*C-a*M)*f)
    return values if kw is None else values+(ww*rt*kw.model(l,r)/(v*v),)


MUS=(.002,.005,.01,.025,.05,.075,.1,.125,.15,.2,.25,.3,.4,.5,.65,.8,1.,1.25,1.5,2.)

def cone(rows):
    # For finite angular inputs the 4096-point quadrature is an isometry.
    # Complete the real field square separately at every physical angle.
    d,s,g,v=[z.rng() for z in rows[:4]]
    D=np.nextafter(-d.c-d.r,-np.inf);S=np.nextafter(np.abs(s.c)+s.r,np.inf)
    G=np.nextafter(-g.c-g.r,-np.inf);S2=np.nextafter(S*S,np.inf)
    out=[float(np.max(np.nextafter(np.abs(v.c)+v.r,np.inf)))]
    for mu in MUS:
        den=np.nextafter(D-mu,-np.inf)
        value=None
        if np.all(den>0):
            value=float(np.min(np.nextafter(G-np.nextafter(S2/den,np.inf),-np.inf)))
        out.append(value)
    return out


def bound(A,b,selected,bank=None):
    n=b.n;S=[18,3,20,45,1.33,850,210,43];lo=[];hi=[];op=[];coefficient=[]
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
        if bank is not None:
            components=[];discard=0.
            for item in g:
                reverse=np.cumsum(np.abs(item.c)[::-1])*(1+720*EPS)
                kept=len(item.c)-np.searchsorted(reverse,1e-13,side='right')
                if kept<len(item.c): discard+=2*reverse[len(item.c)-kept-1]
                components.append(item.c[:kept].astype('<f8',copy=False))
            op[-1]=(op[-1]+discard)*(1+16*EPS)+1e-190
            bank.append(components)
    return np.array(lo),np.array(hi),np.array(op),np.array(coefficient)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('area',type=Path);p.add_argument('clock',type=Path)
    p.add_argument('--left',type=float);p.add_argument('--right',type=float)
    p.add_argument('--max-pieces',type=int);p.add_argument('--subdivide',type=int,default=1);p.add_argument('--uniform-goal',type=float,default=1e-8)
    p.add_argument('--kw',action='store_true');p.add_argument('--bank',type=Path);p.add_argument('--cone',type=Path)
    p.add_argument('--depth',type=int,default=8)
    a=p.parse_args();rows=sorted([json.loads(z) for z in a.clock.read_text().splitlines()],key=lambda r:r['l'])
    if not rows or any(b['l']!=h['r'] for h,b in zip(rows,rows[1:])):raise ValueError('broken metric cover')
    z=Scalar(a.area/'meta.json',a.area/'jets.bin');b=Basis(4096);AF=PhysicalField(z,b)
    start=max(rows[0]['l'],a.left) if a.left is not None else rows[0]['l']
    end=min(rows[-1]['r'],a.right) if a.right is not None else rows[-1]['r']
    if not start<end:raise ValueError('empty time range')
    kw=None
    if a.kw:
        from material_terminal_kw_slab import FrozenBorder
        kw=FrozenBorder(b,Path(__file__).parent.parent/'2026-12-06-e68bc6c3-R487-scalar-harmonic-coordinate-checkpoint.json')
    channels=8 if kw is not None else 7
    output=a.bank.open('wb') if a.bank else None
    if output:output.write(b'MTERM001'+bytes([channels,4]))
    cones=a.cone.open('w') if a.cone else None
    if cones:print(json.dumps(MUS),file=cones)

    boxes=0;parents=0;splits=0;floor=np.full(channels,np.inf);ceiling=np.zeros(channels);largest=np.zeros(channels);eps=np.zeros(channels);coef=np.zeros(channels);last=start
    def visit(row,l,r,d):
        global boxes,splits,floor,ceiling,largest,eps,coef,last
        models=[] if output else None
        try:
            rows=on_cell(AF,row,l,r,kw);lo,hi,e,er=bound(rows,b,np.arange(97,709),models)
        except ArithmeticError:
            if d>=max(14,a.depth) or (l+r)/2 in (l,r):raise
            c=(l+r)/2;splits+=1;visit(row,l,c,d+1);visit(row,c,r,d+1);return
        if max(e[:4])>a.uniform_goal and d<a.depth:
            c=(l+r)/2;splits+=1;visit(row,l,c,d+1);visit(row,c,r,d+1);return
        if l!=last:raise ValueError('missing time cover')
        if cones:print(json.dumps([l,r,*cone(rows)],separators=(',',':')),file=cones)
        if output:
            output.write(np.asarray([l,r,*e],dtype='<f8').tobytes())
            for terms in models:
                for coeff in terms:
                    output.write(len(coeff).to_bytes(2,'little'));output.write(coeff.tobytes())
        last=r;boxes+=1;floor=np.minimum(floor,lo);ceiling=np.maximum(ceiling,hi)
        largest=np.maximum(largest,lo);eps=np.maximum(eps,e);coef=np.maximum(coef,er)
    for row in rows:
        l=max(start,row['l']);r=min(end,row['r'])
        if l>=r:continue
        extras=[v for v in (5.05,6.) if l<v<r]
        knots=np.unique(np.r_[l,z.times[(z.times>l)&(z.times<r)],extras,r])
        for a0,b0 in zip(knots,knots[1:]):
            parts=np.linspace(a0,b0,a.subdivide+1);parents+=1
            for x,y in zip(parts,parts[1:]):visit(row,float(x),float(y),0)
        if a.max_pieces and parents>=a.max_pieces:break
    if not a.max_pieces and last!=end:raise ValueError('incomplete requested cover')
    if output:output.close()
    if cones:cones.close()
    print(json.dumps(dict(start=start,end=last,boxes=boxes,coveredParents=parents,splits=splits,
       maximumPrincipalCompressionError=eps.tolist(),singleCoefficientRemainder=coef.tolist(),
       allTimeTailLower=floor.tolist(),largestAttainedTailLower=largest.tolist(),allTimeTailUpper=ceiling.tolist())))
