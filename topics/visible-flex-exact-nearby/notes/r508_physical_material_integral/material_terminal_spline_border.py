"""The exact C9-smoothed finite-element graph with a time-cubic remainder."""
import math
from pathlib import Path
import numpy as np
from material_terminal_directed import tanh, smooth_step, EPS
from material_terminal_kw_slab import FrozenBorder, cutoff
from r508_material_scalar import Ball
from r508_material_taylor import Taylor, poly, addcost


class SplineBorder(FrozenBorder):
    def __init__(self,basis,path):
        super().__init__(basis,path)
        self.cuts=np.unique(np.concatenate((self.knots-.002,self.knots,self.knots+.002,
            np.array([.25,.5,self.knots[-1]-.5,self.knots[-1]-.25]))))
        slopes=(Ball(self.H[1:])-Ball(self.H[:-1]))/(Ball(self.knots[1:,None])-Ball(self.knots[:-1,None]))
        ends=Ball(np.eye(1,25))
        self.slopes=Ball(np.vstack((ends.c,slopes.c,ends.c)),np.vstack((np.zeros((1,25)),slopes.r,np.zeros((1,25)))))
        self.beta=[Ball((-1)**j*math.comb(8,j))/((j+9)*(j+10)) for j in range(9)]

    def model(self,l,r):
        if r<=.25 or l>=self.knots[-1]-.25:return Taylor.const(0.)
        if np.any((self.cuts>l)&(self.cuts<r)):raise ValueError('split at each spline germ')
        i=np.searchsorted(self.knots,l,side='right')-1
        if i<0 or i>=len(self.knots)-1:raise ValueError('cut-domain overflow')
        sigma=Ball(.002,1e-18)
        half=(Ball(r)-Ball(l))/2
        # Center a difference at each knot before converting to powers.
        def arg(k):
            return Taylor.affine(((Ball(l)-Ball(k))+(Ball(r)-Ball(k)))/2,half)
        h=arg(self.knots[i])*self.slopes.at(i+1)+Ball(self.H[i])
        start=np.searchsorted(self.knots,l-.00200000000001,side='left')
        end=np.searchsorted(self.knots,r+.00200000000001,side='right')
        for j in range(start,end):
            center=self.knots[j]
            dist=(l-center) if l>=center else (center-r)
            # ±sigma split points were rounded to binary64. The residual
            # on the extension of at most 1e-14 is covered below.
            if dist>.002:continue
            x=arg(center); x=-x if l>=center else x
            u=(x+sigma)/(2*sigma)
            u2=u*u;u4=u2*u2;u10=u4*u4*u2
            corr=u10*poly(self.beta,u)*(437580*sigma)
            h=h+corr*(self.slopes.at(j+1)-self.slopes.at(j))
        a=[self.b.eval(v,self.b.physical) for v in h.a]
        e=float(np.sum(np.broadcast_to(h.e,(25,))))*(1+36*EPS)+1e-104*(1+float(np.sum(self.jumps[start:end])))
        a[0]=a[0]-self.nm['center'];base=tanh(a[0])
        v=Taylor([Ball(0.)]+a[1:],e);L=v.rng().mag()
        d=1-base*base
        f=Taylor.const(base)+v*d-v*v*(base*d)+v*v*v*((3*base*base-1)*d/3)
        f.e=addcost(f.e,16*L**4/24*(1+20*EPS)+1e-190)
        t=Taylor.affine((Ball(l)+Ball(r))/2,half)
        def window(x):
            try:return cutoff(x)
            except ArithmeticError:return Taylor.const(smooth_step(x.rng()))
        chi=window((t-.25)*4)*window((self.knots[-1]-.25-t)*4)
        return f*chi*(-.5*Ball(self.nm['A'])/Ball(self.nm['reference']))

def geometry(F,row,l,r):
    from r508_material_field import scalar_fields
    from r508_material_taylor import poly
    z=F.Z;i=np.searchsorted(z.times,l,side='right')-1
    if i<0 or r>z.times[i+1] or l<5.05<r or l<6.<r:raise ValueError('scalar germ')
    regime='before' if r<=5.05 else ('after' if l>=6 else 'within')
    (v,a,_),(p,_,_)=scalar_fields(F,i,l,r,regime)
    L,R=Ball(row['l']),Ball(row['r'])
    t=Taylor.affine(((Ball(l)-L)+(Ball(r)-R))/(R-L),(Ball(r)-Ball(l))/(R-L))
    lw=poly([Ball.endpoints(lo,hi) for lo,hi in row['lw']],t)
    lw.e=addcost(lw.e,row['remainder'][2])
    ww=(2*lw).exp()
    return ww*(2*v-(p*p+a*a)/ww).sqrt()/(v*v)


def row_stream(path):
    import struct
    with open(path,'rb') as f:
        if f.read(10)!=b'MTERM001\x08\x04':raise ValueError('eight-channel input expected')
        while header:=f.read(80):
            data=struct.unpack('<10d',header);coef=[]
            for i in range(32):
                n=struct.unpack('<H',f.read(2))[0]
                if n>709:raise ValueError('invalid coefficient count')
                if i<28:f.seek(8*n,1)
                else:coef.append(np.frombuffer(f.read(8*n),'<f8'))
            yield data[0],data[1],data[-1],coef


def coefficients(b,f,first_mode=97,last_mode=355):
    out=[];transform=0.
    for z in f.a:
        c=Ball(np.broadcast_to(z.c,(b.n,)),0.)
        values=b.fft(c,last_mode-1,0)
        out.append(values.c.astype('<f8',copy=False))
        radii=np.broadcast_to(values.r,values.c.shape)[first_mode:last_mode]
        transform+=(2*len(radii))**.5*float(np.max(radii))
    point=float(np.max(f.e+sum(x.r for x in f.a)))*(1+32*EPS)
    # Parseval for the pointwise time-model error. The directed FFT radius
    # of every retained midpoint coefficient is charged separately.
    e=(point+transform+710*9.692e-26*43)*(1+40*EPS)+1e-180
    return e,out


if __name__=='__main__':
    import argparse,json,struct
    from material_terminal_directed import Basis
    from material_terminal_slab import PhysicalField
    from r508_material_scalar import Scalar
    p=argparse.ArgumentParser()
    p.add_argument('input',type=Path);p.add_argument('previous',type=Path)
    p.add_argument('out',type=Path);p.add_argument('--goal',type=float,default=3e-7)
    p.add_argument('--part',choices=('low','high'),default='high')
    args=p.parse_args(); area=args.input;basis=Basis(4096)
    first_mode,last_mode=(0,97) if args.part=='low' else (97,355)
    field=PhysicalField(Scalar(area/'meta.json',area/'jets.bin'),basis)
    frozen=SplineBorder(basis,Path(__file__).parent.parent/'2026-12-06-e68bc6c3-R487-scalar-harmonic-coordinate-checkpoint.json')
    clock=[json.loads(x) for x in (area/'all-clock.ndjson').read_text().splitlines()]
    ends=np.array([x['r'] for x in clock]);kept=0;new=0;splits=0;peak=0.;square=0.;width=0.;last=None;first=None
    def write(l,r,e,C):
        global first,last,peak,square,width
        if first is None:first=l
        if last is not None and last!=l:raise ValueError('missing time')
        last=r;peak=max(peak,e);square+=(r-l)*e*e;width+=r-l
        F.write(struct.pack('<3d',l,r,e))
        for x in C:
            c=x[first_mode:last_mode];F.write(struct.pack('<H',len(c)));F.write(c.tobytes())
    def visit(row,l,r,k):
        global new,splits
        e,c=coefficients(basis,geometry(field,row,l,r)*frozen.model(l,r),first_mode,last_mode)
        if e>args.goal and k<10:
            x=(l+r)/2
            if l<x<r:
                splits+=1;visit(row,l,x,k+1);visit(row,x,r,k+1);return
        write(l,r,e,c);new+=1
    with args.out.open('wb') as F:
        F.write(b'KWB09701' if first_mode else b'KWB00001')
        for l,r,e,c in row_stream(args.previous):
            if e<=args.goal:
                write(l,r,e,c);kept+=1;continue
            row=clock[np.searchsorted(ends,l,side='right')]
            if r>row['r']:raise ValueError('crossed metric germ')
            cuts=frozen.cuts[(frozen.cuts>l)&(frozen.cuts<r)]
            edges=np.r_[l,cuts,r]
            for a,b in zip(edges,edges[1:]):visit(row,a,b,0)
    print(json.dumps(dict(unchanged=kept,refined=new,splits=splits,upper=peak,
        start=first,end=last,duration=width,firstMode=first_mode,lastMode=last_mode-1,
        highDualSquare=square*(1+1e-7)/(1+9*first_mode**2))))
