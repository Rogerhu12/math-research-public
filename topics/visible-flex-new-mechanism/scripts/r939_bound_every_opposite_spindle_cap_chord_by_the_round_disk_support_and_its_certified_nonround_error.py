"""Directed opposing-disk support at all times using the exact full round-disk comparator."""
from fractions import Fraction as F
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
from scipy.optimize import minimize
import r939_enclose_every_time_control_and_all_three_meridional_jets_of_the_complete_fourier_spindle_body as proof


def halve(q):
    rows=[q]
    for i in range(3):rows.append((rows[-1][1:]+rows[-1][:-1])/2)
    return np.array([r[0] for r in rows]),np.array([r[-1] for r in rows[::-1]])


def interval(strand):
    a,b=min(strand),max(strand)
    return arb(proof.av((a+b)/2),proof.av((b-a)/2))


def rational_bounds(x):
    m=1<<24
    lo=int(np.floor(m*float(x.lower())))-1;hi=int(np.ceil(m*float(x.upper())))+1
    a,b=F(lo,m),F(hi,m)
    if not (x>proof.av(a) and x<proof.av(b)):raise ArithmeticError('directed conversion')
    return a,b


def normal(quat):
    x,y,z,w=quat;d=x*x+y*y+z*z+w*w
    return [(2*x*z+2*y*w)/d,(2*y*z-2*x*w)/d,1-2*(x*x+y*y)/d]


def nonround(hlo,hhi,S,alpha):
    # Pointwise Euclidean error relative to the h=1 disk in the same polar frame.
    hmax=proof.av(hhi);hmin=proof.av(min(hlo,F(1)))
    hdiff=proof.av(max(abs(hlo-1),abs(hhi-1)))
    h2diff=proof.av(max(abs(hlo*hlo-1),abs(hhi*hhi-1)))
    d=(1-hmax**2*alpha.sin()**2).sqrt()
    ex=S*h2diff*alpha**3/(3*(d+alpha.cos()))
    ey=S*hdiff*(alpha/hmin)**3/3
    ez=S*hdiff*(alpha/hmin)**2/2
    return (ex**2+ey**2+ez**2).sqrt()


def disk(c,S,alpha):
    low,high=rational_bounds(c);low=max(low,F(-1));high=min(high,F(1))
    if low>high:raise ArithmeticError('normal projection')
    a=proof.av(low);b=proof.av(high)
    near=0 if low<=0<=high else min(abs(low),abs(high))
    on_boundary=S*((1-proof.av(near)**2).sqrt()*alpha.sin()-a*(1-alpha.cos()))
    if b<alpha.cos():return on_boundary
    interior=S*(1-a)
    return (interior+on_boundary+abs(interior-on_boundary))/2


def unit_vec(q):
    q=np.asarray(q,dtype=float);return q/np.linalg.norm(q)


def sample_support(c,S,alpha):
    c=np.clip(c,-1.,1.)
    if c>=np.cos(alpha):return S*(1-c)
    return S*(np.sqrt(max(0.,1-c*c))*np.sin(alpha)-c*(1-np.cos(alpha)))


def certify(q,alpha,S):
    delta=q[:,3:6]-q[:,:3]
    v=(q[0]+3*q[1]+3*q[2]+q[3])/8
    dp=np.array(v[3:6]-v[:3],dtype=float)
    n0=np.array(normal(v[6:10]),float);n1=np.array(normal(v[10:14]),float)
    def score(e):
        e=unit_vec(e)
        return float(e@dp)-sample_support(e@n0,float(S),float(alpha))-sample_support(-e@n1,float(S),float(alpha))
    seed=unit_vec(dp)
    opt=minimize(lambda e:-score(e),seed,method='Nelder-Mead',options=dict(maxiter=150,xatol=1e-8,fatol=1e-9))
    e=proof.fractions(unit_vec(opt.x));ne=sum(proof.av(w)**2 for w in e).sqrt()
    d0=proof.av(min(sum(x*y for x,y in zip(e,d)) for d in delta))/ne
    err=[];width=[]
    for j in range(2):
        quat=np.array([interval(q[:,6+4*j+i]) for i in range(4)])
        Nj=normal(quat);c=sum(proof.av(x)*y for x,y in zip(e,Nj))/ne
        width.append(disk(c if j==0 else -c,S,alpha))
        hh=q[:,14+j];err.append(nonround(min(hh),max(hh),S,alpha))
    bound=d0-sum(width)-sum(err)
    return bound,dict(direction=[str(x) for x in e],pole_support=str(d0),round_width=list(map(str,width)),
                      nonround_error=list(map(str,err)),gap=str(bound))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);ctx.prec=144
    z=np.load('input/movie-0.npz')
    T=proof.spline_controls(z['times']);caps=[]
    for field in ['C_0','C_1','quat_0','quat_1']:
        caps.append(T@proof.fractions(z[field]))
    for side in range(2):
        caps.append((T@proof.fractions(z[f'h_phase_yaw_{side}'][:,0]))[:,:,None])
    qs=np.concatenate(caps,axis=2)
    a,S=proof.av(proof.frac(z['inner'])),proof.av(proof.frac(z['S']))
    threshold=proof.av(F('1.432'));leaves=[];failed=[];total=0
    prior=json.loads(Path('atlas/summary.json').read_text())['polar_caps']['opposite_disk_gap_projected']
    inherited=[]
    for i,q in enumerate(qs):
        stored=arb(prior[i])
        if stored>threshold:
            inherited.append(dict(epoch=i,gap=prior[i]));continue
        work=[(q,0,0)]
        while work:
            node,level,index=work.pop()
            b,rec=certify(node,a,S);total+=1
            rec.update(epoch=i,level=level,index=index)
            if b>threshold:leaves.append(rec)
            elif level<cfg['max_level']:
                first,last=halve(node)
                work.extend([(last,level+1,2*index+1),(first,level+1,2*index)])
            else:failed.append(rec)
    report=dict(intervals=total,certified_leaves=leaves,inherited=inherited,unresolved=failed,
                min_certified=min((rational_bounds(arb(v['gap']))[0] for v in [*leaves,*inherited]),default=F(0)).__str__())
    (out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    print('CROSS_CAPS',json.dumps(dict(tested=total,certified=len(leaves),inherited=len(inherited),unresolved=len(failed),
                   min_certified=report['min_certified'],
                   lowest_open=min((float(arb(v['gap'])) for v in failed),default=None))),flush=True)


if __name__=='__main__':
    main()
