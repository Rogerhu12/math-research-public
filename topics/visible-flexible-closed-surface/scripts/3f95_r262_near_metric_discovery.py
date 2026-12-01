"""Release the actual initial curvature branch inside a hard paired-metric budget."""
import gc
import hashlib
from pathlib import Path
from collections import Counter
import resource

import numpy as np
from scipy.sparse import csr_matrix, vstack


SOFT = {'own-initial-elliptic-branch', 'own-initial-curvature-release'}
RETAINED = 'own-initial-retained-principal'
PERSISTED = 'retained-physical-principal-ray'


def observe(C, sliced):
    parent = sliced.Grid

    class Grid(parent):
        def cone_debts(self, c, details=False):
            result, debt, ref = super().cone_debts(c, True)
            positive = np.maximum(debt, 0.)
            result['positive_debt_sum_squared'] = float(np.vdot(positive, positive))
            result['all_material_time_points'] = int(debt.size)
            return (result, debt, ref) if details else result

    sliced.Grid = C.R.B.Grid = Grid


def objective(rows):
    total = sum(r['all_material_time_points'] for r in rows)
    return (max(r['coorientation_max_debt'] for r in rows),
            sum(r['positive_debt_sum_squared'] for r in rows) / total)


def improves(old, new):
    if new[0] > old[0] or not np.isfinite(new).all():
        return False
    return (new[0] < old[0] - max(1e-12, old[0]*1e-8)
            or new[1] < old[1] - max(1e-18, old[1]*1e-8))


def install(C, restore, pricing, physical_geometry, ceiling, mean_module=None, previous_zero=None, retained_step=None, mask_events=None, physical_stage=None, physical_radius=2., separate_trial=None):
    if not np.isfinite(ceiling) or ceiling <= 0:
        raise ValueError('positive finite paired metric ceiling is required')

    compact = __import__('importlib').import_module('3f95_r262_bounded_contact_csr') if mask_events is not None else None
    def resource_event(stage, **fields):
        if compact is not None:
            C.R.emit(stage,peak_rss_KiB=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,**fields)

    stage = __import__('importlib').import_module('3f95_r262_near_physical_stage') if physical_stage else None

    soft_labels = ['all-positive-squared-mean'] if mean_module is not None else sorted(SOFT)
    C.R.emit('actual-near-metric-discovery-policy',source=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
             paired_metric_ceiling=ceiling,hard_geometry_with_dynamic_initial_branch=True,
             soft_contact_kinds=soft_labels,complete_hessian=True,minimum_line_fraction=1/128)

    def make_contacts(grids, c):
        return C.Contacts(grids, c, grids[0].s.curvature_search)

    def refresh(contacts, trial, retained, old_max):
        for key in tuple(contacts.walls):
            if key[0] == PERSISTED:
                del contacts.walls[key]
        contacts.add(trial)
        c = contacts.c
        # The release heuristic substitutes a weak principal row at h=0
        # for an obstructed positive-time row. Keep the nonlinear maximum
        # guard visible to the LP on the actual current branch as well.
        for key in list(contacts.walls):
            if key[0]=='linearized-branch-maximum':
                del contacts.walls[key]
        for ig,grid in enumerate(contacts.gs):
            _report,debt,ref=grid.cone_debts(trial,True)
            for at in C.sites(grid,debt,.95*old_max,per_chart=2):
                ih,ix,iu=at
                if not ih:
                    continue
                sign=float(ref['sign'][ix,iu])
                vals,dirs=C.principal(C.actual_six(grid,trial,at))
                current=C.actual_six(grid,c,at)
                signed=sign*vals
                for kk in np.flatnonzero(signed<=min(signed)+1e-10):
                    cov,value,pq=C.curvature_covectors(current,dirs[:,kk],-sign)
                    key=('linearized-branch-maximum',ig,*at,sign,*np.round(np.outer(pq,pq).ravel(),10))
                    contacts.walls[key]=C.coefficient_row(grid,at,cov),value-old_max
        for key in list(contacts.walls):
            if key[0] != RETAINED:
                continue
            _, ig, ih, ix, iu, sign, *_ = key
            grid, at = contacts.gs[ig], (ih, ix, iu)
            current = C.actual_six(grid, c, at)
            curvatures, directions = C.principal(C.actual_six(grid, trial, at))
            principal = directions[:, int(np.argmax(sign*curvatures))]
            _, _, pq = C.curvature_covectors(current, principal, -sign)
            if tuple(np.round(np.outer(pq,pq).ravel(),10)) != key[6:]:
                raise ArithmeticError('retained initial direction and release row disagree')
            base_values, _ = C.principal(current)
            floor = .1*max(sign * base_values)
            # Preserve the actual material Rayleigh direction and its floor,
            # including across accepted steps on this level.
            unit = pq/np.linalg.norm(pq)
            if unit[np.argmax(abs(unit))] < 0:
                unit = -unit
            rid = (ig, ih, ix, iu, sign, *unit, float(floor))
            retained[rid] = (ig, at, sign, unit, float(floor))
            del contacts.walls[key]
        for rid, (ig, at, sign, pq, floor) in retained.items():
            grid = contacts.gs[ig]
            cov, value, _ = C.curvature_covectors(C.actual_six(grid, c, at), pq, -sign)
            contacts.walls[(PERSISTED,*rid)] = C.coefficient_row(grid,at,cov), value+floor

    def retained_margin(grids, candidate, retained):
        smallest = None
        for ig, at, sign, pq, floor in retained.values():
            six = C.actual_six(grids[ig], candidate, at)
            margin = C.curvature_functional(six, pq, sign) - floor
            smallest = margin if smallest is None else min(smallest, margin)
        return smallest

    def model(contacts, newton, scale, material, grad, inverse, full_mean,old,retained,exchange):
        s = contacts.gs[0].s
        entries, soft, labels = [], [], []
        def add(row, bias, factor, kind, is_soft=False):
            entries.append((row, bias*factor, factor))
            soft.append(float(is_soft))
            labels.append(kind)
        for row,bias in contacts.metric.values():
            add(row, bias-ceiling, 1./ceiling, 'signed-paired-metric')
        nmetric = len(entries)
        for key,(row,bias) in contacts.walls.items():
            kind = key[0] if isinstance(key[0],str) else 'absolute-curvature'
            factor = .25 if kind=='normal-pose' else 1./s.curvature_search
            if full_mean is not None and kind in SOFT:
                # Keep every previous guide, within its previous feasible peak.
                add(row,bias-max(full_mean['maximum'],bias),factor,kind)
            else:
                add(row,bias,factor,kind,kind in SOFT)
        if full_mean is not None:
            for row,bias,kind,is_soft in mean_module.constraints(C,contacts,full_mean):
                add(row,bias,1./(full_mean['mean'] if is_soft else s.curvature_search),kind,is_soft)
        add(csr_matrix(-grad.ravel()[None,:]), s.material_floor+s.material_headroom-material,
            1./s.material_floor, 'material')
        if not any(soft):
            return None
        if compact is None:
            jac = vstack([row * factor for row, _, factor in entries], format='csr')
        else:
            jac = compact.assemble([(row, factor) for row, _, factor in entries], contacts.c.size)
            resource_event('near-metric-complete-sparse-rows', rows=jac.shape[0], columns=jac.shape[1], nnz=jac.nnz)
        if stage and physical_stage[0]=='produce':
            biases=[bias for _,bias,_ in entries]
            del entries
            contacts.metric.clear()
            contacts.walls.clear()
            stage.release_mapped_inputs(contacts.gs)
            stage.produce(Path(physical_stage[1]),C,contacts,jac,newton,scale,inverse,
                          biases,soft,nmetric,old,retained,
                          mean_module.grid_signature(contacts.gs),ceiling,exchange)
            raise SystemExit(0)
        bank = pricing.BANK.ImplicitGreen(C,inverse,jac,contacts.c,scale,1.,nmetric,
                                          batch=8 if compact else 24, compact=compact)
        lp = pricing.GreenLP(bank, np.asarray(jac@newton.ravel()).ravel(), np.array(soft),
                             -np.array([bias for _,bias,_ in entries]))
        counts = dict(Counter(labels))
        C.R.emit('actual-near-metric-discovery-row-domains',paired_metric_ceiling=ceiling,
                 row_counts=counts,soft_kinds=soft_labels,all_signed_columns=2*len(soft))
        return lp, jac, bank

    def trial_line(gs,c,s,d,retained,old,radius,exchange,full_mean):
        best=None
        cuts=[]
        near_miss=None
        for exponent in range(8):
            alpha = 2.**(-exponent)
            cand = c+alpha*d
            rows = [g.evaluate(cand) for g in gs]
            mm = s.material(cand)
            new = objective(rows)
            peak = max(r['peak'] for r in rows)
            keep = retained_margin(gs,cand,retained)
            paired = peak <= ceiling
            hard = (physical_geometry(s,rows,mm) and
                    mm['material_lower'] >= s.material_floor+s.material_headroom and
                    all(r['minimum_area']>1e-4 and r['normal_pose_max_debt']<=1e-8 for r in rows) and
                    (keep is None or keep>=0))
            accepted = bool(hard and paired and improves(old,new) and
                            (full_mean is None or new[1]<old[1]-max(1e-18,old[1]*1e-8)))
            C.R.emit('actual-near-metric-discovery-trial',exchange=exchange,radius=radius,
                     alpha=alpha,old_branch=old,branch=new,paired_peaks=[r['peak'] for r in rows],
                     paired_budget=ceiling,all_physical_guards=bool(hard),material=mm['material_lower'],
                     max_abs_K=max(r['K'] for r in rows),worst_pose=max(r['normal_pose_max_debt'] for r in rows),
                     retained_ray_margin=keep,new_initial_positive_points=[r['coorientation_positive_material_points'] for r in rows],
                     accepted=accepted)
            if accepted:
                score=restore.components(s,rows,mm)
                score.update(paired_metric_ceiling=ceiling,branch_max=new[0],
                             positive_branch_mean_square=new[1],search_mode=('positive-branch-mean-discovery'
                              if full_mean is not None else 'near-metric-discovery'))
                record=(new,cand,rows,mm,score,alpha,radius,exchange)
                if best is None or new<best[0]:
                    best=record
                break
            if mask_events is not None and hard and paired and new[0]<=old[0] and new[1]>=old[1]:
                # A rejected, physically feasible step exposed a change in the actual mask.
                # Pick the smallest overshoot of the complete mean.
                if near_miss is None or new[1]<near_miss[0]:
                    near_miss=(new[1],cand)
            if exponent==0:
                cuts.append((max(peak/ceiling-1.,0.)+new[0],cand))
        return best,cuts,near_miss

    def direction(C, gs, obs, c, reg, hot, iterations, fixture_inverse=None):
        s = gs[0].s
        old = objective([x[0] for x in obs])
        if max(x[0]['peak'] for x in obs)>ceiling:
            raise ValueError('parent is outside the hard paired metric budget')
        if stage and physical_stage[0]=='observe':
            folder=Path(physical_stage[1])
            checked=gs[0].__dict__.setdefault('observed_staged_physical_lines',set())
            key=(C.R.sha(c),stage.digest(folder/'manifest.json'),float(physical_radius))
            if key in checked:
                return None
            d,retained=stage.physical_candidate(folder,C,gs,c,old,ceiling,
                          mean_module.grid_signature(gs),physical_radius)
            exchange=stage.header(folder)['exchange']
            candidate,_,miss=trial_line(gs,c,s,d,retained,old,physical_radius,exchange,True)
            checked.add(key)
            C.R.emit('staged-physical-line-observed',field=C.R.sha(c),direction=C.R.sha(d),
                     radius=physical_radius,selected=candidate is not None,
                     near_miss=C.R.sha(miss[1]) if miss is not None else None)
            return candidate
        if fixture_inverse is None:
            newton = C.S.solve_direction(gs,obs,c,reg,hot,iterations)
            scale = 1/np.sqrt(sum(g._diagonal for g in gs)/len(gs)+reg**2)
            inverse = C.S.solve_direction.contact_riesz
        else:
            newton, scale, inverse = fixture_inverse
        material, grad = s.optimization_material(c,True)
        contacts = make_contacts(gs,c)
        stored = gs[0].__dict__.setdefault('near_metric_retained_rays',{})
        retained = stored.copy()
        if previous_zero is not None and not stored:
            initial=C.R.load_field(previous_zero,s)
            if mean_module is None:
                raise ValueError('retained replay is supported by the mean solver')
            retained.update(mean_module.retained_from_zero(C,gs,initial))
            C.R.emit('reconstructed-previous-retained-initial-rays',previous=C.R.sha(initial),
                     current=C.R.sha(c),count=len(retained))
        if retained_step is not None and not stored:
            retained.update(mean_module.load_step(C,gs,c,retained_step))
        full_mean=None
        if mean_module is not None:
            full_mean=mean_module.overall(C,gs,c,old)
            if not getattr(gs[0],'positive_mean_fixture_done',False):
                report=mean_module.fd(C,gs,c,full_mean)
                C.R.emit('actual-parent-all-positive-debt-differential',field=C.R.sha(c),**report)
                gs[0].positive_mean_fixture_done=True
        resource_event('near-metric-complete-derivative-ready', retained=len(retained))
        refresh(contacts,c,retained,old[0])
        resource_event('near-metric-complete-refreshed-contacts', walls=len(contacts.walls), metric=len(contacts.metric))
        for tested_path,tested_fraction in (separate_trial or []):
            path,fraction=Path(tested_path),float(tested_fraction)
            if not 0<fraction<=1:raise ValueError('trial fraction')
            with np.load(path,allow_pickle=False) as z:
                d=z['direction'].reshape(c.shape)
                if str(z['base'])!=C.R.sha(c) or str(z['direction_sha'])!=C.R.sha(d) or str(z['grid_sha'])!=mean_module.grid_signature(gs):
                    raise ValueError('foreign physical separation point')
            mask_events.separate(C,contacts,c+fraction*d)
        old_margin = retained_margin(gs,c,retained)
        if old_margin is not None and old_margin < -1e-9:
            raise ArithmeticError(('parent violates a retained initial principal',old_margin))
        best = None
        for exchange in range(3):
            inputs = model(contacts,newton,scale,material,grad,inverse,full_mean,old,retained,exchange+len(separate_trial or []))
            if inputs is None:
                return best
            lp,jac,bank = inputs
            cuts = []
            near_miss = None
            separated = False
            for radius in (2.,12.,48.):
                proposal, report = lp.solve(radius)
                C.R.emit('actual-near-metric-complete-Green-pricing',exchange=exchange,radius=radius,**report)
                if proposal is None:
                    continue
                d = inverse.apply(jac.T @ (proposal['weights']*bank.normalizer)).reshape(c.shape)
                d += proposal['theta']*newton
                predicted_linear = lp.green.multiply(proposal['weights']) + proposal['theta']*lp.newton
                actual_linear = np.asarray(jac @ d.ravel()).ravel()
                relative = np.max(abs(predicted_linear-actual_linear))/max(1.,np.max(abs(actual_linear)))
                hard = lp.epigraph == 0
                violation = np.max((actual_linear-lp.rhs)[hard],initial=0.)
                if relative>3e-8 or violation>5e-8:
                    raise ArithmeticError(('near-metric complete physical direction', relative, violation))
                C.R.emit('actual-near-metric-full-direction-check',jacobian_relative=float(relative),
                         normalized_linear_hard_violation=float(violation),hard_rows=int(np.sum(hard)),
                         soft_rows=int(np.sum(~hard)))
                if not np.any(d):
                    continue
                if full_mean is not None:
                    mean_module.stage_direction(C,contacts,c,d,retained,old,radius,exchange)
                candidate,cut,miss=trial_line(gs,c,s,d,retained,old,radius,exchange,full_mean)
                cuts.extend(cut)
                if candidate is not None:
                    best=candidate
                if miss is not None and (near_miss is None or miss[0]<near_miss[0]):
                    near_miss=miss
                if best is not None:
                    stored.update(retained)
                    return best
                if near_miss is not None and exchange<2:
                    if mask_events.separate(C,contacts,near_miss[1]):
                        separated = True
                        break
                    near_miss = None
            if separated:
                continue
            if not cuts:
                break
            for _,cand in sorted(cuts,key=lambda row:row[0])[:2]:
                refresh(contacts,cand,retained,old[0])
            gc.collect()
        return best

    restore.direction=direction
    return direction

def fixture(C, direction, ceiling):
    """Exercise the nonlinear budget and selected principal rays on real nonzero XYZ controls."""
    from argparse import ArgumentParser
    from pathlib import Path

    p = ArgumentParser(add_help=False,allow_abbrev=False)
    for name in ('shoulder','parent','out'):
        p.add_argument('--'+name,required=True,type=Path)
    for key, value in (('material-floor',.1848),('material-headroom',.00003),
                       ('diameter-search',3.694),('curvature-search',2.704),('offset-search',1.8)):
        p.add_argument('--'+key,type=float,default=value)
    args,_ = p.parse_known_args()
    space = C.R.Space(args.shoulder,args.parent,12,3,2)
    for key in ('material_floor','material_headroom','diameter_search','curvature_search','offset_search'):
        setattr(space,key,getattr(args,key))
    c = np.random.default_rng(1201260419).normal(size=space.shape)*1e-7
    grids=[C.R.B.Grid(space, nr, na, nh, offset, 'near-metric-fixture-'+str(i))
           for i,(nr,na,nh,offset) in enumerate(((7,19,3,.5),(9,23,4,.231),(11,29,5,.137)))]
    obs=[g.evaluate(c,True) for g in grids]
    C.R.emit('actual-near-metric-nonzero-input',field=C.R.sha(c),nonzero=int(np.count_nonzero(c)),
             paired=[z[0]['peak'] for z in obs],branch=objective([z[0] for z in obs]),ceiling=ceiling)
    best=direction(C,grids,obs,c,.015,16.,1)
    for grid,ob in zip(grids,obs):
        grid.release_linear(ob)
    result=dict(nonzero=int(np.count_nonzero(c)),original_field=C.R.sha(c),
                trial_selected=best is not None,scientific_steps=0)
    if best is not None:
        _,candidate,rows,mm,score,alpha,_,_=best
        result.update(candidate=C.R.sha(candidate),paired=[z['peak'] for z in rows],
                      branch=objective(rows),alpha=alpha,material=mm['material_lower'])
    C.R.emit('actual-near-metric-three-grid-physical-fixture',**result)
