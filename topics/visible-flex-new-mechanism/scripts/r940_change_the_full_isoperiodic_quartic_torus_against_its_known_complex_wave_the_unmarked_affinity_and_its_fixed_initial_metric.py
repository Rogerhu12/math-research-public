"""Test physical conformal clocks on the complete, equal-period, equal-area quartic parent."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
import allremote
from fullcheck import plusroot
from class_reserve import interp
from density_mob import Family
from normalized_physical_affinity_and_marked_mode_of_the_original_quartic_torus import Phase, DCAP, R
from sections import signed_witness

DEN = 2**26
OUT = 'new_physical_conformal_clocks_on_the_isoperiodic_torus.json'
FIELD = 'all_tested_conformal_controls_for_the_joint_affinity_and_anchored_mode.npz'


def make_phases(fam, old, times, shape):
    states = []
    for t in times:
        p = interp(t, old['times'], old['coeff'])
        s = Phase(fam, t, p, shape, states[0].ref if states else None)
        states.append(s)
    return states


def price(st, b):
    rows = [phase.at(x) for phase, x in zip(st, b)]
    obs = np.asarray([q['obs'] for q in rows])
    amp = np.linalg.norm(obs[:,1:], axis=1)
    return dict(sides=np.max([q['spectrum'] for q in rows],axis=0).tolist(),
                signed=np.max([q['balls'] for q in rows],axis=0).tolist(),
                focus=max(q['focal'] for q in rows), offsets=np.ptp(obs,axis=0).tolist(),
                affinity_end=float(abs(obs[-1,0]-obs[0,0])),
                wave_amp_end=float(abs(amp[-1]-amp[0])), wave_amp_range=float(np.ptp(amp)),
                anchored_end=float(np.linalg.norm(obs[-1,1:]-obs[0,1:])), samples=len(rows))


def proposal(st, target, spread, preference):
    if st.t == 0:
        return np.zeros(3)
    x = np.zeros(3)
    for trust in (.016,.010,.006):
        rec, J, spec, S, contacts, C = st.at(x, True)
        dist = (rec['obs']-target)/spread
        mat = []; rhs = []
        def rows(A, tail, b):
            for a,v in zip(A,np.atleast_1d(b)):
                mat.append(np.r_[a,tail]);rhs.append(v)
        for sign in (1.,-1.):
            rows(sign*J/spread[:,None],[0.,-1.],-sign*dist)
        rows(S,[-1.,0.],-spec)
        rows(C,[0.,0.],np.maximum(1.-.00002,contacts)-contacts)
        sol = linprog(np.r_[0.,0.,0.,1.,preference],A_ub=mat,b_ub=rhs,
                      bounds=[(max(-trust,-.033-v),min(trust,.033-v)) for v in x]+[(0,None)]*2,method='highs')
        if not sol.success:
            break
        value = max(rec['spectrum'])+preference*max(abs(dist))
        moved = False
        for h in (1.,.5,.25,.125,.0625):
            y=x+h*sol.x[:3];q=st.at(y)
            if max(q['balls'])>max(1.-.000015,max(rec['balls']))+2e-10:
                continue
            if max(q['spectrum'])+preference*max(abs((q['obs']-target)/spread))<value-1e-12:
                x=y;moved=True;break
        if not moved:
            break
    return x


def bounds_for_old_parent():
    # Replay only short rational combinations of the old saved interval integrals.
    # This produces upper bounds on |old X| in each complete original time slab.
    allremote.setup_data()
    raw = {}
    for f in Path('previous').glob('all-area-controls-*.txt'):
        for l in f.read_text().splitlines():
            a=l.split();raw[int(a[0])]=F(float(a[5]))
    t=np.atleast_2d(np.loadtxt(Path('world')/'actual-normal-clock.txt'))
    out=[]
    for a in t:
        delta, scale, beta=map(F,(a[-4],a[-2],a[-1]))
        out.append((float(a[4]),float(a[5]),scale*(1+delta)*raw[int(a[0])]/(1-beta)))
    return out


def directed_cost(T, controls, old):
    # All clock knots are the old conformal knots. Their exact binary values coincide.
    assert np.array_equal(T,np.array([x[0] for x in old]+[old[-1][1]]))
    radius=F(266501,10**6); cap=F(266501,10**5)
    terminal=None; reach=radius; alpha=F(0)
    for j,(_,__,X) in enumerate(old):
        def length(k):
            return plusroot(sum(F(int(x),DEN)**2 for x in controls[k]))
        b=max(length(j),length(j+1));a=X*b
        if a>=1:
            return dict(valid=False)
        alpha=max(a,alpha)
        reach=min(reach,radius*(1-a)**2/((1+a)**2+2*radius*b*(1+a)))
        if j+1==len(old):
            a=X*length(j+1)
            terminal=X*(3*a+a*a)/(1-a)
    step=lambda x,side:float(np.nextafter(float(x),-np.inf if side<0 else np.inf))
    mat=[F(33517063,10**8)-terminal/cap,F(40512910,10**8)-terminal/cap]
    unmark=F(6788113,10**8)-terminal
    return dict(valid=True,max_pole_product=step(alpha,1),guaranteed_reach=step(reach,-1),
                required_radius=float(radius),terminal_displacement=step(terminal,1),
                signed_over_cap=[step(x,-1) for x in mat],unmarked=step(unmark,-1))


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    fam=Family(p);old=np.load(p/'geometry-reserved-canonical-conformal-controls.npz')
    T=old['times'];whole=bounds_for_old_parent()
    states=make_phases(fam,old,T,(43,49))
    obs=np.array([s.at(np.zeros(3))['obs'] for s in states])
    target=obs[0];spread=np.maximum(np.ptp(obs,axis=0),[.0001,.001,.001])
    FD=[]
    for s in [states[len(T)//2],states[-1]]:
        b=np.array([.002,-.003,.001]);dv=np.array([.7,.1,-.3]);h=1e-6
        du=(s.at(b+h*dv)['obs']-s.at(b-h*dv)['obs'])/(2*h)
        FD.append(float(max(abs(du-s.at(b,True)[1]@dv))))
    if max(FD)>2e-7:
        raise ArithmeticError('physical harmonic-measure or affinity derivative')
    seen={};candidates=[];labels=[]
    def put(name,x):
        key=x.tobytes()
        if key not in seen:
            seen[key]=len(candidates);candidates.append(x);labels.append(name)
    put('original',np.zeros((len(T),3),np.int64))
    for w in (.025,.12,.45):
        v=np.array([proposal(s,target,spread,w) for s in states])
        for gain in (1.,.5,.25,.125,.0625,.03125):
            put([w,gain],np.rint(gain*v*DEN).astype(np.int64))
    del states
    np.savez_compressed(out/FIELD,times=T,denominator=DEN,coefficients=candidates)
    dense=np.unique(np.r_[T,(T[1:]+T[:-1])*.5,(np.arange(53)+.381)/53])
    z=make_phases(fam,old,dense,(75,83));records=[]
    for i,knots in enumerate(candidates):
        b=np.array([interp(t,T,knots/DEN) for t in dense])
        q=price(z,b);q['clock']=labels[i];q['directed']=directed_cost(T,knots,whole)
        q['nonzero']=bool(np.any(knots))
        records.append(q)
    base=records[0];choices=[]
    for i,q in enumerate(records[1:],1):
        d=q['directed']
        if not d['valid'] or min(d['signed_over_cap'])<=.3 or d['unmarked']<=0:
            continue
        if max(q['signed']+[q['focus']])>=1 or max(q['sides'])>=max(base['sides'])-1e-10:
            continue
        if q['wave_amp_end']>=base['wave_amp_end'] or q['affinity_end']>=base['affinity_end']:
            continue
        choices.append(i)
    choice=min(choices,key=lambda i:max(records[i]['sides'])) if choices else None
    # Independent endpoint-label search is additional information, not the directed budget above.
    if choice is not None:
        b=candidates[choice][-1]/DEN
        X=z[0].positions(np.zeros(3));Y=z[-1].positions(b)
        records[choice]['sampled_signed_witnesses']=[signed_witness(X,Y,sg) for sg in (1,-1)]
    report=dict(finished=True,choice=choice,finite_difference=FD,shape=[75,83],times=len(dense),
                old_quadrature_period_residue=max(s.error for s in z),trials=records)
    (out/OUT).write_text(json.dumps(report))
    print('actual conformal affinity and anchored wave',len(dense),FD,base,'selected',choice,
          records[choice] if choice is not None else min(records[1:],key=lambda x:x['wave_amp_end'],default=None),flush=True)

if __name__=='__main__':
    main()
