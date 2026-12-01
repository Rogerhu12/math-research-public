"""Common orientation of all terminal tetrahedra under an unrestricted rigid image match."""
from functools import lru_cache
from itertools import combinations
from fractions import Fraction
from math import ceil
from time import monotonic

import numpy as np
from r938_full_initial_material_cell_distance_graph_for_unlabelled_terminal_landmarks import (
    ImageFit as DistanceFit, SCALE, encode, length_box, pair2)
from r938_outward_binary_intervals_for_the_actual_registered_strip import total
from r938_chord_and_area_derivatives_of_the_actual_spectral_curvature_and_two_ordered_contacts import (
    RootDifferential,profiles,time_weights,physical_rows)
from r938_joint_implicit_area_and_unlabelled_landmark_chord_directions_on_the_cubic_sphere import chord_differential
from scipy.optimize import linprog


def coordinate_box(lo,hi,padding):
    return tuple((int(a)-padding,int(b)+padding) for a,b in zip(lo,hi,strict=True))


def minus(a,b):
    return a[0]-b[1],a[1]-b[0]


def times(a,b):
    products=(a[0]*b[0],a[0]*b[1],a[1]*b[0],a[1]*b[1])
    return min(products),max(products)


def volume(boxes):
    base=boxes[0]
    a,b,c=([minus(u,v) for u,v in zip(box,base,strict=True)] for box in boxes[1:])
    minors=[minus(times(b[(i+1)%3],c[(i+2)%3]),times(b[(i+2)%3],c[(i+1)%3])) for i in range(3)]
    terms=[times(u,v) for u,v in zip(a,minors,strict=True)]
    return sum(t[0] for t in terms),sum(t[1] for t in terms)


def graph(cover,landmarks,threshold,source_error=0,target_error=0,limit=50000,seconds=8):
    """Exhaust or return a surviving assignment. Errors are Euclidean radii."""
    if threshold<0 or source_error<0 or target_error<0:raise ValueError('nonnegative distance budgets required')
    L=[];H=[]
    for p in landmarks:
        a,b=encode(p);L.append(a);H.append(b)
    L=np.asarray(L);H=np.asarray(H);n=len(L);m=len(cover.lo)
    if n<2:raise ValueError('two distinct source colours required')
    allowance=ceil(2*(Fraction(threshold)+Fraction(source_error)+Fraction(target_error))*SCALE)
    maximum=cover.maximum;minimum=cover.minimum
    adjacency={};target_counts={};windows={}
    for i in range(n):
        for j in range(i):
            a,b=length_box(*pair2(L,H,i,j));l=max(0,a-allowance);h=b+allowance
            if h>=1<<31:raise ArithmeticError('integer distance square budget')
            compatible=(maximum>=l*l)&(minimum<=h*h)
            rows=np.packbits(compatible,axis=1,bitorder='little')
            adjacency[i,j]=adjacency[j,i]=[int.from_bytes(v.tobytes(),'little') for v in rows]
            target_counts[i,j]=int(np.count_nonzero(compatible));windows[i,j]=(a,b)
    # Put the three Euclidean allowances in the fixed coordinate axes of the
    # initial body, after applying the unknown rigid motion to the landmarks.
    # A common translation cancels in all differences. SCALE denotes one
    # coordinate unit; determinants below use Python integers in SCALE**3.
    padding=ceil((Fraction(threshold)+Fraction(source_error)+Fraction(target_error))*SCALE)
    initial=[coordinate_box(lo,hi,padding) for lo,hi in zip(cover.lo,cover.hi,strict=True)]
    terminal=[coordinate_box(lo,hi,0) for lo,hi in zip(L,H,strict=True)]
    source={q:volume([terminal[k] for k in q]) for q in combinations(range(n),4)}
    @lru_cache(maxsize=16384)
    def target(cells):
        return volume([initial[k] for k in cells])

    visits=0;solution=None;expired=False;deadline=monotonic()+seconds
    pruned=0;target_tests=0;surviving_parities=()
    def viable(selected,colour,parities):
        nonlocal pruned,target_tests
        for others in combinations((k for k in selected if k!=colour),3):
            q=tuple(sorted((*others,colour)))
            lo,hi=source[q];v,w=target(tuple(selected[k] for k in q))
            target_tests+=1
            parities=tuple(p for p in parities if (lo<=w and v<=hi if p==1 else lo<=-v and -w<=hi))
            if not parities:
                pruned+=1
                break
        return parities
    def search(domains,selected,parities):
        nonlocal visits,solution,expired,surviving_parities
        if not domains:
            solution=dict(selected);surviving_parities=parities;return True
        if visits>=limit or monotonic()>=deadline:expired=True;return True
        visits+=1
        colour=min(domains,key=lambda i:domains[i].bit_count())
        remaining=domains[colour]
        while remaining:
            if monotonic()>=deadline:
                expired=True;return True
            bit=remaining&-remaining;remaining^=bit;cell=bit.bit_length()-1
            left={i:d&adjacency[colour,i][cell] for i,d in domains.items() if i!=colour}
            if any(not d for d in left.values()):continue
            selected[colour]=cell
            live=viable(selected,colour,parities)
            if live and search(left,selected,live):return True
            del selected[colour]
        return False
    stopped=search(dict.fromkeys(range(n),(1<<m)-1),{},(1,-1))
    excluded=not stopped
    result=dict(target_cover=list(cover.shape),scale=SCALE,threshold=str(threshold),colours=n,
        parity_pruned=pruned,volume_tests=target_tests,surviving_orientations=list(surviving_parities),
        signed_volume_candidates=[],source_position_allowance=str(source_error),target_position_allowance=str(target_error),visited_nodes=visits,
        termination='all_assignments_excluded' if excluded else ('node_or_time_limit' if expired else 'unresolved_full_assignment'),
        image_lower=str(threshold) if excluded else '0',finite_material_partners=None,blocked_candidate=None,
        compatible_ordered_pairs={str(k):v for k,v in target_counts.items()})
    if solution is not None:
        assignment=[solution[i] for i in range(n)]
        result['finite_material_partners']=[list(cover.material[j]) for j in assignment]
        for p in surviving_parities:
            options=[]
            for q,(a,b) in source.items():
                c,d=target(tuple(assignment[k] for k in q))
                if p==-1:c,d=-d,-c
                options.extend(((d-a,1,q,d),(b-c,-1,q,c)))
            if options:
                gap,sign,q,bound=min(options)
                result['signed_volume_candidates'].append(dict(indices=list(q),sign=sign,orientation=p,
                    needed_six_volume=str(Fraction(gap,SCALE**3)),target_bound=str(Fraction(bound,SCALE**3))))
        options=[]
        for i in range(n):
            for j in range(i):
                a,b=windows[i,j];p,q=assignment[i],assignment[j]
                c,d=length_box(minimum[p,q],maximum[p,q])
                # Relative to the witnessed assignment: increase source chord
                # past d, or decrease below c. A new proof still uses all cells.
                options.extend(((d+allowance-a,1,i,j,d),(b+allowance-c,-1,i,j,c)))
        gap,sign,i,j,edge=min(options)
        result['blocked_candidate']=dict(indices=[i,j],sign=sign,needed_change_units=gap,
            corresponding_cell_edge_units=edge,pair_fraction=float(Fraction(gap,SCALE)))
    return result


class OrientedFit(DistanceFit):
    def read(self,c,D,source_error,targets,target_error=0):
        X=self.base+total(self.B[:,:,None]*c[None,:,:],axis=1)
        points=[X[i] for i in range(len(self.ids))]
        result=dict(labels=self.labels,initial_diameter_upper=str(D),lower='0',relative_lower='0',proposal=None,reports=[])
        for idx,frac in enumerate(targets):
            e=Fraction(frac)*D
            if e<=Fraction(result['lower']):continue
            for cover in self.covers:
                # This tests the terminal landmarks against every true initial
                # material cell. A terminal common translation is immaterial.
                rec=graph(cover,points,e,source_error,target_error,limit=55000,seconds=6.)
                result['reports'].append(rec)
                if rec['termination']=='all_assignments_excluded':
                    result['lower']=str(e);result['relative_lower']=str(Fraction(frac));break
                blk=rec['blocked_candidate']
                if blk and (result['proposal'] is None or idx==len(targets)-1):
                    result['proposal']=dict(blk,labels=[self.labels[j] for j in blk['indices']],
                        target_relative=str(frac),target_resolution=rec['target_cover'],
                        signed_volumes=[dict(x,labels=[self.labels[k] for k in x['indices']]) for x in rec['signed_volume_candidates']])
        return result


def volume_differential(shells,op,pair,cut,P):
    sh=shells[-1];rows={tuple(v):i for i,v in enumerate(sh.mesh.labels)}
    ids=[rows[tuple(v)] for v in cut['labels']]
    X=sh.end[ids,0]+sh.B[ids,0]@op.terminal()
    a,b,c=X[1:]-X[0]
    grad=np.stack((np.cross(b,c),np.cross(c,a),np.cross(a,b)))
    grad=np.concatenate((-grad.sum(axis=0,keepdims=True),grad))
    J=np.concatenate((sh.B[ids,0].T@grad,(X-X[0]).T@grad))
    local,terminal=RootDifferential(op,1.,pair).pull(J)
    return (P[:,-1,None,None]*(local+terminal)).ravel()


def direction(shells, op, pair, active, current, trust, round_id, image_load, diameter):
    active = sorted(set(float(t) for t in active if t > 0.))
    P = profiles(shells[0].nodes, active)
    P_end = P[:, -1, None, None]
    rows, tags, values, times = [], [], [], []
    for t in active:
        pull = RootDifferential(op, t, pair)
        local = (P @ time_weights(shells[0].nodes, t))[:, None, None]
        for sh in shells:
            for k, v, J, M in physical_rows(sh, op, t, pull):
                rows.append((local*J + P_end*M).ravel())
                values.append(v)
                tags.append(k)
                times.append(t)
    if image_load is not None:
        gradient=chord_differential(shells,op,pair,image_load,P)
        if gradient is not None:
            # Deleting this edge blocks this one obtained assignment only.
            # The entire material graph is independently rebuilt on an accepted trial.
            unit=max(.035*diameter,1.e-10)
            rows.append(-image_load['sign']*gradient/unit)
            tags.append(4);values.append(1.+max(0.,image_load['pair_fraction'])/unit);times.append(1.)
        volume_scale=max(.01*diameter**3,1.e-16)
        for cut in image_load.get('signed_volumes',[]):
            gradient=volume_differential(shells,op,pair,cut,P)
            rows.append(-cut['sign']*gradient/volume_scale)
            tags.append(4);values.append(1.+float(Fraction(cut['needed_six_volume']))/volume_scale);times.append(1.)
    mat = np.asarray(rows)
    tags, values = np.asarray(tags), np.asarray(values)
    scale = np.r_[np.maximum(current, 1.e-6),1.]
    slopes = mat / scale[tags, None]
    levels = values / scale[tags]
    # Include different times and both physical grids in the descent space.
    chosen = []
    for k in range(5):
        ids = np.flatnonzero(tags == k)
        for j in ids[np.argsort(-levels[ids])[:9]]:
            chosen.append(j)
        for t in active:
            sub = ids[np.array(times)[ids] == t]
            if len(sub):
                chosen.append(sub[np.argmax(levels[sub])])
    # Each generator is a single genuine Cartesian perturbation. Column scaling
    # tempers the large Hessians of small patches before selecting directions.
    sensitivity = np.maximum(1., np.max(np.abs(slopes), axis=0))
    bank = []
    for j in dict.fromkeys(chosen):
        v = -slopes[j] / sensitivity**2
        vnorm = np.max(np.abs(v))
        if vnorm > 1.e-16:
            bank.append(v/vnorm)
    if not bank:
        return None, dict(rows=len(tags), reason='zero true physical differential')
    bank = np.stack(bank)
    D = slopes @ bank.T
    m = len(bank)
    A = np.zeros((len(tags)+1, 2*m+5))
    A[:-1, :m] = D
    A[:-1, m:2*m] = -D
    A[np.arange(len(tags)), 2*m+tags] = -1.
    A[-1, :2*m] = 1.
    cost = np.r_[np.full(2*m, 1.e-7), [1., .045, .075, .035, .13]]
    # e[0] is always the worst fixed-g operator error. Geometry and the lower
    # eigenvalue have separate budgets so one clipped quantity cannot vanish.
    cap = [1.00001, 1.003, 1.003, 1.0015, None]
    solution = linprog(cost, A_ub=A, b_ub=np.r_[-levels, trust],
                       bounds=[(0., trust)]*(2*m)+[(0., u) for u in cap], method='highs')
    meta = dict(rows=len(tags), directions=m, frame_count=len(P),
                times=active, unlabelled_signed_assignments=image_load, status=int(solution.status), message=solution.message,
                source='implicit area and chord of the same position and both short-moment rules')
    if not solution.success:
        return None, meta
    small = ((solution.x[:m]-solution.x[m:2*m]) @ bank).reshape(len(P), *op.q.shape[1:])
    step = np.einsum('pf,pkd->fkd', P, small, optimize=True)
    meta.update(max_control=float(np.max(np.abs(step))),
                predicted=(solution.x[2*m:]*scale).tolist())
    return step, meta
