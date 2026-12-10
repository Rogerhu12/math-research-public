"""Audit the unresolved subset of slab zero with one correlated area differential integral and the actual material jets."""
import json
import subprocess
import zipfile
from fractions import Fraction
from pathlib import Path
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
from actual_focal_samples import approx,box_value,sample,SH,at,fr,exact_parameter,param_numeric
from material_area_jet import area_jet,fraction
from adaptive_raw_diameter import refine
from finish_only_full_joint_focal_remainder import actual
from physical_clock_coupled_curvature_replay import DRIVER
from telescoped_second_curvature_slab import segment_box
from cover_released_conformal import source,edit
from conformal_weighted_area import DEN
from constant_area_parallel_repair import report

def decode(p,tail):
    r=p[tail[:,0]].copy()
    d=tail[:,1];i=tail[:,2]
    if np.any(d<r[:,5]) or np.any(i>>(d-r[:,5])!=r[:,6]):raise ArithmeticError('clock not in actual parent')
    r[:,5]=d;r[:,6]=i
    level=tail[:,3];address=tail[:,4]
    for j in range(int(level.max())):
        active=level>j;digit=(address>>(3*np.maximum(0,level-j-1)))&7
        if np.any(digit[active]>5):raise ArithmeticError('address axis')
        for ax in range(3):
            use=np.flatnonzero(active&(digit//2==ax));k=1+2*ax
            r[use,k]+=1;r[use,k+1]=2*r[use,k+1]+(digit[use]&1)
    return r

def compress(r):
    depth=int(r[:,[1,3,5]].sum(1).max())
    def volume(x):
        a,b=np.unique(x[:,[1,3,5]].sum(1),return_counts=True)
        return sum(int(n)<<(depth-int(k)) for k,n in zip(a,b))
    old=volume(r)
    while True:
        start=len(r)
        for k in (1,3,5):
            elig=r[:,k]>0;child=r[elig];par=child.copy();par[:,k]-=1;par[:,k+1]//=2
            order=np.lexsort(par.T[::-1]);a=par[order];same=np.all(a[1:]==a[:-1],axis=1)
            if np.any(same[1:]&same[:-1]):raise ArithmeticError('repeated dyadic siblings')
            left=np.flatnonzero(same);ii=order[left];jj=order[left+1]
            if np.any((child[ii,k+1]^child[jj,k+1])!=1):raise ArithmeticError('overlapping dyadic descendants')
            keep=np.ones(len(child),dtype=bool);keep[ii]=False;keep[jj]=False
            r=np.vstack((r[~elig],child[keep],a[left]))
        if len(r)==start:break
    if volume(r)!=old:raise ArithmeticError('dyadic measure loss')
    return r

def get_diameter(K,maps,proof):
    b0=maps['centers'][0]/int(maps['denominator'])
    def world(q):
        x=approx(K[0],np.atleast_2d(q)%1.)[:,0];s=np.sum(x*x,axis=1)
        return (x-s[:,None]*b0)/(1-2*(x@b0)+(b0@b0)*s)[:,None]
    grid=np.stack(np.meshgrid(np.arange(127)/127,np.arange(139)/139,indexing='ij'),-1).reshape(-1,2)
    X=np.concatenate([world(q) for q in np.array_split(grid,30)])
    i=np.arange(701)+.5;z=1-2*i/len(i);v=2*np.pi*i/((1+np.sqrt(5))/2)
    vec=np.column_stack((np.sqrt(1-z*z)*np.cos(v),np.sqrt(1-z*z)*np.sin(v),z))
    pairs=[]
    for chunk in np.array_split(vec,14):
        values=X@chunk.T;pairs.extend(zip(values.argmin(0),values.argmax(0)))
    pairs=sorted({tuple(sorted(p)) for p in pairs},key=lambda p:-np.linalg.norm(X[p[0]]-X[p[1]]))
    tr=proof['diameter_tree'];best=(arb(int(tr['sq'])).sqrt()/2**24-2*arb(float(tr['rounding']))).lower()
    bb=[fr(Fraction(int(v),int(maps['denominator']))) for v in maps['centers'][0]]
    def actual_position(q):
        x=at(K[0],q,DEN,(0,0));xx=sum(v*v for v in x);w=1-2*sum(u*v for u,v in zip(bb,x))+sum(u*u for u in bb)*xx
        return [(v-xx*u)/w for v,u in zip(x,bb)]
    pair=None
    for a,b in pairs[:12]:
        seed=np.r_[grid[a],grid[b]]
        fun=lambda y:-np.linalg.norm(np.diff(world(y.reshape(2,2)),axis=0))
        opt=minimize(fun,seed,method='L-BFGS-B',bounds=[(v-.04,v+.04) for v in seed],options={'ftol':1e-15,'maxiter':45})
        q=opt.x.reshape(2,2)%1.;A=actual_position(q[0]);B=actual_position(q[1])
        val=sum((x-y)**2 for x,y in zip(A,B)).sqrt().lower()
        if val>best:best=val;pair=q.tolist()
    return best,pair

def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    K,ts,maps,proof=actual(p)
    initial=np.load(p/'input_material_boxes_and_correlated_clock_bounds_for_the_last_true_full_step_cells.npz')
    rec=json.loads((p/'last_first_slab_of_the_full_step_under_its_own_matched_area_and_clock.json').read_text())
    if rec['counts']!=[625,4364908,0,155743,2050039] or ts[0]!=0:raise ArithmeticError('actual timed remainder')
    with zipfile.ZipFile(Path('..')/'saved.zip') as z:
        names=[n for n in z.namelist() if Path(n).name=='remaining-clock-matched-rectangles.txt']
        if len(names)!=1:raise ArithmeticError('one exact ancestor address file needed')
        with z.open(names[0]) as stream:tail=np.loadtxt(stream,ndmin=2,dtype=np.int64)
    if len(tail)!=rec['counts'][-1]:raise ArithmeticError('truncated scientific certificate')
    r=compress(decode(initial['pieces'],tail));del tail
    theta=17;mask=set()
    for d,i in r[:,5:7]:
        if d>=theta:mask.add(int(i)>>(int(d)-theta))
        else:mask.update(range(int(i)<<(theta-int(d)),(int(i)+1)<<(theta-int(d))))
    ix=np.array(sorted(mask),dtype=np.int64);D=2**theta
    cover=np.array([segment_box(ts,0,Fraction(int(i),D),Fraction(int(i)+1,D),maps) for i in ix],np.int64)
    hmax=Fraction(int(ix[-1])+1,D);origin,der=area_jet(K,maps,cover,hmax,o)
    A=arb(proof['raw_area'][0][0]).union(arb(proof['raw_area'][0][1]))
    last=json.loads((p/'continuous_selected_real_period_informed_full_step_focal_and_chord_remainders_covered_with_their_immediate_physical_gauge.json').read_text())
    cap=arb(last['raw_diameter_cap']).upper();floor,feet=get_diameter(K,maps,proof)
    if not floor<cap:raise ArithmeticError('diameter certificate order')
    cap,diameter_counts=refine(K,maps,cap,floor,o)
    root={(int(d),int(i)):int(n) for d,i,n,*_ in initial['times']}
    entries=[];data=[];previous=[]
    for i,box in zip(ix,cover):
        lo=arb(int(i))/D;hi=arb(int(i)+1)/D;h=lo.union(hi)
        b=[(arb(int(box[j]))/2**45).union(arb(int(box[j+3]))/2**45) for j in range(3)]
        frac=fraction(der,origin,h,b,A)
        if not frac>0:raise ArithmeticError('area ratio dropped')
        bound=cap*frac.sqrt()/10
        n=int(np.ceil(float(bound.upper())*2**42))+2
        if not arb(n)/2**42>bound:raise ArithmeticError('radius rounding')
        parent_r=root[13,int(i)>>(theta-13)]
        data.append([float(frac.lower()),float(frac.upper())]);previous.append(parent_r)
        entries.append([theta,int(i),min(n,parent_r),*map(int,box)])
    print('actual focused first-slab area differential',len(r),len(ix),str(floor),str(cap),list(map(str,der)),flush=True)
    # Choose genuine material points near the surviving boxes. The sampling guides optimization only.
    take=np.arange(0,len(r),max(1,len(r)//1600));x=r[take]
    mid=(x[:,[2,4,6]]+.5)/np.exp2(x[:,[1,3,5]])
    u=.5-np.sin(np.arcsin(1-2*mid[:,2])/3)
    sites=np.column_stack((u,(x[:,0]//SH[1]+mid[:,0])/SH[0],(x[:,0]%SH[1]+mid[:,1])/SH[1]))
    seed=rec['point'];sites=np.vstack((sites,[float(seed['time'])/ts[1],*seed['coordinates']]))
    simple=np.ones(6);d1=np.array([float(v.mid()) for v in der[:4]]);A0=float(A.mid())
    bbase=np.array([float(v.mid()) for v in origin])
    def score(yy):
        yy=np.atleast_2d(yy);t=yy[:,0]*ts[1];h=yy[:,0]**2*(3-2*yy[:,0]);bb=param_numeric(maps,t)-bbase
        factor=np.sqrt(1+(d1[0]*h+bb@d1[1:])/A0)
        return sample(K,ts,maps,0,yy,simple,1.)*factor
    scores=np.concatenate([score(block) for block in np.array_split(sites,max(1,int(np.ceil(len(sites)/256))))])
    slab=np.load(p/'slab_input_bounds_for_the_actual_released_physical_eighty_over_256_conformal_world.npz')['area'][0]
    point=[];used=set();domain_lo=np.minimum(np.rint(bbase*2**45).astype(np.int64),cover[:,:3].min(0));domain_hi=np.maximum(np.rint(bbase*2**45).astype(np.int64),cover[:,3:].max(0))
    for it in np.argsort(-scores):
        y=sites[it];key=tuple(np.rint(y*np.array([32,4*SH[0],4*SH[1]])).astype(int))
        if key in used:continue
        used.add(key)
        fun=lambda v:-score(v)[0]
        fit=minimize(fun,y,method='L-BFGS-B',bounds=[(0,1),*[(max(0,x-.015),min(1,x+.015)) for x in y[1:]]],options={'ftol':1e-15,'maxiter':50})
        for q in (fit.x,y):
            raw=box_value(K,ts,maps,0,q,slab,floor,A.upper());t=raw['time']
            u=Fraction(float(t))/Fraction(float(ts[1]));h=u*u*(3-2*u);param=exact_parameter(maps,t);value=arb(raw['radius_ratio_lower'])
            if h<=hmax and all(Fraction(lo,2**45)<=v<=Fraction(hi,2**45) for lo,hi,v in zip(map(int,domain_lo),map(int,domain_hi),param)):
                fratio=fraction(der,origin,fr(h),[fr(v) for v in param],A)
                value=max(value,(floor*arb(raw['raw_curvature'])*fratio.sqrt()/10).lower())
            point.append(dict(time=t,coordinates=raw['coordinates'],direction=raw['ray'],directed_lower=str(value)))
        if max(arb(v['directed_lower']) for v in point)>1 or len(used)>=12:break
    best=max(point,key=lambda v:float(arb(v['directed_lower']).mid()))
    start=dict(previous=48468659158,ancestors=2050039,rectangles=len(r),bins=len(ix),true_initial_raw_diameter_lower=str(floor),diameter_pair=feet,diameter_counts=diameter_counts,upper=str(cap),area_jet=list(map(str,der)),point=best)
    report(o,'focused_true_initial_area_curvature_and_diameter_payments_of_the_full_torus_step.json',start)
    print('selected actual focal direction after the shared area derivative and new diameter lower',best,flush=True)
    if arb(best['directed_lower'])>1:return
    np.savetxt('joint-clock-area-bounds.txt',entries,fmt='%d');np.savetxt('joint-clock-rectangles.txt',r,fmt='%d')
    pre=source().rsplit('int main(int argc,char**argv){',1)[0]
    pre=edit(pre,'ofstream frem;','int current_rect=0,segment_depth=0;long long segment_index=0;ofstream frem;')
    pre=edit(pre,'if(level>=16||fuel>=3500)','if(level>=11||fuel>=450)')
    pre=edit(pre,'frem<<phase<<" "<<tile<<" "<<level<<" "<<addr','frem<<current_rect<<" "<<segment_depth<<" "<<segment_index<<" "<<level<<" "<<addr')
    Path('matched.cpp').write_text('#include <map>\n'+pre+DRIVER)
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','matched.cpp','-o','matched'],check=True)
    bank=o/'world-time-spline-sites.bin';(K[:2].astype('<f8')/DEN).tofile(bank)
    try:subprocess.run(['./matched'],check=True)
    finally:bank.unlink(missing_ok=True)
    n=np.loadtxt(o/'final-clock-matched-interior-curvature-counts.txt',ndmin=1,dtype=int)
    if n[0]!=len(r):raise ArithmeticError('actual residual leaf coverage')
    np.savez_compressed(o/'exact_reduced_full_step_residual_rectangles_and_area_jet_bins.npz',pieces=r,entries=np.array(entries),old_radii=previous,area_ratios=np.array(data))
    start['counts']=n.tolist()
    report(o,'focal_status_of_the_full_torus_after_correcting_only_the_actual_residual_leaf_area_and_clock.json',start)
    print('true whole residual focal verdict',n.tolist(),flush=True)

if __name__=='__main__':main()
