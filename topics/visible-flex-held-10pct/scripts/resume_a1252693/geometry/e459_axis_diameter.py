"""Upper-bound the raw shoulder diameter without quadrature of its unknown mean height, conditional on its two material-axis speed bounds."""
import argparse,json,math,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent;SCRIPTS=HERE.parents[1]
sys.path.insert(0,str(SCRIPTS));sys.path.insert(0,str(HERE.parent/'twofold'))
from physical_port import audit,install
from shoulder_dirichlet import digest
from turn_profile import NODES,WEIGHTS
import tensor_interval_geometry as iv

def hull(a,b):return np.minimum(a[0],b[0]),np.maximum(a[1],b[1])
def band(a):return iv.dn(float(a)),iv.up(float(a))
def trig(x,cosine=False):
    assert max(np.max(abs(x[0])),np.max(abs(x[1])))<2.25
    y=iv.exact(0.)
    for j in range(31,-1,-1):
        c=F((-1)**(j//2),math.factorial(j)) if j%2==int(not cosine) else F(0)
        y=iv.add(iv.mul(y,x),band(c))
    # For |x|<2.25 the remainder after degree 31 is <1e-20.
    return iv.add(y,(-1e-20,1e-20))

def horner(c,t,derivative):
    p=iv.exact(np.zeros(c.shape[1:]));n=len(c)-1
    for j,cc in enumerate(c[:len(c)-derivative]):
        factor=(n-j) if derivative else 1
        p=iv.add(iv.mul(p,t),iv.scale(iv.exact(cc),factor))
    return p

def radius_bounds(turns,L,U):
    idx=np.searchsorted(turns[:,0],L,side='right')-1
    idx=np.maximum(idx,0);assert np.all(idx==np.searchsorted(turns[:,0],U,side='left')-1)
    start,rad,ang,rate,acc=turns[idx].T
    t=iv.sub((L,U),iv.exact(start));ascol=lambda z:(z[0][:,None],z[1][:,None])
    g=iv.mul(ascol(t),iv.exact(NODES[None,:]));rate0=iv.exact(rate[:,None]);acc0=iv.exact(acc[:,None])
    phi=iv.add(iv.exact(ang[:,None]),iv.mul(g,iv.add(rate0,iv.scale(iv.mul(acc0,g),.5))))
    sinp=trig(phi);cosp=trig(phi,True);wt=iv.exact(WEIGHTS[None,:])
    av=iv.interval_sum_terms(iv.mul(wt,sinp),1);radial=iv.add(iv.exact(rad),iv.mul(t,av))
    dp=iv.mul(iv.exact(NODES[None,:]),iv.add(rate0,iv.mul(acc0,g)))
    derivative=iv.add(av,iv.mul(t,iv.interval_sum_terms(iv.mul(wt,iv.mul(cosp,dp)),1)))
    truep=trig(iv.add(iv.exact(ang),iv.mul(t,iv.add(iv.exact(rate),iv.scale(iv.mul(t,iv.exact(acc)),.5)))))
    return radial,hull(derivative,truep)

def solve(source,packet,N,sub,epsilon):
    meta=json.loads((packet/'summary.json').read_text())
    assert meta['modes']==32 and meta['fixed'] and meta['solver_success'] and meta['terminal_kind']=='prescribed-physical-Dirichlet-height'
    assert digest(packet/'physical.npz')==meta['quintic_sha256'] and digest(packet/'state.npz')==meta['raw_sha256']
    install(packet.parent/'regular-port-48.json');_,obj,flow,sol=audit.read_field(source.resolve(),packet);M=obj.M
    c=sol.sol.c;x=sol.x;turns=flow.actual_turns.pieces
    assert c.shape==(6,len(x)-1,3*M+1) and x[0]==0
    assert np.all(flow.spline.c[:-1]==0) and np.all(flow.spline.c[-1]==1)
    corners=np.array(sorted(set([*x,*[z for z in turns[:,0] if x[0]<z<x[-1]],.75*flow.end])))
    extras=corners[:-1,None]+np.diff(corners)[:,None]*np.arange(1,sub)[None,:]/sub
    knots=np.unique(np.r_[corners,extras.ravel()]);low,high=knots[:-1],knots[1:]
    idx=np.searchsorted(x,low,side='right')-1
    assert np.all(idx>=0) and np.all(idx==np.searchsorted(x,high,side='left')-1)
    er=F(float(flow.warp_e));L=F(float(flow.end));assert 0<=er<F(1,2)
    def e_at(s):
        t=min(F(1),max(F(0),4*F(float(s))/L-3))
        return er*(1-t**3*(10+t*(-15+6*t)))
    es=np.array([float(e_at(v)) for v in knots]);signs=(-1.)**np.arange(1,M+1)
    co,si=iv.trig_intervals(2*np.arange(1,M+1),N)
    prefix_lo=0.;prefix_hi=0.;upper=0.;upper_positive=0.;rim=None;worst=None
    eta=iv.up(float(F(epsilon)))
    for i in range(0,len(low),8):
        u=min(len(low),i+8);jl=idx[i:u];l=low[i:u];r=high[i:u];base=x[jl]
        t=iv.sub((l[:,None],r[:,None]),iv.exact(base[:,None]))
        Y=iv.scale(horner(c[:,jl,:],t,0),obj.q);D=iv.scale(horner(c[:,jl,:],t,1),obj.q)
        a,ap=radius_bounds(turns,l,r);ys=[];ds=[]
        for sgn in (np.ones(M),signs):
            yp=iv.interval_sum_terms(iv.mul((D[0][:,1:1+M],D[1][:,1:1+M]),iv.exact(sgn)),1)
            yp=iv.add(ap,iv.add(yp,(D[0][:,0],D[1][:,0])))
            zp=iv.interval_sum_terms(iv.mul((D[0][:,2*M+1:],D[1][:,2*M+1:]),iv.exact(sgn)),1)
            bound=iv.sub(iv.add(iv.exact(1.),iv.exact(eta)),iv.square(yp))[1]
            if np.any(bound<0):raise ArithmeticError(('Axis speed bound cannot hold',i,sgn[0]))
            root=iv.up(np.sqrt(bound));ds.append((iv.dn(-root-zp[1]),iv.up(root-zp[0])))
        vlow=np.maximum(ds[0][0],ds[1][0]);vhi=np.minimum(ds[0][1],ds[1][1])
        assert np.all(vlow<=vhi)
        hl=[];hu=[]
        for j in range(u-i):
            width=iv.sub(iv.exact(r[j]),iv.exact(l[j]))
            inc=iv.mul(width,(vlow[j],vhi[j]))
            nxtlo=iv.dn(prefix_lo+inc[0]);nxthi=iv.up(prefix_hi+inc[1])
            hl.append(min(prefix_lo,nxtlo));hu.append(max(prefix_hi,nxthi));prefix_lo,prefix_hi=nxtlo,nxthi
        def coeff(sl):return Y[0][:,sl].T,Y[1][:,sl].T
        yr=iv.linear_field(coeff(slice(1,M+1)),co);yt=iv.linear_field(coeff(slice(M+1,2*M+1)),si)
        zero=Y[0][:,0,None],Y[1][:,0,None];yr=iv.add(yr,zero)
        zz=iv.linear_field(coeff(slice(2*M+1,None)),co)
        ee=(iv.dn(es[i+1:u+1,None]),iv.up(es[i:u,None]))
        delta=iv.scale(iv.mul(ee,(si[0][:1],si[1][:1])),.5)
        aa=a[0][:,None],a[1][:,None]
        X=iv.add(iv.mul(aa,trig(delta,True)),yr);Yt=iv.sub(yt,iv.mul(aa,trig(delta)))
        xy2=iv.add(iv.square(X),iv.square(Yt));Z=iv.add(zz,(np.array(hl)[:,None],np.array(hu)[:,None]))
        radii=iv.up(np.sqrt(iv.up(xy2[1]+iv.square(Z)[1])))
        positive=iv.up(np.sqrt(iv.up(xy2[1]+iv.up(np.maximum(0,Z[1])**2))))
        if float(radii.max())>upper:
            upper=float(radii.max());worst=i+int(np.unravel_index(radii.argmax(),radii.shape)[0])
        upper_positive=max(upper_positive,float(positive.max()))
        if u==len(low):rim=dict(xy_upper=float(iv.up(np.sqrt(xy2[1][-1].max()))),z_upper=float(Z[1][-1].max()),z_lower=float(Z[0][-1].min()))
    return dict(raw=meta['raw_sha256'],physical=meta['quintic_sha256'],metric=meta['annular_metric'],angles=N,radial_subdivisions=sub,cells=len(low),conditional_axis_relative_error=str(F(epsilon)),all_signs_diameter_upper=float(iv.up(2*upper)),upper_half_positive_diameter_upper=float(iv.up(2*upper_positive)),worst_material_interval=low[worst:worst+1].tolist()+high[worst:worst+1].tolist(),rim=rim,
                last_mean_bounds=[float(prefix_lo),float(prefix_hi)],scope='The original unlifted angular field defined by the complete physical PPoly, exact chart, and turn-profile 16-node radial formula; no numerical mean height values are used. Assumes only meridional speed squared <=1+epsilon along both reflection axes, and mean height zero at the equator. The positive-side result additionally requires z>=0 on the upper shoulder. A later change of the center or shared representative must be covered separately.')

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('source','packet','out'):p.add_argument('--'+k,type=Path,required=True)
    p.add_argument('--angular',type=int,default=768);p.add_argument('--sub',type=int,default=3)
    p.add_argument('--epsilon',default='1/1000000')
    a=p.parse_args();result=solve(a.source,a.packet,a.angular,a.sub,a.epsilon)
    a.out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result),flush=True)
if __name__=='__main__':main()
