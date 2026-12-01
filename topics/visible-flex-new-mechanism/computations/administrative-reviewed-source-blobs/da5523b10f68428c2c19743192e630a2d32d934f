"""Continue both pole-regular equatorial defects to a new octic parameter box."""
from copy import copy
from fractions import Fraction as Q

from r935_normalized_ground_defect_and_parameter_derivatives_on_the_octic_rectangle import (
    Data,Reused,interval_mul,mids,real_lower,ser)
from r935_equatorial_rank_one_borders_of_the_complete_near_resonant_thirteenth_meridian import (
    Border,augmented_columns)
from r935_verify_the_even_polar_responses_for_a_general_octic_meridian import certify_operator
from r935_validated_chebyshev_inverse_of_the_regular_polar_meridian_equation import global_green
from r935_verified_meridian_residuals_with_a_saved_analytic_inverse_norm import green


def upper(v):
    return max(map(abs,v))


def point(q):
    return q,q


def times(v,c):
    return tuple(sorted((c*v[0],c*v[1])))


def linear(row,vec):
    terms=[times(x,a) for a,x in zip(row,vec)]
    return sum(v[0] for v in terms),sum(v[1] for v in terms)


def inverse(j):
    a,b=map(mids,j[0]);c,d=map(mids,j[1])
    det=a*d-b*c
    if not det:raise ArithmeticError('singular center derivative of the simultaneous meridian defects')
    return ((d/det,-b/det),(-c/det,a/det))


def rounded(x,bits):
    n=1<<bits
    return Q((2*n*x+1)//2,n)


class Calibration:
    def __init__(self,world,rows,opts,emit):
        self.base=world;self.orig=world.range;self.options=opts;self.emit=emit
        self.rows={3:world.norms[3,0],13:rows[13,8]}
        if self.rows[13].get('border_T')!=0:
            raise ValueError('both meridians require the published constant equatorial border')
        self.levels={3:0,13:8}
        oldpoint=[point(mids(v)) for v in self.orig]
        self.ref=Data(world,*oldpoint,root_only=True).regular
        self.centers={}

    def observe(self,rect,derivative=True,positive=False):
        family=copy(self.base)
        family.range=tuple(rect)
        data=Data(family,*rect,root_only=True)
        values=[];jac=[];fields={};budget=[]
        contained=all(lo<=p<=q<=hi for (lo,hi),(p,q) in zip(self.orig,rect))
        for k in (3,13):
            stage=self.levels[k];g=family.sp[stage]
            record=dict(self.rows[k]);v=(k*k-1)*data.regular.shrink(g)
            bound=Q(record['augmented_inverse_bound'])
            defect=Q(0)
            if not contained:
                shift=(data.regular-self.ref).shrink(g).norm()
                defect=bound*global_green(k,g.r)*(k*k-1)*shift
                if defect<1:
                    record['augmented_inverse_bound']=str(bound/(1-defect))
                else:
                    # Different parameters need a true bound. At a single saved center use its enclosing rectangle if available.
                    match=next((saved for (kk,box),saved in self.centers.items() if kk==k and
                                all(p<=u<=v1<=q for (p,q),(u,v1) in zip(box,rect))),None)
                    if match is not None:
                        record=dict(match)
                    else:
                        proof=None
                        opt=self.base.opts
                        for n in opt['sizes']:
                            args=v,n,opt['cut'],opt['max_columns'],Q(opt['margin'])
                            trial=(augmented_columns(*args,0) if k==13 else certify_operator(k,*args)[0])
                            self.emit('new-box inverse',dict(box=[ser(x) for x in rect],record=trial))
                            if trial['proved']:
                                proof=trial
                                break
                        if proof is None:raise ArithmeticError('no bounded inverse on the proposed new rectangle for '+str(k))
                        record=proof
                        self.centers[k,tuple(rect)]=dict(proof)
            inv=(Reused(g,k,v,record,self.base.opts,self.base.cache) if k==3 else
                 Border(g,v,record,self.base.opts,self.base.cache))
            u=inv.solve(g.scalar(1)) if k==3 else inv.u
            a,b=u.at0();value=(1-b,1-a);row=[]
            if derivative:
                for vt in data.grad:
                    du=inv.solve(green(g,k,vt.shrink(g).scale(Q(k*k-1,8))*u,inv.T))
                    a,b=du.at0();row.append((-b,-a))
            item=dict(harmonic=k,stage=stage,transferred_defect=str(defect),inverse_bound=str(inv.norm),
                      gamma=ser(value),derivatives=[ser(t) for t in row],errors=list(inv.err))
            if positive and k==3:
                item['real_normalized_ground_lower']=str(real_lower(u,self.base.opts['positivity_tiles']))
            budget.append(item);values.append(value);jac.append(row);fields[k]=u
        receipt=dict(rectangle=[ser(x) for x in rect],meridians=budget)
        self.emit('two meridian defects',receipt)
        return values,jac,fields,receipt

    def locate(self,start):
        opt=self.options;y=list(start);recent=None;certified=None
        for step in range(opt['newton_steps']):
            rect=tuple(point(z) for z in y)
            f,j,fields,obs=self.observe(rect)
            C=inverse(j)
            move=[linear(row,f) for row in C]
            best=dict(center=list(map(str,y)),gamma=[ser(v) for v in f],
                      newton_correction=[ser(v) for v in move],point_record=obs,
                      binary_modes={str(k):[float(Q(t,u.g.D)) for t in u.c[:opt['physical_degree']+1]] for k,u in fields.items()})
            self.emit('new static center',best)
            if recent is not None or step>=1:
                limit=Q(opt['largest_test_radius'])
                # The box is centered at this evaluated point. Its half-widths dominate both the center residual and rounding.
                for power in opt['radius_floor_powers']:
                    r=[max(4*upper(v),Q(1,1<<power)) for v in move]
                    if max(r)>limit:continue
                    box=tuple((z-h,z+h) for z,h in zip(y,r))
                    _,der,fields,receipt=self.observe(box,positive=True)
                    contraction=[];selfmap=[]
                    for i,row in enumerate(C):
                        norm=Q(0)
                        for col in range(2):
                            lo,hi=linear(row,[v[col] for v in der]);delta=int(i==col)
                            norm+=max(abs(delta-lo),abs(delta-hi))*r[col]/r[i]
                        contraction.append(norm);selfmap.append(upper(move[i])/r[i]+norm)
                    strict=max(selfmap)<1
                    proof=dict(center=list(map(str,y)),rectangle=[ser(t) for t in box],radii=list(map(str,r)),
                               inverse_center=[[str(a) for a in row] for row in C],
                               contraction_rows=list(map(str,contraction)),self_map_rows=list(map(str,selfmap)),
                               strict_double_meridian_root=strict,root_record=receipt,
                               positive_ground=Q(receipt['meridians'][0]['real_normalized_ground_lower'])>0)
                    self.emit('simultaneous root enclosure',proof)
                    if strict:
                        if certified is not None and not all(p<=u<=v<=q for (p,q),(u,v) in zip(certified[3],box)):
                            continue
                        certified=(best,proof,fields,box)
                        if max(r)<=Q(opt['target_root_radius']):return best,proof,fields
                        break
            new=[rounded(z-mids(v),opt['center_bits']) for z,v in zip(y,move)]
            if max(abs(z-zz) for z,zz in zip(y,new))>Q(opt['max_center_change']):
                raise ArithmeticError('the actual two-meridian Newton proposal left the declared new material family')
            if new==y:break
            recent,y=y,new
        return certified[:3] if certified is not None else (best,None,None)
