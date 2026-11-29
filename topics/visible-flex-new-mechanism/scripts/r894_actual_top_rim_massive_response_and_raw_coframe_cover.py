"""Certified full-cap upper/dual massive energies using only the named circular top edge.

The interior raw normal angle is a coordinate of the spatial surface. The lower
edge has zero trace, so no arc-length inversion of the noncircular lower edge is
needed. All enclosures use the actual raw support coframe on a complete cell.
"""
from fractions import Fraction as Q
from types import SimpleNamespace

import numpy as np
from scipy.linalg import eigh

from r885_complete_named_scientific_operands import aid, raw, sha
from r894_actual_raw_support_coframe_enclosures import TopRawCoframe, QMEASURE
from r894_certified_mass_energy_on_registered_tangent_boxes import AdmissibleTests, PI, material, q, rational_rotation
from r894_massive_boundary_response_and_true_shape_columns import MassiveResponse


def prepare(book,world,params,rule,rotation):
    """Find admissible test coefficients. This quadrature supplies no continuous bound."""
    c,s=map(Q,rotation)
    if c*c+s*s!=1:raise ValueError('use exact rational cosine and sine')
    labs,coeff=world.controls(params)
    shape=world.new_world(params)
    ident=sha(raw([QMEASURE,[list(x) for x in labs],aid(coeff)]))
    cuts,degree,modes,mu,nr,na,offset=rule
    trial=MassiveResponse(cuts,degree,modes,mu,nr,na,offset)
    key=[ident,list(map(float,cuts)),degree,modes,float(mu),nr,na,float(offset)]
    def finite():
        u,theta=np.meshgrid(trial.u,trial.phi,indexing='ij')
        v=shape.value(u,theta)
        def coframe(i,j):
            return np.stack(np.broadcast_arrays(v[i]+0*u,v[j]+0*u,0*u),axis=-1)
        solved=trial.solve(coframe('b1','c1'),coframe('b2','c2'))
        return {k:solved[k] for k in ('primal','dual','primal_coefficients','flux_coefficients','minimum_area')}
    val=book.unit('R894_top_circle_raw_support_finite_variational_tests',key,finite)
    seed=SimpleNamespace(hard=True,cuts=trial.cuts,nu=degree,k=modes,mu=trial.mu,
                         n=trial.n,C=val['primal_coefficients'],H=val['flux_coefficients'])
    m=2*modes+1;unit=np.eye(2*m,dtype=int)
    tr=np.column_stack([list(map(float,rational_rotation(list(map(Q,map(int,col))),modes,c,s)))
                        for col in unit.T[m:]])[m:,:]
    def start_trace():
        lo=np.asarray(val['dual'])[m:,m:]
        up=tr.T@np.asarray(val['primal'])[m:,m:]@tr
        eig,vec=eigh((lo+lo.T)/2,(up+up.T)/2,subset_by_index=[m-1,m-1])
        return dict(trace=np.r_[np.zeros(m),vec[:,-1]],estimated_ratio=float(eig[-1]),
                    top_angle_cos=str(c),top_angle_sin=str(s),finite_quadrature_only=True)
    paired=book.unit('R894_both_true_rims_zero_lower_trace_generalized_eigenvector',
                     [key,str(c),str(s)],start_trace)
    trace=np.asarray(paired['trace'],float)
    if trace.shape!=(2*m,) or np.any(trace[:m]) or not np.all(np.isfinite(trace)) or not np.any(trace[m:]):
        raise ValueError('different genuine top trace or nonzero lower trace')
    tests=AdmissibleTests(seed,trace,c,s)
    coframe=TopRawCoframe(ident,labs,coeff)
    # Include the precise binary test fields in every certificate identity.
    testsig=sha(raw([key,str(c),str(s),aid(trace),aid(seed.C),aid(seed.H)]))
    return TopCover(book,world.tag(params),coframe,tests,testsig),paired


def pack(box):return [int(box[0]),*[str(x) for x in box[1:]]]


def unpack(box):return (int(box[0]),*map(Q,box[1:]))


class TopCover:
    def __init__(self,book,registered_parent,coframe,tests,test_id):
        self.book=book;self.parent=registered_parent;self.frame=coframe;self.tests=tests;self.id=test_id

    def bound(self,cell):
        i,u,v,a,b=cell;tests=self.tests
        boards=[table[i*tests.nu:(i+1)*tests.nu+1] for table in (tests.U,tests.Ju,tests.Ja)]
        all_zero=all(all(all(x==0 for x in row) for row in board) for board in boards)
        try:box=self.frame.box(u,v,a,b)
        except ArithmeticError as err:return dict(enclosed=False,reason=str(err))
        if (box['world_identity']!=self.frame.identity or box['cell']!=(u,v,a,b) or
                box['coordinates']!='raw_support_u_and_normal_theta_radians' or box['interpretation']!=QMEASURE
                or box['physical_top_theta_equals_named_angle'] is not True or box['certified'] is not True):
            raise ValueError('incompatible whole-cell physical tangent or hard edge')
        b1,c1,_=box['Xu'];b2,c2,_=box['Xtheta'];area=box['density']
        if area.lo<=0:return dict(enclosed=False,reason='positive surface area not enclosed')
        if all_zero:return dict(enclosed=True,up='0',down='0',width='0',identically_zero=True,area_lower=str(area.lo))
        cut=tests.cuts[i:i+2]
        f,fu,fa=material(boards[0],u,v,a,b,cut)
        j,ju,_=material(boards[1],u,v,a,b,cut)
        k,_,ka=material(boards[2],u,v,a,b,cut)
        grad=((fu*b2-fa*b1).sq()+(fu*c2-fa*c1).sq())/area
        normal=((j*b1+k*b2).sq()+(j*c1+k*c2).sq())/area
        measure=2*PI*((v-u)*(b-a))
        primal=measure*(grad+tests.mu*area*f.sq())
        loss=measure*(normal+(ju+ka).sq()/(tests.mu*area))
        return dict(enclosed=True,up=str(primal.hi),down=str(loss.hi),
                    width=str(primal.hi-primal.lo+loss.hi-loss.lo),area_lower=str(area.lo))

    def initial(self,angular_parts):
        if type(angular_parts)!=int or angular_parts<1:raise ValueError('positive angular cell count required')
        roots=[[i,str(u),str(v),str(Q(a,angular_parts)),str(Q(a+1,angular_parts))]
               for i,(u,v) in enumerate(zip(self.tests.cuts,self.tests.cuts[1:]))
               for a in range(angular_parts)]
        return dict(id=self.id,angular_parts=angular_parts,pending=roots,leaves=[],complete_cover=False)

    def partition(self,boxes,arcs):
        """Exact dyadic ancestry, disjointness and total area on all actual panels."""
        if type(arcs)!=int or arcs<1:raise ValueError('invalid saved angular cover')
        paths=[];total=Q(0)
        for packed in boxes:
            i,u,v,a,b=unpack(packed)
            if not 0<=i<len(self.tests.cuts)-1 or not 0<=a<b<=1:raise ValueError('cell outside the raw cap')
            l,h=self.tests.cuts[i:i+2];j=int(a*arcs);p,r=Q(j,arcs),Q(j+1,arcs)
            if not l<=u<v<=h or b>r:raise ValueError('cell crosses the recorded root')
            word=''
            while (l,h,p,r)!=(u,v,a,b):
                if (h-l)/(self.tests.cuts[i+1]-self.tests.cuts[i])>=(r-p)*arcs:
                    m=(l+h)/2
                    if v<=m:h=m;word+='0'
                    elif u>=m:l=m;word+='1'
                    else:raise ValueError('invalid radial split')
                else:
                    m=(p+r)/2
                    if b<=m:r=m;word+='0'
                    elif a>=m:p=m;word+='1'
                    else:raise ValueError('invalid angular split')
            total+=(v-u)*(b-a);paths.append((i,j,word))
        paths.sort()
        if total!=1 or any(i==j and a==b and t.startswith(s)
                           for (i,a,s),(j,b,t) in zip(paths,paths[1:])):
            raise ValueError('incomplete, overlapping or duplicate whole-cap partition')

    def advance(self,state,max_steps,target_eta):
        """Read or buy at most max_steps cell enclosures. Returned state is the full cover and unpaid queue."""
        if state['id']!=self.id:raise ValueError('different spatial field, test pair or published ancestor')
        if type(max_steps)!=int or max_steps<0:raise ValueError('invalid number of cell operations')
        eta=Q(target_eta)
        if not 0<=eta<1:raise ValueError('invalid Gram accuracy')
        pending=list(state['pending']);leaves=list(state['leaves']);arcs=state['angular_parts']
        self.partition(pending+[cell for cell,_ in leaves],arcs)
        def result():
            if pending or not leaves or any(not val['enclosed'] for _,val in leaves):return None
            lower=self.tests.twice_boundary.lo-sum(Q(v['down']) for _,v in leaves)
            upper=sum(Q(v['up']) for _,v in leaves)
            if upper<=0:raise ArithmeticError('zero upper energy of nonzero genuine trace')
            gap=(lower-upper)/(lower+upper) if lower>upper else Q(0)
            return dict(exact_lower_energy=str(lower),exact_upper_rotated=str(upper),
                        relative_Gram_lower=str(gap),strict_rejection=gap>eta)
        n=0
        while n<max_steps:
            if not pending:
                ans=result()
                if ans is not None and ans['strict_rejection']:break
                if not leaves:raise ValueError('empty reported full domain')
                # Refine unresolved cells by area, then choose the enclosed cell with greatest slack.
                def priority(j):
                    cell,val=leaves[j];i,u,v,a,b=unpack(cell)
                    return ((0,Q(val['width'])) if val['enclosed'] else (1,(v-u)*(b-a)))
                pos=max(range(len(leaves)),key=priority)
                parent,_=leaves.pop(pos);i,u,v,a,b=unpack(parent)
                if (v-u)/(self.tests.cuts[i+1]-self.tests.cuts[i])>=(b-a)*arcs:
                    m=(u+v)/2;kids=[(i,u,m,a,b),(i,m,v,a,b)]
                else:
                    m=(a+b)/2;kids=[(i,u,v,a,m),(i,u,v,m,b)]
                pending.extend(map(pack,kids))
            cell=pending[0]
            rec=self.book.unit('R894_full_top_marked_compact_energy_cell_in_true_raw_coframe',
                               [self.id,cell],lambda:self.bound(unpack(cell)))
            leaves.append([cell,rec]);pending.pop(0);n+=1
        self.partition(pending+[cell for cell,_ in leaves],arcs)
        ans=result()
        return dict(id=self.id,registered_ancestor=self.parent,canonical_spatial_world=self.frame.identity,
                    interpretation=QMEASURE,angular_parts=arcs,pending=pending,leaves=leaves,
                    complete_cover=ans is not None,partial_tree_queries=n,target_eta=str(eta),decision=ans,
                    certified_only_for_cells_with_positive_area=True)
