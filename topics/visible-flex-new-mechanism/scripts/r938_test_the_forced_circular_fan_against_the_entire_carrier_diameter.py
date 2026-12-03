"""Directed fan propagation on the frozen spindle metric starting inside its actual hard patch."""
import argparse
from bisect import bisect_right
from fractions import Fraction as F
from math import comb
import hashlib
import json
from pathlib import Path
import time
import traceback
import numpy as np
from flint import arb, fmpq, ctx

ctx.prec=144

def dyad(a):return F.from_float(float(a))
def ball(a):return arb(fmpq(a.numerator,a.denominator)) if isinstance(a,F) else arb(a)
def bounds(a):
    if not a.is_finite():raise ArithmeticError('Nonfinite enclosure')
    return [float(np.nextafter(float(a.lower()),-np.inf)),float(np.nextafter(float(a.upper()),np.inf))]
def poly_add(a,b):
    return [x+y for x,y in zip(a+[0]*max(0,len(b)-len(a)),b+[0]*max(0,len(a)-len(b)),strict=True)]
def poly_mul(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,xi in enumerate(a):
        for j,xj in enumerate(b):c[i+j]+=xi*xj
    return c
def scale(a,v):return [v*y for y in a]
def shift(a,x):
    return [sum(a[i]*comb(i,j)*x**(i-j) for i in range(j,len(a))) for j in range(len(a))]
def deriv(a):return [i*q for i,q in enumerate(a) if i] or [F(0)]
def horner(a,x):
    y=arb(0)
    for c in reversed(a):y=y*x+c
    return y
def step_at(mid,l,r):
    if mid<l:return [F(0)]
    if mid>r:return [F(1)]
    t=[-l/(r-l),1/(r-l)];t2=poly_mul(t,t)
    return poly_mul(poly_mul(t,t2),poly_add([F(10)],poly_add(scale(t,-15),scale(t2,6))))


class ExactInput:
    def __init__(self,src,clock,nb):
        self.R=ball(F(64,25))/arb.pi();self.P=ball(F(21,100))
        self.k=1/(ball(F(9,25))+ball(F(64,21))*arb.pi())
        self.Dlow=2*self.R*(ball(F(9,25))+ball(F(8,25))*arb.pi()*(1-ball(F(3,25))**2/2))
        self.L=dyad(src['controls'][0]);z=dyad(src['zeta'])
        cs=[F(0)]*3+[dyad(v) for v in src['controls'][1:1+nb]]+[F(0)]*3
        knots=[F(0)]*5+[dyad(x) for x in np.linspace(0,1,nb+2)]+[F(1)]*5
        self.pe=sorted(set(knots+[F(1,10),F(21,25),F(43,50),F(49,50)]))
        self.blocks=[];self.initial_bx_over_x2=None
        pulse=scale([0,0,0,64,-192,192,-64],z)
        for l,r in zip(self.pe[:-1],self.pe[1:],strict=True):
            m=(l+r)/2
            spl=[[F(int(a<m<b))] for a,b in zip(knots[:-1],knots[1:],strict=True)]
            for j in range(1,6):
                out=[]
                for i in range(len(spl)-1):
                    dl=knots[i+j]-knots[i];dr=knots[i+j+1]-knots[i+1]
                    left=scale(poly_mul(spl[i],[-knots[i],1]),1/dl) if dl else [F(0)]
                    right=scale(poly_mul(spl[i+1],[knots[i+j+1],-1]),1/dr) if dr else [F(0)]
                    out.append(poly_add(left,right))
                spl=out
            a=pulse
            for c,v in zip(cs,spl,strict=True):a=poly_add(a,scale(v,c))
            end=step_at(m,F(43,50),F(49,50))
            a=poly_add(a,scale(poly_mul([-1,1],end),self.L/F(21,100)))
            b=step_at(m,F(1,10),F(21,25))
            a,b=shift(a,l),shift(b,l)
            aa,bb=list(map(ball,a)),list(map(ball,b))
            self.blocks.append((aa,bb,list(map(ball,deriv(a))),list(map(ball,deriv(b)))))
            if not l:
                bx=deriv(a)
                if any(b) or any(bx[:2]):raise ValueError('Unexpected initial clamping')
                self.initial_bx_over_x2=list(map(ball,bx[2:]))
        xx=clock['normalized_old_x'];ds=clock['full_new_d'];sel=(xx>0)&(xx<1)
        self.de=[F(0)]+[dyad(n) for n in xx[sel]]+[F(1)]
        self.ld=[(ball(self.L)/self.R).log()]+[ball(dyad(d)).log() for d in ds[sel]]+[(ball(self.L)/self.P).log()]
        if any(x>=y for x,y in zip(self.de[:-1],self.de[1:],strict=True)):raise ValueError('Archive clock ordering')
        self.log3=arb(3).log()

    def cell(self,l,r):
        m=(l+r)/2;i=bisect_right(self.pe,m)-1;j=bisect_right(self.de,m)-1
        if not self.pe[i]<=l<r<=self.pe[i+1] or not self.de[j]<=l<r<=self.de[j+1]:raise ValueError('Unsplit material corner')
        # Ranges of d's input and of the monotone linear interpolation of log D.
        lam0=ball((l-self.de[j])/(self.de[j+1]-self.de[j]));lam1=ball((r-self.de[j])/(self.de[j+1]-self.de[j]))
        dl=self.ld[j+1]-self.ld[j]
        D=((self.ld[j]+lam0*dl).union(self.ld[j]+lam1*dl)).exp()
        x=ball(l).union(ball(r));u=ball(l-self.pe[i]).union(ball(r-self.pe[i]))
        A,B,Ax,Bx=self.blocks[i]
        h=horner(A,u)+self.log3*horner(B,u)
        v=h.tanh();prime=horner(Ax,u)+self.log3*horner(Bx,u)
        vx=prime/(h.cosh()**2)
        phi=(4*x*(1-x))**2
        return v,vx,D,v*phi,ball(r-l)

    def root(self,rows):
        target=(self.R/self.P).log()
        def compute(z):
            return sum((v*D*(z*ph).exp()*h for v,vx,D,ph,h in rows),arb(0))-target
        for rad in [F(1,1024),F(1,256),F(1,64),F(1,16),F(1,4),F(1),F(4)]:
            lo,hi=-ball(rad),ball(rad);L,H=compute(lo),compute(hi)
            if L<0 and H>0:return lo.union(hi),dict(symmetric=str(rad),M_minus=str(L),M_plus=str(H),target=str(target))
        raise ArithmeticError('Normalization bracket not isolated')


def assess(data,opt,level,stored_stop_s,checkpoint):
    n=opt['splits'][level]
    old_x=F(31,4096);stop=F(1,64);limit=F(8099,10000)
    # The prior run passed the whole-domain normalization call and reached its later physical-start guard.
    # Every possible return from that call contains the unique root and is contained in [-4,4].
    edges=sorted({x for x in data.pe+data.de+[old_x,stop]+[F(i,n) for i in range(n//2+1)] if x<=F(1,2)})
    rows=[data.cell(l,r) for l,r in zip(edges[:-1],edges[1:],strict=True)]
    z=arb(-4).union(arb(4));zrec=dict(symmetric='4',prior_run=47209333069,prior_source='90b02856b331ad915875a4b8ecc7ea0359659c5c')
    # Integrate p and s from the actual material origin on the same root.
    logprefix=arb(0);sprefix=arb(0);starts={};samples=[]
    for row,l,r in zip(rows,edges[:-1],edges[1:],strict=True):
        if l>F(1,2):break
        v,vx,D,ph,h=row;d=D*(z*ph).exp()
        logcell=logprefix+(arb(0).union(h))*v*d
        p_all=data.R*(-logcell).exp()
        sprefix+=h*p_all*d;logprefix+=h*v*d
        if r<=stop:starts[r]=arb(sprefix)
        samples.append((l,r,v,vx,h,p_all,d))
    stop_s=starts[stop];saved_stop=ball(stored_stop_s)
    possible=[x for x,val in starts.items() if x>0 and 2*val<stop_s and 2*val<saved_stop]
    origin_info=dict(splits=n,root=zrec,stop=str(stop_s),saved_stop=str(saved_stop),old_x=str(old_x),old_s=str(starts[old_x]),
                     old_exact_margin=str(stop_s-2*starts[old_x]),old_saved_margin=str(saved_stop-2*starts[old_x]),
                     admissible_vertices=len(possible),first_positive_sample=[str(min(starts)),str(starts[min(starts)])])
    checkpoint(origin_info)
    if not possible:raise ArithmeticError('Even the earliest tested positive slice failed the two strict physical bounds')
    x0=max(possible)
    rec=dict(splits=n,root=zrec,cells=len(rows),start_x=str(x0),start_s=str(starts[x0]),fixed_core_test=str(starts[stop]-2*starts[x0]),
             saved_dyadic_stop_s=str(stored_stop_s),saved_core_test=str(ball(stored_stop_s)-2*starts[x0]),
             old_start_and_physical_cut=origin_info,angular_extent=str(limit),waist_D_lower=str(data.Dlow),first_stop=None,witness=None)
    J=arb(0);extra=arb(0);best=None;hold=[];last=None;through=[];peak=0.
    # x^2 times a strictly negative polynomial, divided by cosh(b)^2, on the origin cell.
    # This also encloses the charge from a sleeve starting at an arbitrary positive s below s(x0).
    for l,r,v,vx,h,p,d in samples:
        if l>=x0:break
        u=ball(l).union(ball(r));bx2=horner(data.initial_bx_over_x2,u)
        gap=data.k**2-v**2
        if not bx2<0 or not gap>0:raise ArithmeticError('Unresolved initial strictly negative curvature')
        extra+=h*ball(r)*(-bx2*d/gap).sqrt()
    rec['charge_from_zero_upper']=bounds(extra)[1]
    for l,r,v,vx,h,p,d in samples:
        if l<x0:continue
        gap=data.k**2-v**2
        if not vx<0 or not gap>0:
            rec['first_stop']=dict(reason='curvature_sign_or_ruling_denominator',x=str(l),vx=str(vx),gap=str(gap));break
        J+=h*(-vx*d/gap).sqrt()
        curv=-vx/(p*d*gap.sqrt());prod=curv*data.Dlow
        if not J.is_finite() or not prod.is_finite():raise ArithmeticError('Nonfinite fan cell')
        info=dict(x=[str(l),str(r)],J=bounds(J),rate=bounds(curv),product=bounds(prod),
                  diameter_product=str(prod),angular_remaining=str(ball(limit)-J))
        info['from_zero_J_upper']=bounds(J+extra)[1]
        peak=max(peak,info['product'][1])
        if not through or (l*64).__floor__()>(F(through[-1]['x'][0])*64).__floor__():through.append(info)
        if J<ball(limit):
            last=info
            if best is None or info['product'][0]>best['product'][0]:best=info
            if prod>10:
                info['from_arbitrarily_short_hard_sleeve_halfwidth_08099']=bool(J+extra<ball(limit))
                info['full_quarter_sweep_from_arbitrarily_short_sleeve']=bool(J+extra<arb.pi()/4)
                rec['witness']=info;break
        elif J.lower()>ball(limit):
            rec['first_stop']=dict(reason='conservative_angular_width_exhausted',x=str(r),J=str(J));break
        else:hold.append(info)
    rec.update(sampled_proof_profile=through,largest_enclosed_product_upper_through_stop=peak,best_proved_cell=best,last_assured=last,ambiguous_tail_count=len(hold),
               ambiguous_max_upper=max((row['product'][1] for row in hold),default=None))
    return rec


def main():
    ap=argparse.ArgumentParser()
    for name in ('config','inputs','out'):ap.add_argument('--'+name,required=True,type=Path)
    args=ap.parse_args();cfg=json.loads(args.config.read_text());tic=time.perf_counter_ns()
    out=args.out;out.mkdir(exist_ok=True,parents=True)
    doc=dict(status='entered',old_fits=0,new_positions=0,levels=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tic
        tmp=out/'summary.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        for name,expected in cfg['inputs'].items():
            if hashlib.sha256((args.inputs/name).read_bytes()).hexdigest()!=expected:raise ValueError('Different parent '+name)
        prior=json.loads((args.inputs/'summary.json').read_bytes())
        if prior.get('status')!='partial' or prior.get('error')!="ArithmeticError('Starting slice outside hard radial core')" or prior.get('levels')!=[]:
            raise ValueError('Different former normalization/start checkpoint')
        def checkpoint(row):
            doc['last_physical_origin_check']=row;save()
        with np.load(args.inputs/'fixed-material-and-rigid-patch.npz') as a:
            if float(a['a'])!=0 or float(a['patch_stop'])!=1/64:raise ValueError('Different retained rigid strip')
            stored_stop_s=dyad(a['patch_stop_s'])
        with np.load(args.inputs/'level-1-independent.npz') as a,np.load(args.inputs/'one-new-material-clock-and-all-branch-controls.npz') as b:
            D=ExactInput(a,b,7)
        for j in range(len(cfg['fan']['splits'])):
            row=assess(D,cfg['fan'],j,stored_stop_s,checkpoint);doc['levels'].append(row);save()
            if row['witness'] is not None:break
        doc['excluded_by_certified_sector_curvature']=any(r['witness'] is not None for r in doc['levels'])
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
