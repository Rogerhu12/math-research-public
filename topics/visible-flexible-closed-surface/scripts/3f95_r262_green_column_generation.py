"""All-row column generation for the complete signed Green contact LP."""
from time import monotonic
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, vstack


_spec=spec_from_file_location('r262_implicit_green',Path(__file__).with_name('3f95_r262_implicit_green.py'))
BANK=module_from_spec(_spec)
_spec.loader.exec_module(BANK)

PENALTY = 1.e-5


class GreenLP:
    """Original metric/wall rows, all signed Green columns and the full Newton ray."""
    def __init__(self, green, newton, epigraph, rhs):
        self.green = green if hasattr(green,"transpose_multiply") else BANK.DenseGreen(green)
        self.newton = np.asarray(newton)
        self.epigraph = np.asarray(epigraph)
        self.rhs = np.asarray(rhs)
        n = len(rhs)
        if self.green.shape != (n,n) or any(z.shape != (n,) for z in
                (self.newton, self.epigraph, self.rhs)):
            raise ValueError('inconsistent complete contact dimensions')
        if np.any(self.epigraph < 0) or not np.any(self.epigraph > 0):
            raise ValueError('invalid epigraph coefficients')
        self.all = np.arange(n)
        self.warm = np.array([],dtype=int)

    def columns(self, indices):
        return self.green.columns(indices)

    def dense(self, radius):
        """Literal unrestricted comparator for small real physical fixtures."""
        cols = self.columns(self.all)
        n = len(self.all)
        a = np.column_stack((cols,-cols,self.newton,-self.epigraph))
        a = np.vstack((a,np.r_[np.ones(2*n),0.,0.]))
        return linprog(np.r_[np.full(2*n,PENALTY),0.,1.],A_ub=a,b_ub=np.r_[self.rhs,radius],
                       bounds=[(0.,None)]*(2*n)+[(-1.,1.),(0.,None)],method='highs',
                       options={'threads':1,'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})

    def solve(self, radius, seconds=35., rounds=12, batch=20, gap_tolerance=1.e-8):
        start = monotonic()
        n = len(self.all)
        soft = self.epigraph > 0
        slack = bool(np.any(self.rhs[~soft] < 0))
        seed = np.argsort(self.rhs,kind='stable')[:min(8,n)]
        kept = np.union1d(self.warm,seed)
        zero = np.zeros(n)
        best = None
        def feasible(z, theta):
            nonlocal best
            norm = float(np.sum(abs(z)))
            if norm > radius:
                z = z*(radius/norm)*(1.-2e-14)
                norm = float(np.sum(abs(z)))
            theta = float(np.clip(theta,-1.,1.))
            value = self.green.multiply(z) + self.newton*theta - self.rhs
            hard = float(np.max(value[~soft],initial=0.))
            if hard > 5e-10:
                return False
            e = max(0.,float(np.max(value[soft]/self.epigraph[soft])))
            obj = PENALTY*norm+e
            if best is None or obj < best['objective']:
                best = dict(weights=z.copy(),theta=theta,epigraph=e,objective=obj,
                            hard_violation=max(0.,hard),l1=norm)
            return True
        feasible(zero,0.)
        if best is not None:
            slack = False
        lower = 0.
        history=[]
        complete=False
        self.dual=None
        for it in range(rounds):
            left = seconds-(monotonic()-start)
            if left <= .01:
                break
            k=len(kept)
            cols = self.columns(kept)
            a = np.column_stack((cols,-cols,self.newton,-self.epigraph))
            if slack:
                a = np.column_stack((a,-np.ones(n)))
            nr = a.shape[1]
            a = np.vstack((a,np.r_[np.ones(2*k),np.zeros(nr-2*k)]))
            lp_cost = np.zeros(nr)
            lp_cost[-1]=1.
            if not slack:
                lp_cost[:2*k]=PENALTY
            bounds = [(0.,None)]*(2*k)+[(-1.,1.),(0.,None)]+([(0.,None)] if slack else [])
            sol = linprog(lp_cost,A_ub=a,b_ub=np.r_[self.rhs,radius],
                          bounds=bounds,method='highs',options=dict(threads=1,time_limit=min(12.,left),
                          primal_feasibility_tolerance=1e-9,dual_feasibility_tolerance=1e-9))
            row=dict(iteration=it+1,all_rows=n,selected_pairs=k,phase=1 if slack else 2,
                     restricted_status=int(sol.status))
            history.append(row)
            if sol.x is not None:
                z = np.zeros(n)
                z[kept] = sol.x[:k]-sol.x[k:2*k]
                ok = feasible(z,sol.x[2*k])
                if slack and ok:
                    row['hard_feasible']=True
                    slack=False
                    continue
            if not sol.success or sol.ineqlin.marginals is None:
                break
            # Feasible numerical dual for the complete column bank. The
            # Newton coefficient is free in [-1,1], so it costs |lambda.d|.
            lam=np.maximum(-sol.ineqlin.marginals[:n],0.)
            if slack:
                lam[soft]=0.
                lam /= max(1.,np.sum(lam))
            else:
                lam /= max(1.,lam@self.epigraph)
            products=self.green.transpose_multiply(lam)
            cost=0. if slack else PENALTY
            mu=max(0.,float(np.max(np.abs(products)))-cost)
            dual=float(-lam@self.rhs-radius*mu-abs(lam@self.newton))
            restricted_mu=max(0.,float(-sol.ineqlin.marginals[-1]))
            dual_violation=max(0.,mu-restricted_mu)
            row.update(restricted_objective=float(sol.fun),full_dual_estimate=dual,
                       all_signed_columns_priced=2*n,maximum_reduced_cost_violation=dual_violation)
            if not slack:
                if dual>lower:
                    self.dual=lam.copy()
                    lower=dual
                if best is not None and abs(best['objective']-lower) <= gap_tolerance:
                    complete=True
                    break
            # Both signs are added. All old directions and every current
            # inequality stay in the restricted problem.
            unseen=np.setdiff1d(self.all,kept,assume_unique=True)
            if not len(unseen):
                break
            scores=np.abs(products[unseen])-cost-restricted_mu
            order=np.argsort(-scores,kind='stable')
            new=unseen[order[:batch]][scores[order[:batch]]>1e-12]
            if not len(new):
                break
            kept=np.union1d(kept,new)
        self.warm=kept
        status=dict(all_rows=n,possible_signed_columns=2*n,selected_pairs=len(kept),
                    feasible=best is not None,priced_gap_within_tolerance=complete,
                    full_dual_estimate=lower,elapsed=monotonic()-start,iterations=history,
                    rigorous_optimization_certificate=False)
        if best is not None:
            status.update(primal=best['objective'],gap=best['objective']-lower,
                          largest_hard_violation=best['hard_violation'],l1=best['l1'])
        return best,status


def pricing(C, contacts, newton, scale, material, gradient, unit, restoring, *, fixture_context=None, implicit=False):
    entries=list(contacts.metric.values())
    nmetric=len(entries)
    if nmetric==0 or unit<=0:
        raise ValueError('missing positive contact scale or actual metric rays')
    space=contacts.gs[0].s
    for key,(row,bias) in contacts.walls.items():
        factor=1.
        if restoring:
            factor=.25 if key[0]=='normal-pose' else 1./space.curvature_search
        entries.append((row*factor,bias*factor))
    material_scale=1./space.material_floor if restoring else 1.
    mat_target=space.material_floor+getattr(space,'material_headroom',.00015)-material
    entries.append((csr_matrix(-gradient.reshape(1,-1)*material_scale),mat_target*material_scale))
    jac=vstack([row for row,bias in entries],format='csr')
    bias=np.asarray([bias for row,bias in entries])
    context=fixture_context or getattr(C.S.solve_direction,'contact_riesz',None)
    if context is None:
        raise ValueError('all-column pricing requires the actual complete normal inverse')
    if implicit:
        bank=BANK.ImplicitGreen(C,context,jac,contacts.c,scale,unit,nmetric)
        normalizer=bank.normalizer
        combine=lambda w:context.apply(jac.T@w)
    else:
        gram,combine=context.contact_map(jac,contacts.c,scale)
        norm=np.sqrt(np.maximum(np.diag(gram),1e-22))
        normalizer=unit/np.median(norm[:nmetric])/norm
        gram*=normalizer[None,:]
        gram/=unit
        bank=gram
    ep=np.ones(len(bias))
    if not restoring:
        ep[nmetric:]=0.
    lp=GreenLP(bank,np.asarray(jac@newton.ravel()).ravel()/unit,ep/unit,-bias/unit)
    if fixture_context is not None:
        return lp,jac,normalizer,combine
    def propose(radius):
        best,status=lp.solve(radius)
        C.R.emit('actual-complete-signed-Green-column-pricing',radius=radius,restoring=restoring,
                 metric_rows=nmetric,original_unknowns=contacts.c.size,
                 implicit_complete_Green=implicit,
                 stored_positive_columns=len(bank.cached) if implicit else len(bias),**status)
        if best is None:
            return None
        d=combine(best['weights']*normalizer).reshape(contacts.c.shape)+best['theta']*newton
        return (d,best['epigraph'],best['theta']) if np.any(d) else None
    return propose


def install(C, restoration=None, *, implicit=False):
    if restoration is None:
        def price(self,newton,scale,material,gradient,peak):
            return pricing(C,self,newton,scale,material,gradient,peak,False,implicit=implicit)
        C.Contacts.price=price
        # The original discovery fixture obtains its restoration wrapper
        # through C.module; the main production driver loads it separately.
        load=C.module
        def with_pricing(name):
            value=load(name)
            if name=='3f95_root_full_feasibility_restoration':
                install(C,value,implicit=implicit)
            return value
        C.module=with_pricing
    else:
        original=restoration.contact_class
        def contact_class(contact_module):
            class Restored(original(contact_module)):
                def price_restore(self,newton,scale,material,gradient,merit):
                    return pricing(contact_module,self,newton,scale,material,gradient,merit,True,implicit=implicit)
            return Restored
        restoration.contact_class=contact_class


def exact_dual(lp, lam, radius):
    """Lower bound for the literal binary64 fixture LP by exact rational summation."""
    from fractions import Fraction as Q
    q = lambda value: Q(float(value))
    l = [max(Q(), q(x)) for x in lam]
    total = sum(a*q(b) for a,b in zip(l,lp.epigraph))
    l = [x/max(Q(1),total) for x in l]
    price = max(abs(sum(x*q(y) for x,y in zip(l,col))) for col in lp.columns(lp.all).T)
    mu = max(Q(),price-q(PENALTY))
    return -sum(x*q(y) for x,y in zip(l,lp.rhs))-q(radius)*mu-abs(
        sum(x*q(y) for x,y in zip(l,lp.newton)))


def exact_primal(lp, answer, radius):
    """A rational feasible upper bound, repairing roundoff toward zero when available."""
    from fractions import Fraction as Q
    q = lambda value: Q(float(value))
    z = [q(x) for x in answer['weights']]
    theta = q(answer['theta'])
    if abs(theta)>1:
        raise ArithmeticError('Newton coefficient exceeds its box')
    norm = sum(abs(x) for x in z)
    shrink = min(Q(1), q(radius)/norm) if norm else Q(1)
    raw = [sum(q(x)*y for x,y in zip(row,z))+q(d)*theta
           for row,d in zip(lp.columns(lp.all),lp.newton)]
    # A positive budget contracts to the original zero direction. A negative
    # right hand side can impose the opposite bound on the same factor.
    minimum = Q()
    for v, e, b in zip(raw,lp.epigraph,lp.rhs):
        if e:
            continue
        b=q(b)
        if v>0:
            shrink=min(shrink,b/v)
        elif v<0:
            minimum=max(minimum,b/v)
        elif b<0:
            return None
    if shrink < minimum:
        return None
    e=max([Q()]+[(shrink*v-q(b))/q(k) for v,k,b in zip(raw,lp.epigraph,lp.rhs) if k>0])
    return shrink*q(PENALTY)*norm+e


def physical_fixture(C,N,contacts,g,c,implicit=False):
    from types import SimpleNamespace
    obs=g.evaluate(c,True)
    weights,scale=N.P.weights_and_scale([g],[obs],.003,15.)
    op=N.P.normal_operator([g],[obs],weights,scale,.003)
    full=N.CompleteNormal([g],[obs],weights,scale,.003)
    h_error=full.verify(op)
    full.factor()
    rr=N.CompletePhysicalRiesz(g.s,c,scale,full)
    rhs=-g.tangent_adjoint(obs[1]*weights[0][...,None],obs[2],obs[3])
    newton=rr.apply(rhs).reshape(c.shape)
    material,gradient=g.s.optimization_material(c,True)
    contacts.add(c)
    def sample(rows, count):
        ix=np.linspace(0,len(rows)-1,min(count,len(rows)),dtype=int)
        items=list(rows.items())
        return dict(items[i] for i in ix)
    owners=SimpleNamespace(c=c,gs=[g],metric=sample(contacts.metric,48),walls=sample(contacts.walls,16))
    unit=max(obs[0]['peak'],.001)
    tests=[]
    for restoring in (False,True):
        lp,j,normalizer,combine=pricing(C,owners,newton,scale,material,gradient,unit,restoring,
                                       fixture_context=rr)
        sol=lp.dense(2.)
        comparison={}
        if implicit:
            stored=lp
            lp,j,normalizer,combine=pricing(C,owners,newton,scale,material,gradient,unit,restoring,
                                           fixture_context=rr,implicit=True)
            w=np.cos(np.arange(len(lp.rhs))*.319)
            dense_columns=stored.columns(stored.all)
            dual_price=float(np.max(abs(lp.green.transpose_multiply(w)-dense_columns.T@w))/
                             max(1.,np.max(abs(dense_columns.T@w))))
            if dual_price>2e-10:
                raise ArithmeticError(('unmaterialized complete-bank price',dual_price))
            comparison=dict(full_dual_product_relative_error=dual_price)
        ans,report=lp.solve(2.,seconds=50.,rounds=32,batch=7,gap_tolerance=1.e-10)
        if implicit:
            comparison['cached_before_independent_dense_check']=len(lp.green.cached)
            real_columns=lp.columns(lp.all)
            error=float(np.max(abs(real_columns-dense_columns))/max(1.,np.max(abs(dense_columns))))
            if error>2e-10:
                raise ArithmeticError(('implicit vs direct complete columns',error))
            comparison['all_columns_relative_error']=error
        if not sol.success:
            if sol.status!=2 or ans is not None:
                raise ArithmeticError(('inconsistent dense and priced linear feasibility',sol.message,report))
            tests.append(dict(restoring=restoring,dense_status=sol.status,feasible=False,**comparison))
            continue
        if ans is None or not report['priced_gap_within_tolerance']:
            raise ArithmeticError(('missing a feasible full-bank optimum in the fixture',report))
        z=ans['weights']
        direction=combine(z*normalizer).reshape(c.shape)+ans['theta']*newton
        physical=float(np.max(abs(np.asarray(j@direction.ravel()).ravel()/unit
                                  -(lp.green.multiply(z)+lp.newton*ans['theta']))))
        dual=exact_dual(lp,lp.dual if lp.dual is not None else np.zeros(len(lp.rhs)),2.)
        upper=exact_primal(lp,ans,2.)
        gap=float(upper-dual) if upper is not None else ans['objective']-float(dual)
        if max(physical,abs(ans['objective']-sol.fun),abs(gap))>8e-8:
            raise ArithmeticError(('real Green all-row fixture mismatch',physical,sol.fun,ans['objective'],gap))
        tests.append(dict(restoring=restoring,feasible=True,contact_rows=len(lp.rhs),
                    all_signed_columns=2*len(lp.rhs),selected_pairs=report['selected_pairs'],
                    rounds=len(report['iterations']),dense_objective=float(sol.fun),
                    rational_primal_upper=float(upper) if upper is not None else None,
                    rational_both_bounds=upper is not None,
                    priced_objective=ans['objective'],exact_dual_float=float(dual),
                    direct_full_J_direction_error=physical,duality_gap=gap,**comparison))
    if not tests[-1]['feasible']:
        raise ArithmeticError('the true restoration fixture should have a feasible common epigraph')
    return dict(actual_nonzero_coefficients=int(np.count_nonzero(c)),unknowns=c.size,
                true_normal_relative_error=h_error,comparisons=tests,
                all_physical_rows_retained_in_production=True,scientific_optimization_steps=0)
