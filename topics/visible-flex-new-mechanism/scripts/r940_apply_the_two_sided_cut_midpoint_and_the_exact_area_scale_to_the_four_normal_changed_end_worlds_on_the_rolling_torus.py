"""Select a continuous second regular parallel using two separate cut sides.
Inspect the area-forced scaling, its full metric, harmonic classes, and the
separate marked-motion-preserving expansion at the same physical sites.
"""
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.spatial import cKDTree
from wave_area_tube import parent,basis,actual,MODES
from finite_contact_gauged_movie import pairbank
from endpoint_hodge_geometry_world import KNOTS,getq
from five_time_anchored_product_charts import Surface
from constant_area_parallel_repair import frame,material,report
from harm_world import Periods

R=.263241983

def bound_normal_stage(raw,controls):
    # Every saved binary scalar/vector is taken as an exact rational.
    q=lambda x:Fraction(float(x))
    norm=1+Fraction(1,10**13)
    accum=[[Fraction(0),Fraction(0),Fraction(0)] for _ in KNOTS]
    for row,coef in zip(raw,controls):
        j=int(row[0]);u=row[4:7];w=q(row[7]);v=abs(q(coef))
        if sum(q(x)**2 for x in u)>norm**2:raise ArithmeticError('saved normal vector norm')
        for i,x in enumerate((2*v*norm,8*v*norm/w,v*w*norm)):
            accum[j][i]+=x
    a=max(v[0] for v in accum);b=max(v[1] for v in accum)
    rho=Fraction(702315,10**8)
    lower=(1-a)**2*rho/(1+a+b*rho)
    if a>=1 or lower<=Fraction(42,10000) or accum[-1][2]>=Fraction(13501,10**7):
        raise ArithmeticError(('regular parallel width',float(a),float(b),float(lower)))
    return [str(a),str(b),str(accum[-1][2]),str(lower)]

def geom(W):
    N,rho,G,k,V=frame(W);T=W[:,1:3]
    II=np.einsum('nic,nc->ni',W[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    return W[:,0],T,N,-II@np.linalg.solve(G,T),rho,k

def full_sides(x,n,k,allowed):
    sides=np.array([max(0.,-k[:,0].min()),max(0.,k[:,1].max())])
    for i in range(0,len(x),60):
        j=slice(i,min(i+60,len(x)));d=x[None]-x[j,None]
        dd=np.einsum('abi,abi->ab',d,d)
        mask=allowed[j];v=np.where(mask,2*np.einsum('abi,ai->ab',d,n[j])/np.where(mask,dd,1.),0.)
        sides=np.maximum(sides,[-v.min(),v.max()])
    return sides

def nearby(x,n,k,scale):
    side=[];ij=[];r=R/scale
    tr=cKDTree(x)
    for sign in (-1,1):
        _,ids=tr.query(x+sign*r*n,k=min(32,len(x)));d=x[ids]-x[:,None]
        ds=np.einsum('nvi,nvi->nv',d,d)
        val=2*sign*r*np.einsum('nvi,ni->nv',d,n)/np.maximum(ds,1e-25)
        val[ds<1e-14]=-np.inf;i,j=np.unravel_index(val.argmax(),val.shape)
        side.append(val[i,j]);ij.extend((i,ids[i,j]))
    return [r*(-k[:,0]).max(),r*k[:,1].max(),*side],ij

def calculate(g,n,sh,Q,d,scale,href):
    X,T,N,dN,rho,k=g
    x=X+d*N;T=(T+d*dN)*scale;kk=k/(1-d*k)
    G=T@T.transpose(0,2,1);ev=np.linalg.eigvalsh(Q@G@Q.transpose(0,2,1))
    po=Periods(T[:n].reshape(*sh,2,3));kvec=2*np.pi*MODES
    f=(np.exp(1j*np.einsum('...i,ki->...k',po.U,kvec))*po.density[...,None]).mean((0,1))/po.density.mean()
    geom_price,ids=nearby(x,N,kk,scale)
    H=np.linalg.eigvalsh(href@po.H@href.T)
    metrics=[max(1-ev[:,0].min(),ev[:,1].max()-1),max(abs(H-1)),po.density.mean(),*geom_price]
    ids.extend([int(np.argmin(k[:,0])),int(np.argmax(k[:,1])),int(ev[:,0].argmin()),int(ev[:,1].argmax())])
    return metrics,abs(f),ids

def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);s=Surface(p)
    a=dict(np.load(p/'full_changed_world_and_marked_periods_with_independent_compact_terminal_moves.npz'))
    v=dict(np.load(p/'registered_normal_neighbors_and_true_harmonic_amplitudes_on_the_rolling_torus.npz'))
    layers=list(zip(a['prior_axes'],a['prior_layers']));att=v['attenuation_caps']
    fs=[(int(z[0]),z[1:4],z[4:7],z[7]) for z in v['spec']];c=v['controls'];budget=bound_normal_stage(v['spec'],c)
    def world(t,q):
        W=parent(s,t,q,a,layers,att)
        return actual(basis(W,q,t,(1,1),None,fs),c)
    old=v['metrics'][:,1];ht=v['held_times']
    worst=np.unique(np.r_[old[:,0].argsort()[-17:],old[:,3].argsort()[-35:],old[:,4].argsort()[-30:]])
    refs=np.unique(v['feet'][worst].reshape(-1,2),axis=0)
    bb=np.unique(np.vstack([material((25,31),.588),refs]),axis=0);mask=pairbank(bb)
    ts=np.unique(np.r_[KNOTS,ht[::6],ht[worst],np.arange(33)/32]);off=[];raw=[];side=[]
    for t in ts:
        xx,T,N,dN,rho,k=geom(world(t,bb));kv=full_sides(xx,N,k,mask)
        # Cap the trial inverse bounds away from zero only in the numerical selector.
        minus,plus=1/np.maximum(kv,1e-8)
        d=(plus-minus)/2
        radius=min(.00375,.18*t,.00039+.09*(1-t))
        off.append(np.clip(d,-radius,radius));raw.append(d);side.append(kv)
    curve=PchipInterpolator(ts,off);assert off[0]==0
    # Shape-preserving PCHIP remains inside its consecutive nodal range.
    # The full |d|<=.00375 and terminal |d|<=.00039 lie in the exact transferred tube.
    sh=(43,53);grid=material(sh,.307);n=len(grid)
    q=np.vstack([grid,np.unique(np.vstack([refs,v['feet'][::4].reshape(-1,2),s.extra]),axis=0)])
    Q=getq(s,q);aquad=material((53,61),.473)
    def am(t):
        W=world(t,aquad);_,rho,_,k,_=frame(W)
        return rho.mean(),(rho*k.mean(axis=1)).mean()/rho.mean()
    A0,_=am(0.);h0=Periods(world(0.,q)[:n,1:3].reshape(*sh,2,3)).H;h0=np.linalg.inv(np.linalg.cholesky(h0))
    held=np.unique(np.r_[ts,ht,(ts[1:]+ts[:-1])/2,(np.arange(91)+.276)/91])
    prices=[];amplitudes=[];feet=[];grids=[];sc=[];dts=[]
    for t in held:
        A,h=am(t);d=float(curve(t));s0=(A0/A)**.5;scale=(A0/(A*(1-2*d*h)))**.5
        if scale<.98 or scale>1.02:raise ArithmeticError(('unexpected normalization',t,scale))
        g=geom(world(t,q));values=[];masses=[];ids=[]
        # Zero offset with area normalization, selected offset with area normalization,
        # and the expansion-only version that preserves the signed endpoint guarantee.
        for shift,fac in ((0.,s0),(d,scale),(d,max(scale,1.))):
            val,m,f=calculate(g,n,sh,Q,shift,fac,h0);values.append(val);masses.append(m);ids.append(q[f])
        prices.append(values);amplitudes.append(masses);feet.append(ids[1]);dts.append(d)
        # Independent area-rule discrepancy, measured on the actual changed parallel.
        grids.append([A,h,values[1][2]/A0-1]);sc.append([s0,scale,max(scale,1)])
    P=np.array(prices);MM=np.array(amplitudes);sc=np.array(sc)
    summary=dict(work=len(ts),held=len(held),defining_sites=len(bb),inspection=len(q),area_rule=len(aquad),
        normal_stage_rational=[str(x) for x in budget],selected_offset_range=[min(dts),max(dts)],
        unclipped_midpoint_range=[min(raw),max(raw)],end_offset=float(off[-1]),end_scale=sc[-1].tolist(),
        scale_range=np.stack([sc.min(axis=0),sc.max(axis=0)]).tolist(),
        ordinary_gram_and_H=P[:,:,:2].max(axis=0).tolist(),signed_focal_then_chord=P[:,:,3:].max(axis=0).tolist(),
        all_mode_span_max=np.ptp(MM,axis=0).max(axis=1).tolist(),
        area_rule_relative_disagreement=float(np.max(np.abs(np.array(grids)[:,2]))))
    np.savez_compressed(out/'real_second_parallel_midpoint_on_the_four_normal_steps.npz',offset_times=ts,offset=off,
        inverse_cut_samples=side,raw_midpoint=raw,held_times=held,actual_offset=dts,
        scales=sc,metrics=P,amplitudes=MM,feet=feet,area_mean_and_disagreement=grids)
    report(out,'two-directed-sides-and-the-required-total-area-on-the-endpoint-normal-changes.json',summary)
    print('real-two-sided-midpoint-and-prescribed-area',summary,flush=True)
if __name__=='__main__':main()
