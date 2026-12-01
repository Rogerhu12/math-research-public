"""Directed full Gram error of the actual three-step, rate-one corrected waist.

Each unmarked raw Gram is polynomial in normalized time in the rotating angle.
The frozen Gram is evaluated at the shifted angle of the same material point.
Use even-order symmetric time interpolation. Its remainder contains only
angular derivatives of the fixed target.
"""
import argparse
from fractions import Fraction as Q
from functools import lru_cache
from importlib.util import module_from_spec,spec_from_file_location
from math import comb,factorial
import json
from pathlib import Path
import numpy as np


def local(name):
    p=Path(__file__).with_name(name+'.py')
    spec=spec_from_file_location(name,p)
    m=module_from_spec(spec);spec.loader.exec_module(m);return m


N=local('3f95_r262_r447_candidate_normal_tube')
D,B,M,T,S,I,rat=N.D,N.B,N.M,N.T,N.S,N.I,N.rat
CHILD='6c751f8eb9be239372b9fbcdb15af6c74a0fac2b4f0509f8b5ca5459ded57a8b'
ARCH='bdd15e2baa605206c9b9285f0998a571ae6bbe490cdd6821b4118987f5634e90'
OWN='03bc2d7ef056acbce66da6d86b30b187797835bc23e1ea6def54d9b08f6e43b8'
RANK=Q('.7959661018438684')


def lagrange(nodes,x):
    ans=[]
    for i,a in enumerate(nodes):
        num=Q(1)
        for j,b in enumerate(nodes):
            if j!=i:num*=Q(x-b,a-b)
        ans.append(num)
    return ans


def time_rows(m=3):
    nodes=range(1-m,m+1);degree=2*m-1
    powers=[]
    for j in nodes:
        p=[Q(1)]
        for a in nodes:
            if a==j:continue
            b=[Q(0)]*(len(p)+1)
            for k,x in enumerate(p):
                b[k]-=Q(a,j-a)*x;b[k+1]+=x/(j-a)
            p=b
        powers.append(p)
    return [[sum(c*Q(comb(i,k),comb(degree,k)) for k,c in enumerate(p[:i+1]))
             for p in powers] for i in range(degree+1)]


def pweights(degree,x):
    return [sum((-1)**(l-k)*comb(l,k)*comb(l+k,k)*x**k for k in range(l+1))
            for l in range(degree+1)]


def weigh(rows,weights):
    return sum((rat(c)*p for c,p in zip(weights,rows) if c),I(0))


def vector_weights(components,weights):
    return [[weigh([g[t][k] for g in components],weights) for k in range(3)] for t in range(6)]


def shift(z,indices):
    return I(np.moveaxis(z.l[:,indices],1,0),np.moveaxis(z.h[:,indices],1,0))


def spec(a,b,c):
    return ((a+c).square().sqrt()+((a-c).square()+4*b.square()).sqrt())/2


class Gram:
    def __init__(self,source,arc,field,n,nt,reference_controls=None):
        self.native=N.Shape(source,arc,field.controls)
        self.n,self.nt=n,nt
        self.degree=len(field.controls)-1
        if field.rate!=1 or self.degree>8 or n%(6*nt) or nt<max(8,self.degree+1):
            raise ValueError('expected rate one, time degree at most eight, and divisible angular grid')
        self.modes=(field.controls.shape[2]-1)//2
        self.reference_space=None if reference_controls is None else N.PeriodicSpace(reference_controls)
        rf=self.modes if self.reference_space is None else len(self.reference_space.ks)
        self.order=2*max(4,len(self.native.c.ks),self.modes,rf)
        self.reference_order=2*max(4,len(self.native.c.ks),rf)
        self.half_order=max(3,self.degree+1)
        self.az=M.table(n,self.native.c.ks)
        self.caz=M.table(n,self.native.correct.ks)
        if self.reference_space is not None:self.raz=M.table(n,self.reference_space.ks)
        self.cn=M.trig(n,3,True);self.sn=M.trig(n,3,False)
        self.layers=[N.PeriodicSpace(a[None,...]) for a in field.controls]
        self.nodes=list(range(1-self.half_order,nt+self.half_order))
        self.shifts=np.remainder(np.arange(n)[None,:]+np.asarray(self.nodes)[:,None]*(n//(6*nt)),n)
        self.samples=[Q(j,max(1,2*self.degree)) for j in range(2*self.degree+1)]
        self.blend=[]
        weights=[lagrange(self.samples,Q(k,nt)) for k in self.nodes]
        for j in range(len(self.samples)):
            v=np.asarray([float(w[j]) for w in weights])[:,None,None]
            self.blend.append(I(np.nextafter(v,-np.inf),np.nextafter(v,np.inf)))
        self.rows=time_rows(self.half_order)
        self.norm=1-Q(1,2)*(Q(355,113)*self.order/n)**2
        m=self.half_order;product=Q(1)
        for j in range(m):product*=Q(2*j+1,2)**2
        self.time_remainder=product*Q(5,4)*(Q(355,339)*self.reference_order/nt)**(2*m)/factorial(2*m)
        self.endpoint_error=Q(5,4)*self.order*Q(1,2**48)
        if self.norm<=0 or (field.controls.dtype!=object and not np.all(np.isfinite(field.controls))):raise ArithmeticError('invalid angular degree')
        if float(max(abs(float(S.D.PI.l)/3-float(field.space.time_endpoint)),
                     abs(float(S.D.PI.h)/3-float(field.space.time_endpoint))))>2**-49:
            raise ArithmeticError('unexpected phase endpoint')
        # Exact bound for either pi/3 or its registered binary endpoint.
        h=Q(float(field.space.time_endpoint))
        if max(abs(Q(float(S.D.PI.l))/3-h),abs(Q(float(S.D.PI.h))/3-h))>Q(1,2**49):
            raise ArithmeticError('time endpoint outside its rational enclosure')

    def intervals(self,j,sub,der):
        az=self.az;cn,sn=self.cn,self.sn;n=len(sub)
        l,h=sub[0];up=j in (0,1,2,6);flat=j in (1,4,6,7);active=j in (0,1,4,5)
        v=S.rows([S.box(a,b) for a,b in sub])
        raw,qs,qp,qpp,_=self.native.native(j,sub,az,cn,sn)
        if active:
            phys=M.parts(self.native.root,sub,up,flat,h<=S.d)
            a=T.jets(self.native.c.params(sub,phys,up,flat),az)
            b=B.physical(B.extra(phys,v,flat,h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000)),cn,sn)
            baseline=[B.H.plus(x,y) for x,y in zip(a,b)]
        else:
            if flat:
                phys=[1+rat(Q(1,50))*v,rat(Q(1,50)),I(0),rat(S.c*S.fz)*(1 if up else -1),I(0),I(0)]+[I(0)]*6
            else:
                phys=list(S.physical(v,I(0),I(0),False,h<=S.d))
                if not up:
                    for k in [3,4,5]:phys[k]=-phys[k]
            baseline=[[I(0)]*3 for _ in range(6)]
        qp,qpp=N.expand(qp),N.expand(qpp)
        def layer_jets(layer,angle):
            ctl=layer.temporal(0,0)
            slots=[layer.radial(q,ctl) for q in qs]
            c,cv,cvv=[T.stack(s) for s in zip(*slots)]
            return T.jets((c,cv*qp,cvv*qp.square()+cv*qpp),angle)
        layers=[layer_jets(layer,self.caz) for layer in self.layers]
        src=[]
        for t in self.samples:
            correction=vector_weights(layers,pweights(self.degree,t))
            dm=[B.H.plus(a,b) for a,b in zip(baseline,correction)]
            errs,e,g=M.sheet(phys,cn,sn,dm,None,der)
            src.append(errs)
        frozen_jet=None
        if self.reference_space is None:
            self.initial_residual=src[0]
        else:
            frozen_jet=layer_jets(self.reference_space,self.raz)
            fr=[B.H.plus(a,b) for a,b in zip(baseline,frozen_jet)]
            self.initial_residual=M.sheet(phys,cn,sn,fr,None,der)[0]
        if j in (6,7) and der and getattr(self,'self_rank',False):
            # Each Legendre factor is bounded by one. For each angular node,
            # bound the Euclidean operator norm on unit plane directions
            # by the Frobenius norm in the native orthonormal radial/azimuth frame.
            layer_sizes=[]
            for jet in layers:
                layer_sizes.append((S.norm2(jet[1])/e+S.norm2(jet[2])/g).sqrt())
            self.disk_delta_grid=float(np.max(sum(layer_sizes,I(0)).h))
            self.disk_reference_grid=self.disk_delta_grid if frozen_jet is None else float(np.max(
                (S.norm2(frozen_jet[1])/e+S.norm2(frozen_jet[2])/g).sqrt().h))
        values=[]
        for k in range(3):
            at0=src[0][k]
            tr=np.broadcast_to(at0.l,(n,self.n))
            tz=I(tr,np.broadcast_to(at0.h,(n,self.n)))
            # The reference at every ghost or real node has the same frozen
            # field and the same material point. Only a cyclic angle shifts.
            target=self.initial_residual[k]
            ref=I(np.broadcast_to(target.l,(n,self.n)),np.broadcast_to(target.h,(n,self.n)))
            result=tz-shift(ref,self.shifts)
            for j0 in range(1,len(self.samples)):
                result=result+self.blend[j0]*(src[j0][k]-tz)
            if getattr(self,'literal_time_anchor',False):
                # The interpolation weights sum to one at each requested time.
                # A fixed dyadic scalar for each spatial observation lets
                # every interval-valued source enter the expression just once.
                anchor=I(tz.l+(tz.h-tz.l)/2)
                target=shift(ref,self.shifts)
                centered=anchor-target
                for j0 in range(len(self.samples)):
                    centered=centered+self.blend[j0]*(src[j0][k]-anchor)
                low=np.maximum(result.l,centered.l)
                high=np.minimum(result.h,centered.h)
                for j0,t in enumerate(self.samples):
                    index=t*self.nt
                    if index.denominator!=1:continue
                    row=int(index)+self.half_order-1
                    value=src[j0][k]-target[row]
                    low[row]=np.maximum(low[row],value.l)
                    high[row]=np.minimum(high[row],value.h)
                if np.any(low>high):raise ArithmeticError('equivalent time enclosures disagree')
                result=I(low,high)
            values.append(result)
        return values,e,g

    def batch(self,j,sub):
        mid=[((l+h)/2,(l+h)/2) for l,h in sub]
        center,e0,g0=self.intervals(j,mid,False)
        initial_center=self.initial_residual
        d,e,g=self.intervals(j,sub,True)
        initial_d=self.initial_residual
        width=S.rows([rat((h-l)/2) for l,h in sub])
        delta=I(-width.h,width.h)
        nodes=[c+delta*dv for c,dv in zip(center,d)]
        nodes=[nodes[0]/e,nodes[1]/(e*g).sqrt(),nodes[2]/g]
        physical=np.zeros(len(sub))
        for weights in self.rows:
            coeff=[weigh([p[z:z+self.nt] for z in range(2*self.half_order)],weights) for p in nodes]
            upper=spec(*coeff).h
            physical=np.maximum(physical,np.max(upper,axis=(0,2)))
        # Each midpoint residue below is a true point matrix on the
        # unmarked portion. Correct for the tiny binary/true-pi shift.
        lows=0.
        if j not in (6,7):
            s=slice(self.half_order-1,self.half_order+self.nt)
            lows=max(0.,M.raylow(center[0][s]/e0,center[1][s]/(e0*g0).sqrt(),center[2][s]/g0)
                     -float(self.endpoint_error))
        if getattr(self,'self_rank',False):
            # The reference's angular derivatives annihilate B itself, so
            # only its centered residual contributes to the time remainder.
            init=[c+delta*dv for c,dv in zip(initial_center,initial_d)]
            residual=spec(init[0]/e,init[1]/(e*g).sqrt(),init[2]/g)
            eta=I(np.max(residual.h,axis=1))/rat(self.norm)
            remainder=eta*rat((self.time_remainder+2*self.endpoint_error)*Q(4,5))
            out=(I(physical)+remainder)/rat(self.norm)
            lower=I(1)-eta
            if np.any(lower.l<=0):
                raise ArithmeticError('initial local metric rank requires a finer radial mesh')
            if j in (6,7):
                # Fitted exterior vanishes here.  At a given material point
                # the native mark is the initial patch plus tau*w*dz*e_z.
                mark=rat(Q(696,10**6));dz=rat(Q(33,32000000)*Q(15,8)/Q(68,10000))
                # For all phi/time and unit tangents, apply angular norming
                # to a fixed dual vector of the true derivative tensor.
                mu=I(self.disk_delta_grid)/rat(self.norm)
                mr=I(self.disk_reference_grid)/rat(self.norm)
                out=out+2*mark*(mu+mr)+2*(mu+mark)*dz+dz.square()
                s=lower.sqrt()-mark
                if np.any(s.l<=0):raise ArithmeticError('marked initial rank not separated')
                lower=s.square()
            result=out/lower
            # An unmarked midpoint witness belongs to a row in this batch.
            top=1+float(np.max(eta.h))
            point=max(Q(0),Q(lows)-2*self.endpoint_error)/Q(float(np.nextafter(top,np.inf)))
            return result.h,float(np.nextafter(float(point),-np.inf)) if point else 0.
        out=(I(physical)+rat(self.time_remainder+2*self.endpoint_error))/rat(self.norm)
        if j in (6,7):
            # Marked native minus the plane is a Cartesian displacement with
            # ambient derivative norm <= .000696. At zero and at the other
            # phase the fictitious plane plus the *same* correction has
            # derivative norm <=1+.11 on flat unit vectors.
            dmark=Q(696,10**6)
            out=(out+rat(2*(2*Q(111,100)*dmark+dmark*dmark)))/rat(Q(999,1000)**2)
        out=out/rat(RANK)
        if not np.isfinite(out.h).all():raise ArithmeticError('nonfinite full matrix bound')
        return out.h,lows


def direct_check(model,field):
    from math import pi
    maximum=0.;overlap=0;count=0
    for j,v,x,slope in [(0,Q(9,25),.64,-1.),(1,Q(2,5),.5,-5/6),
                        (2,Q(3,8),.375,1.),(4,Q(2,5),.5,5/6),
                        (5,Q(7,20),.35,1.)]:
        # Upper flat starts at r=1.12, lower at r=1. The active strip
        # r=1.02+v/10 is only the outer 5/6 of either complete chart.
        vals,_,_=model.intervals(j,[(v,v)],False)
        for k in (0,1,model.nt//2+1,model.nt):
            h=field.space.time_endpoint*k/model.nt
            for t in (0,7,model.n//3+1,model.n-1):
                ph=2*pi*t/model.n
                u=ph+h
                def gram(y):
                    v,w=y[1,0,0]*slope,y[2,0,0]
                    return np.array([v@v,v@w,w@w])
                raw=gram(field.six(j,[x],[u],h))-gram(field.original.six(j,[x],[u]))
                for l,a in enumerate(raw):
                    z=vals[l][k+model.half_order-1,0,t]
                    dis=max(float(z.l)-a,a-float(z.h),0.)
                    maximum=max(maximum,dis);overlap+=int(dis==0.);count+=1
    if maximum>1e-7:
        raise ArithmeticError(('actual pointwise independent field mismatch',maximum,count))
    return dict(comparisons=count,binary_observation_max_distance_to_directed_box=maximum,
                numerical_observations_inside=overlap,measured_physical=field.physical)


def prove(factory,exterior,reference,candidate,rad,nt,angles,arc,levels,goal,fixture=False,self_rank=False):
    if rad<16 or levels<1 or Q(goal)<=0:raise ValueError('invalid radial cover or goal')
    field=D.load_field(factory,exterior,reference,candidate)
    if (D.rank.file_sha(candidate)!=ARCH or field.original.definition['full_c_sha256']!=CHILD or
        field.original.metric_id!=OWN or field.physical!='56068180b6287e7441fd8de105dd050d167ec7a41bfb9a2abecaff470f28428e'):
        raise ValueError('the recorded global comparison bounds belong to actual 6c751')
    obj=Gram(exterior,arc,field,angles,nt)
    obj.self_rank=self_rank
    if fixture:
        return direct_check(obj,field)
    identities=dict(field=CHILD,archive=ARCH,fixed_metric=OWN,physical=field.physical,
        canonical_parent=field.space.parent.physical)
    return cover(obj,rad,levels,goal,identities)


def cover(obj,rad,levels,goal,identities):
    if rad<16 or levels<1 or Q(goal)<=0:raise ValueError('invalid radial cover or goal')
    self_rank=getattr(obj,'self_rank',False)
    cuts=sorted({Q(k,rad) for k in range(rad+1)}|{S.d,Q(1,10),Q(21,100),Q(1,4),
                         Q(1,2),Q(706,1000),Q(3,4),Q(906,1000)})
    pending={j:list(zip(cuts,cuts[1:])) for j in range(8)}
    mass=Q(0);paid_upper=Q(0);lower=Q(0);history=[]
    for level in range(levels):
        children={};left=Q();paid=0;worst=None;pending_rows=0;full_upper=paid_upper
        for j,rows in pending.items():
            groups={}
            for l,h in rows:
                groups.setdefault((h<=S.d,h<=Q(21,100),l>=Q(706,1000) and h<=Q(906,1000)),[]).append((l,h))
            for grp in groups.values():
                for k in range(0,len(grp),6):
                    sub=grp[k:k+6]
                    upper,lo=obj.batch(j,sub)
                    lower=max(lower,Q(lo) if self_rank else (Q(lo)-2*obj.endpoint_error)/Q('1.2272717964759067'))
                    for (l,h),y in zip(sub,upper):
                        current=Q(float(y));full_upper=max(full_upper,current)
                        if worst is None or float(y)>worst[0]:worst=[float(y),j,str(l),str(h)]
                        if current<=Q(goal):
                            mass+=h-l;paid+=1;paid_upper=max(paid_upper,current)
                        else:
                            m=(l+h)/2
                            children.setdefault(j,[]).extend(((l,m),(m,h)));left+=h-l;pending_rows+=1
        if mass+left!=8:raise ArithmeticError('missing complete material radial interval')
        row=dict(level=level,paid_new=paid,pending_radial_rows=pending_rows,paid_mass=str(mass),
            remaining_mass=str(left),whole_operator_upper=D.rank.decimal(full_upper,True),
            actual_point_lower=D.rank.decimal(max(Q(),lower)),worst=worst)
        history.append(row);print(json.dumps(row,allow_nan=False),flush=True)
        pending=children
        if not pending:break
    return dict(all_charts=True,all_phases=True,satisfies_goal=not pending,
        whole_operator_upper=history[-1]['whole_operator_upper'],point_lower=history[-1]['actual_point_lower'],
        initial_rank_lower=None if self_rank else str(RANK),rank_comparison='direct-per-row' if self_rank else 'uniform-R453',pieces=8,time_cells=obj.nt,angles=obj.n,
        interpolation_remainder_old_units=D.rank.decimal(obj.time_remainder,True),angular_factor=str(obj.norm),
        **identities,history=history,source=D.rank.file_sha(__file__))


if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('factory','exterior','reference','candidate'):p.add_argument('--'+k,required=True,type=Path)
    for k,v in [('rad',256),('nt',48),('angles',288),('arc',16000),('levels',5)]:
        p.add_argument('--'+k,type=int,default=v)
    p.add_argument('--goal',default='.008')
    p.add_argument('--fixture',action='store_true')
    p.add_argument('--self-rank',action='store_true')
    result=prove(**vars(p.parse_args()))
    print(json.dumps(result,allow_nan=False),flush=True)
