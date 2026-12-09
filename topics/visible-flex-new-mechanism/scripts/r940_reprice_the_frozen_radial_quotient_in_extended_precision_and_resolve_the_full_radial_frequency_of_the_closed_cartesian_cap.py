"""Audit the native K20 quotient polynomial without rounding its integrated Chebyshev primitives, then resolve the held strain's radial frequency."""
from pathlib import Path
import json,time,sys,hashlib
import numpy as np
from numpy.polynomial import chebyshev as ch
from scipy import sparse
from scipy.sparse.linalg import splu
import r940_refine_the_frozen_compact_Darboux_cap_in_an_integrated_basis_with_three_exact_vanishing_waist_derivatives as frozen
import r940_refine_the_literally_closed_K20_Cartesian_cap_in_its_frozen_metric_with_compact_radial_and_angular_vector_fields as cart

class Wide(frozen.IntegratedPosition):
    def __init__(self,p,z,K,N):
        super().__init__(p,z,K,N);V=[];D=[];P=[]
        for row in self.parameters.astype(np.longdouble):
            poly=row[1:]
            yp=ch.chebmul(poly,np.array([.375,.5,.125],np.longdouble))
            d=ch.chebint(yp,lbnd=np.longdouble(-1),scl=np.longdouble(.5))
            v=ch.chebint(d,lbnd=np.longdouble(-1),scl=np.longdouble(.5));v[0]+=row[0]
            P.append(poly);D.append(d);V.append(v)
        def padded(rows,width):
            a=np.zeros((len(rows),width),np.longdouble)
            for i,row in enumerate(rows):a[i,:len(row)]=row
            return a
        self.expanded=(padded(V,N+3),padded(D,N+2),padded(P,N-1));self.cache={}
    def wave(self,ys):
        key=ys.tobytes()
        if key in self.cache:return self.cache[key]
        y=ys.astype(np.longdouble);v,d,p=(ch.chebval(2*y-1,co.T) for co in self.expanded)
        dd=y*y*p;zero=y==0
        if np.any(zero):v[:,zero]=self.parameters[:,0,None];d[:,zero]=0
        k=self.k;s=(1-y)*(1+y)*(1+y*y);sp=-4*y**3;spp=-12*y*y
        pow0=s[None,:]**k;pow1=s[None,:]**np.maximum(0,k-1);pow2=s[None,:]**np.maximum(0,k-2)
        w=pow0*v;wy=pow0*d+k*pow1*sp*v;wyy=pow0*dd+2*k*pow1*sp*d+k*(k-1)*pow2*sp**2*v+k*pow1*spp*v
        ang=pow1*v;ang[0]=0
        angy=pow1*d+(k-1)*pow2*sp*v;angy[0]=0
        a=tuple(np.asarray(x,float) for x in (s,w,7*w+y*wy,8*wy+y*wyy,ang,angy))
        if len(self.cache)>320:self.cache.clear()
        self.cache[key]=a;return a

def frequencies(grid):
    p,q,g,_=grid.gram();mode=abs(np.fft.rfft(g,axis=1)/g.shape[1]).max(axis=(0,2));top=np.argsort(mode)[-12:][::-1]
    return [[int(k),float(mode[k])] for k in top]
def main():
    root,out=map(Path,sys.argv[1:3]);out.mkdir(exist_ok=True)
    def read(name,sha=None):
        a,=root.rglob(name)
        if sha is not None and hashlib.sha256(a.read_bytes()).hexdigest()!=sha:raise ArithmeticError("wrong source parameters")
        with np.load(a) as z:return {k:z[k] for k in z.files}
    par=read('fixed-integral-K20.npz','1cb33155ab26ba212962d67243f12a7fbfd2631b341a5873d6041eee474d561f')
    prev=read('actual-fixed-metric-Cartesian-corrections.npz');z=np.r_[par['integral_parameters'].ravel(),par['beta']]
    p=frozen.original.Profile();w=Wide(p,z,20,288);closed=frozen.HalfTurn(p,z,20,288,position=w);begin=time.perf_counter()
    def grid(n,nt,shift):
        y=np.r_[0.,.5*(1-np.cos(np.pi*(np.arange(n)+shift)/n)),1.]
        _,v=closed.evaluate(y,nt,8);g=cart.Grid(v,w);old=g.price()
        for j in range(3):
            key=str(j);g=g.changed(cart.Bank(prev['edges'+key],int(prev['modes'+key])),prev['coeff'+key])
        return old,g
    old,small=grid(903,532,.821)
    original=read('independent-closed-world-and-its-actual-two-tangents.npz')
    ff=cart.Grid(original,w);quant=dict(wide_bits=np.finfo(np.longdouble).nmant,original=ff.price(),wide_before_first_three=old,wide_after_first_three=small.price(),spectrum=frequencies(small),position=float(abs(small.x-ff.x).max()),normalized_y=float(abs((small.dy[:-1]-ff.dy[:-1])/small.a[:-1,None,None]).max()),normalized_theta=float(abs((small.dt[:-1]-ff.dt[:-1])/small.r[:-1,None,None]).max()))
    print('WIDE FROZEN POSITION AUDIT',json.dumps(quant,separators=(',',':')),flush=True)
    old2,big=grid(1143,384,.271);grids=[small,big];saved={};records=[]
    for j,(n,m) in enumerate(((130,24),(246,30),(372,32))):
        # A Chebyshev angle grid resolves radial oscillations of the defining degree-288 coefficient.
        knots=.5*(1-np.cos(np.linspace(0,np.pi,n+1)));e=np.unique(np.r_[.02,knots[(knots>.02)&(knots<.999)],.999]);bank=cart.Bank(e,m)
        before=[g.price() for g in grids];A,rhs,sc=cart.normal(grids[j%2],bank);tested=[];best=None
        for damp in (1e-8,3e-12,1e-15):
            try:c=(sc*splu(A+damp*sparse.eye(A.shape[0],format='csc'),permc_spec='MMD_AT_PLUS_A').solve(rhs)).reshape(bank.n,bank.nf)
            except RuntimeError as er:tested.append(dict(damping=damp,failure=str(er)));continue
            gg=[g.changed(bank,c) for g in grids];res=[g.price() for g in gg];score=max(v['peak'] for v in res)
            tested.append(dict(damping=damp,max_coeff=float(abs(c).max()),score=score))
            if score<.998*max(v['peak'] for v in before) and (best is None or score<best[0]):best=score,c,gg,damp
        if best:
            _,c,grids,damp=best;saved['edges'+str(j)]=e;saved['coeff'+str(j)]=c;saved['modes'+str(j)]=m
        row=dict(cells=n,modes=m,accepted=best is not None,tests=tested,before=before,final=[g.price() for g in grids],elapsed=time.perf_counter()-begin)
        records.append(row);np.savez_compressed(out/'dense-physical-radial-refinements.npz',**saved)
        (out/'wide-spatial-audit.json').write_text(json.dumps(dict(wide=quant,updates=records),separators=(',',':'),allow_nan=False));print('DENSE PHYSICAL RADIAL UPDATE',json.dumps(row,separators=(',',':')),flush=True)
    _,g=grid(1281,604,.654);base=g.price()
    for j,x in enumerate(records):
        if x['accepted']:
            q=str(j);g=g.changed(cart.Bank(saved['edges'+q],int(saved['modes'+q])),saved['coeff'+q])
    final=dict(parent=48415122206,wide=quant,steps=records,held_original=base,held_final=g.price(),spectral_held=frequencies(g))
    (out/'wide-spatial-audit.json').write_text(json.dumps(final,separators=(',',':'),allow_nan=False));print('FINAL UNSEEN WIDE SPATIAL QUOTIENT',json.dumps(dict(start=base,final=final['held_final'],frequencies=final['spectral_held']),separators=(',',':')),flush=True)
if __name__=='__main__':main()
