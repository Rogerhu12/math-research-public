"""Test the registered short-mirror obstruction and construct a shared radius from two signed axis turns."""
import argparse
import hashlib
import json
import time
import traceback
from fractions import Fraction as F
from math import comb
from pathlib import Path

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, linprog, minimize


def file_sha(f):
    with f.open('rb') as h:return hashlib.file_digest(h,'sha256').hexdigest()


def read_ends(folder,cfg):
    for r in cfg['files']:
        f=folder/r['name']
        if f.stat().st_size!=r['bytes'] or file_sha(f)!=r['sha256']:raise ValueError('Wrong paid physical archive')
    with np.load(folder/cfg['files'][0]['name'],allow_pickle=False) as z:
        p0,v0,acc=z['meridian'][-1,:3]
    with np.load(folder/cfg['files'][1]['name'],allow_pickle=False) as z:
        stop,=np.flatnonzero(z['selected_p']==.55)
        us=z['material_u'];ix=[0,len(us)//4]
        if max(abs(us[ix]-np.array([0,np.pi/2])))>1.e-12:raise ValueError('Missing the two original mirror labels')
        jets=[z['full_shoulder_nine'],z['all_nine_at_selected_radii'][stop]]
        H=float(z['height']);delta=float(z['delta'])
        v1=-(.8+delta*float(z['final_scaled_evolution'][3,0]))
    out=[]
    for port in jets:
        d=[]
        for axis,k in enumerate(ix):
            J=port[:,:,k];rad=[axis,2];vel=J[1,0,rad];speed=np.linalg.norm(vel)
            n=np.array([vel[1],-vel[0]])/speed
            physical=np.cross(J[0,1],J[1,0]);physical/=np.linalg.norm(physical)
            cosine=float(physical[rad]@n)
            if abs(cosine)<.999999:raise ValueError('The recorded normal is not the signed mirror normal')
            d.append(dict(normal_orientation_cosine=cosine,position=J[0,0,rad].tolist(),angle=float(np.arctan2(vel[0],vel[1])),
                          meridian_curvature=float(n@J[2,0,rad]/speed**2),
                          latitude_normal_curvature=float(n@J[0,2,rad]/(J[0,1]@J[0,1])),
                          tangent_rz_dyadic=vel.tolist(),radial_speed=float(speed),latitude_speed=float(np.linalg.norm(J[0,1]))))
        out.append(d)
    signs=[int(np.sign(row['normal_orientation_cosine'])) for row in out[0]]
    if signs!=[int(np.sign(row['normal_orientation_cosine'])) for row in out[1]]:raise ValueError('A hard meridian has inconsistent end coorientations')
    return dict(ports=out,mirror_orientation_product=signs[0]*signs[1],p0=float(p0),v0=float(v0),a0=float(acc),p1=.55,v1=v1,H=H)


def dot2(u,v):return sum(a*b for a,b in zip(u,v,strict=True))


def old_obstruction(D):
    Q=lambda v:F.from_float(float(v))
    L=Q(.885);p0,v0,a0,p1,v1=[Q(D[k]) for k in ('p0','v0','a0','p1','v1')]
    d1=20*(p1-p0)/L**2-(12*v0+8*v1)/L-2*a0;d2=20*(p0-p1)/L**2+(8*v0+12*v1)/L+a0
    # The rational-sector argument in the accompanying lemma only uses these strict windows.
    lo,hi=D['ports'][0][1],D['ports'][1][1]
    X=np.asarray(hi['position'])-lo['position'];angles=[lo['angle'],hi['angle']]
    # Validate the original stored tangent ratio without using floating atan for the proof gate.
    t0,t1=[r['tangent_rz_dyadic'] for r in (lo,hi)]
    def tan_gate(vec,low,high):
        # tan is increasing on this principal quadrant. Taylor enclosures evaluated as rationals.
        from math import factorial
        def trig(a,odd):
            n=int(odd);s=sum((-1)**k*a**(2*k+n)/factorial(2*k+n) for k in range(9))
            e=abs(a)**(18+n)/factorial(18+n)
            return (s-e,s+e)
        def sub(a):
            si,co=trig(a,True),trig(a,False);x,z=(Q(v) for v in vec)
            return (min(x*c for c in co)-max(z*v for v in si),max(x*c for c in co)-min(z*v for v in si))
        return vec[1]>0 and sub(low)[0]>0 and sub(high)[1]<0
    theta_ok=tan_gate(t0,F('.36'),F('.37')) and tan_gate(t1,F('-.98'),F('-.96'))
    ref_ok=0<a0<F('.175') and d1<F('-.40') and d2<F('-3.28') and L<F('.886')
    dx,dz=(Q(a)-Q(b) for a,b in zip(hi['position'],lo['position'],strict=True))
    chord_ok=dx>F('.175') and 0<dz<F('.680')
    left=F('.680')-F('.175')*F('.139')-L*F('.667')
    right=(F('.479')+F('.730')-F('1.32')*F('.668'))/F('4.55')
    return dict(former_radius_second_derivative_bernstein=[str(a) for a in (a0,d1,d2,0)],
                source_window=bool(ref_ok),principal_angle_window=bool(theta_ok),registered_chord_window=bool(chord_ok),
                exact_projected_left_upper=str(left),exact_projected_right_lower=str(right),
                pole_heights_suffice=bool(10/(2*D['H'])<4.55),registered_displacement=X.tolist(),headings=angles,
                excluded_for_fixed_mirrors=bool(ref_ok and theta_ok and chord_ok and left<right and 10/(2*D['H'])<4.55))


def weights(xs,pattern,width):
    # Interior transitions are linear. The resulting curvatures are continuous and the positions are C2.
    out=np.ones_like(xs);sign=1.
    for loc in pattern:
        h=width if loc>2*width else loc*.8
        out-=2*sign*np.clip((xs-loc+h)/(2*h),0,1);sign=-sign
    return np.clip(out,-1,1)


class ArcTable:
    """All linear integral maps are built from the same piecewise polynomial in physical arclength."""
    def __init__(self,D,rule,opt,n):
        self.D=D;self.L=opt['length'];self.r=opt['p_floor'];self.B=opt['B'];width=opt['half_transition_width']
        self.acceleration_clip=opt['acceleration_clip']
        split=[0.,1.,.975]+np.linspace(0,1,opt['base_knots']).tolist()
        for path in rule:
            for a in path:
                h=width if a>2*width else .8*a;split.extend((a-h,a+h))
        split.extend(a for seq in rule for a in seq)
        self.x=np.unique(np.clip(split,0,1));self.m=m=len(self.x);self.s=self.x*self.L
        self.c=np.array([weights(self.x,seq,width) for seq in rule])
        for i,seq in enumerate(rule):
            for a in seq:self.c[i,self.x==a]=0.
        self.w=np.minimum(1.,(1-self.x)/.025)
        # Separate choices are continuous across knots, without introducing jumps in the recovered ell_i.
        q,w=np.polynomial.legendre.leggauss(n);yv=(q+1)*.5;wg=w*.5
        ng,wg0=np.polynomial.legendre.leggauss(6);yg=(ng+1)*.5;weight=wg0*.5
        def maps(factors):
            # At each quadrature sample x obtain the integral of f and its first physical moment.
            def piece(l,h,y):
                s=l+h*y
                vals=np.ones_like(s)
                for ar in factors:vals*=ar[kk]+(ar[kk+1]-ar[kk])*s
                yb=np.stack((1-s,s),axis=-1)
                return vals[...,None]*yb
            xs=[];ss=[];rows=[];moms=[];full=np.zeros(m);moment=full.copy()
            for kk,ds in enumerate(np.diff(self.s)):
                b=self.s[kk]
                for z in yv:
                    y=z*yg;M=piece(0.,z,yg)*(weight*ds*z)[:,None]
                    R=full.copy();R[kk:kk+2]+=M.sum(axis=0);V=moment.copy();V[kk:kk+2]+=(M*(b+ds*y)[:,None]).sum(axis=0)
                    xs.append(b+ds*z);ss.append(ds*wg[(len(xs)-1)%n]);rows.append(R);moms.append(V)
                M=piece(0.,1.,yg)*(weight*ds)[:,None];full[kk:kk+2]+=M.sum(axis=0)
                moment[kk:kk+2]+=(M*(b+ds*yg)[:,None]).sum(axis=0)
            return np.array(rows),np.array(moms),full,moment,np.array(xs),np.array(ss)
        q,mom,self.qend,mend,self.station,self.wg=maps((self.w,*self.c))
        self.pp=self.station[:,None]*q-mom;self.dp=q
        self.pend=self.L*self.qend-mend
        data=[maps((self.w,sign)) for sign in self.c]
        self.angle=np.stack([v[0] for v in data]);self.turn=np.stack([v[2] for v in data])
        self.th=np.array([[p['angle'] for p in end] for end in D['ports']])
        self.delta=np.array([np.array(b['position'])-np.array(a['position']) for a,b in zip(*D['ports'],strict=True)])
        self.num=3*m+1
        # z[-1] is a single shared change to physical target height.
        eq=[];rhs=[]
        def add(v,k,b):
            row=np.zeros(self.num);row[k*m:(k+1)*m]=v;eq.append(row);rhs.append(b)
        e=np.eye(m)
        add(self.qend,0,D['v1']-D['v0']);add(self.pend,0,D['p1']-D['p0']-self.L*D['v0']);add(e[0],0,D['a0'])
        for i in range(2):
            add(self.turn[i],i+1,self.th[1,i]-self.th[0,i]);add(e[0],i+1,D['ports'][0][i]['meridian_curvature'])
            row=np.zeros(self.num);row[m-1]=self.c[1-i,-1];row[(i+2)*m-1]=D['p1']*D['ports'][1][i]['latitude_normal_curvature']
            eq.append(row);rhs.append(0.)
        self.eq=np.array(eq);self.rhs=np.array(rhs)
        # With |p''|<=A, integration from either fixed end gives two concave quadratic lower
        # functions. Each one's minimum on a cell is attained at an endpoint. The search floor
        # on the remaining central cells is imposed below AND tested by exact Bernstein bounds.
        A=self.acceleration_clip;s=self.s;D0=self.D
        q0=D0['p0']+D0['v0']*s-.5*A*s*s
        y=self.L-s;q1=D0['p1']-D0['v1']*y-.5*A*y*y
        cell_floor=np.maximum(self.r,np.maximum(np.minimum(q0[:-1],q0[1:]),np.minimum(q1[:-1],q1[1:]))-1.e-10)
        nr=np.minimum(np.r_[cell_floor[0],cell_floor],np.r_[cell_floor,cell_floor[-1]])
        self.radius_floor_per_node=nr
        con=[];bound=[]
        P=np.zeros((len(self.station),self.num));P[:,:m]=-self.pp
        con.extend(P[::max(1,n//3)]);bound.extend((D0['p0']+D0['v0']*self.station-self.r)[::max(1,n//3)])
        for i in range(2):
            for sign in (-1,1):
                R=np.zeros((m,self.num));R[:,:m]=sign*e;R[:,(i+1)*m:(i+2)*m]=-self.B*nr[:,None]*e
                con.extend(R);bound.extend(np.zeros(m))
        # On a positive-K latitude the whole second form is definite. Two measured cooriented
        # mirror curvatures therefore cannot have opposite signs. Impose this on every entire span.
        co=D['mirror_orientation_product'];affected=set()
        for j in range(m-1):
            if any(co*c0*c1<0 for c0 in self.c[0,j:j+2] for c1 in self.c[1,j:j+2]):
                affected.update((j,j+1))
        self.sign_limited=np.array(sorted(affected),dtype=int)
        for j in self.sign_limited:
            row=np.zeros(self.num);row[j]=co;con.append(row);bound.append(0.)
        self.ineq=np.array(con);self.ub=np.array(bound)
        self.lb=np.r_[np.full(m,-self.acceleration_clip),np.full(2*m,opt['amplitude_floor']),opt['height_min']-D['H']]
        self.hb=np.r_[np.full(m,self.acceleration_clip),np.full(2*m,self.B),opt['height_max']-D['H']]

    def displacement(self,z):
        m=self.m;b=z[m:3*m].reshape(2,m);theta=self.th[0,:,None]+np.einsum('inm,im->in',self.angle,b)
        sin,cos=np.sin(theta),np.cos(theta);move=np.stack((sin@self.wg,cos@self.wg),axis=1)
        residual=move-self.delta;residual[:,1]-=z[-1];J=np.zeros((2,2,len(z)))
        for i in range(2):
            sl=slice((i+1)*m,(i+2)*m)
            J[i,0,sl]=(cos[i]*self.wg)@self.angle[i];J[i,1,sl]=(-sin[i]*self.wg)@self.angle[i]
        J[:,1,-1]=-1.
        return residual.ravel(),J.reshape(4,-1)

    def diagnostics(self,z):
        err,_=self.displacement(z);a=z[:self.m]
        p=self.D['p0']+self.station*self.D['v0']+self.pp@a
        return dict(endpoint_errors=err.tolist(),max_position_error=float(abs(err).max()),height=float(self.D['H']+z[-1]),
                    max_linear_equality_error=float(abs(self.eq@z-self.rhs).max()),
                    max_linear_inequality_error=float(np.max(self.ineq@z-self.ub)),
                    min_radius_sample=float(p.min()),max_radius_sample=float(p.max()),curvature_budget=self.B)

def solve(T,opt):
    init=linprog(np.zeros(T.num),A_ub=T.ineq,b_ub=T.ub,A_eq=T.eq,b_eq=T.rhs,
                 bounds=list(zip(T.lb,T.hb,strict=True)),method='highs')
    if not init.success:return None,dict(status='linear_capacity_insufficient',solver_message=init.message)
    bound=Bounds(T.lb,T.hb)
    cons=[LinearConstraint(T.eq,T.rhs,T.rhs),LinearConstraint(T.ineq,-np.inf,T.ub)]
    m=T.m
    def smooth(z):
        Z=z[:3*m].reshape(3,m);d=np.diff(Z,axis=1)
        g=np.zeros_like(Z);g[:,:-1]-=d;g[:,1:]+=d
        return .5*np.sum(d*d),np.r_[g.ravel(),0.]
    z=init.x;hist=[];best=z.copy();error=np.inf
    for scale in opt['regularization']:
        def objective(y):
            a,J=T.displacement(y);s,g=smooth(y)
            return .5*(a@a)+scale*s,J.T@a+scale*g
        r=minimize(objective,z,jac=True,bounds=bound,constraints=cons,method='SLSQP',
                   options={'maxiter':opt['maxiter'],'ftol':1e-14,'disp':False})
        z=r.x;d=T.diagnostics(z);hist.append(dict(status=int(r.status),message=r.message,iterations=int(r.nit),**d))
        if (d['max_position_error']<error and d['max_linear_equality_error']<1.e-8 and
                d['max_linear_inequality_error']<1.e-8):
            error=d['max_position_error'];best=z.copy()
    return best,dict(status='solved_finite_parameter_problem',iterations=hist,work=T.diagnostics(best))


def product(a,b):
    n,m=len(a)-1,len(b)-1
    return [sum(F(comb(n,i)*comb(m,k-i),comb(n+m,k))*a[i]*b[k-i]
                for i in range(max(0,k-m),min(n,k)+1)) for k in range(n+m+1)]


def primitive(b,start,ds):
    out=[start]
    for x in b:out.append(out[-1]+ds*x/len(b))
    return out


def certify_radius(T,z,Bfinal):
    """Correct two interior a coefficients over Q, then check every finite polynomial radius span over Q."""
    bits=lambda v:F.from_float(float(v))
    m=T.m;L=bits(T.L);x=[bits(v)*L for v in T.x];w=[bits(v) for v in T.w]
    c=[[bits(v) for v in row] for row in T.c];a=[bits(v) for v in z[:m]]
    b=[[bits(v) for v in row] for row in z[m:3*m].reshape(2,m)]
    D=T.D;p0,v0,p1,v1=[bits(D[k]) for k in ('p0','v0','p1','v1')]
    a[0]=bits(D['a0'])
    B=F(Bfinal);floor=F('0.475')
    def advance(A,p=p0,v=v0,only_ends=False):
        lo=p;hi=p;abs_acc=F(0);bound=F(0);vm=F(0);margin=None
        for j in range(m-1):
            h=x[j+1]-x[j]
            acc=product(product(w[j:j+2],c[0][j:j+2]),product(c[1][j:j+2],A[j:j+2]))
            V=primitive(acc,v,h);P=primitive(V,p,h);v,p=V[-1],P[-1]
            lo=min(lo,*P);hi=max(hi,*P);abs_acc=max(abs_acc,*map(abs,acc));vm=max(vm,*map(abs,V))
            if not only_ends:
                if min(P)>0:bound=max(bound,max(map(abs,acc))/min(P))
                for i,row in enumerate(b):
                    Bp=[B*x for x in product(P,row[j:j+2])]
                    ac=product(A[j:j+2],c[1-i][j:j+2])
                    ac=product(ac,[F(1)]*(len(Bp)-len(ac)+1))
                    this=min(x-abs(y) for x,y in zip(Bp,ac,strict=True))
                    margin=this if margin is None else min(margin,this)
        return p,v,lo,hi,abs_acc,bound,vm,margin
    # Leave coefficients constrained by whole-positive-latitude definiteness untouched in the exact two-column correction.
    co=D['mirror_orientation_product']
    for i in T.sign_limited:
        if co*a[i]>0:a[i]=F(0)
    if 0 in T.sign_limited and a[0]!=bits(D['a0']):raise ArithmeticError('The inlet signs exclude these carriers')
    p,v,*_=advance(a,only_ends=True)
    # Pivot selection is numerical; both correction columns and the solve below are then exact.
    det=np.outer(T.pend,T.qend)-np.outer(T.qend,T.pend)
    free=[i for i in range(1,m-1) if i not in T.sign_limited]
    if len(free)<2:raise ArithmeticError('No unconstrained exact endpoint pivots')
    y,zcol=np.unravel_index(abs(det[np.ix_(free,free)]).argmax(),(len(free),len(free)))
    j,k=free[y],free[zcol]
    q=[]
    for i in (j,k):
        vct=a.copy();vct[i]+=1;pj,vj,*_=advance(vct,only_ends=True);q.append((pj-p,vj-v))
    det=q[0][0]*q[1][1]-q[1][0]*q[0][1]
    da=((p1-p)*q[1][1]-q[1][0]*(v1-v))/det;db=(q[0][0]*(v1-v)-(p1-p)*q[0][1])/det
    a[j]+=da;a[k]+=db
    p,v,lo,hi,max_acc,K,vmax,margin=advance(a)
    amp=max(map(abs,[y for row in b for y in row]));bmin=min(y for row in b for y in row)
    constant_bounds=all(abs(y)<=1 for row in (w,*c) for y in row)
    # L, p0, v0 and all break/weight values are exactly the saved dyadics. a lists two rational corrections.
    exact=dict(p0=str(p0),v0=str(v0),L=str(L),a=[str(val) for val in a],p1=str(p1),v1=str(v1))
    definite=all(co*a[j]<=0 for j in T.sign_limited)
    passed=(definite and p==p1 and v==v1 and a[0]==bits(D['a0']) and w[-1]==0 and lo>=floor and margin>0 and amp<B and bmin>0 and constant_bounds)
    return dict(passed=bool(passed),whole_positive_latitude_axis_signs=bool(definite),sign_limited_nodes=T.sign_limited.tolist(),radius_min=float(lo),radius_max=float(hi),maximum_velocity=float(vmax),
                maximum_abs_acceleration=float(max_acc),maximum_abs_intrinsic_K=(float(K) if lo>0 else None),
                exact_endpoint_radius_twojets=bool(p==p1 and v==v1 and a[0]==bits(D['a0']) and w[-1]==0),width_margin=float(margin),
                turn_amplitude_upper=float(amp),turn_amplitude_lower=float(bmin),
                two_exact_coefficient_corrections=[int(j),int(k),float(da),float(db)],definition=exact)


def main():
    ap=argparse.ArgumentParser()
    for nm in ('config','out','parent'):ap.add_argument('--'+nm,required=True,type=Path)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());opt=cfg['search']
    out=args.out;out.mkdir(parents=True,exist_ok=True);start=time.perf_counter_ns()
    doc=dict(status='entered',repeated_shoulder=0,repeated_receiver=0,old_quintic_bridge_LP=0,cases=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;q=out/'summary.tmp'
        q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    save()
    try:
        D=read_ends(args.parent,cfg);doc['sources']=D
        old=cfg['previous_receipt']
        if file_sha(args.parent/old['name'])!=old['sha256']:raise ValueError('Previous paid summary changed')
        paid=json.loads((args.parent/old['name']).read_bytes())
        if not paid['early_switch']['excluded_for_fixed_mirrors'] or len(paid['cases'])!=12 or any(q['status']!='linear_capacity_insufficient' for q in paid['cases']):raise ValueError('Previous rectangular tests incompletely archived')
        doc['early_switch']=paid['early_switch']
        doc['first_conflict']=dict(a=D['a0'],as_applied=opt['B']*.48*D['ports'][0][0]['meridian_curvature'],
                                   correct_local_input=opt['B']*D['p0']*D['ports'][0][0]['meridian_curvature'])
        save()
        if not doc['early_switch']['excluded_for_fixed_mirrors']:raise ValueError('The paid source did not pass all rigorously tested old-reference windows')
        least=np.inf;choice=None
        for i,rule in enumerate(opt['sign_patterns']):
            T=ArcTable(D,rule,opt,opt['order']);z,case=solve(T,opt)
            case['left_local_radius_lower']=float(T.radius_floor_per_node[0])
            case.update(index=i,sign_patterns=rule);doc['cases'].append(case)
            if z is not None:
                H=ArcTable(D,rule,opt,opt['held_order']);result=H.diagnostics(z)
                case['independent']=result
                try:proof=certify_radius(T,z,opt['final_B'])
                except (ValueError,ArithmeticError,ZeroDivisionError) as exc:
                    case['continuous_polynomial_gate']=dict(passed=False,exception=repr(exc));save();continue
                definition=proof.pop('definition');case['continuous_polynomial_gate']=proof
                fit=max(result['max_position_error'],result['max_linear_equality_error'],result['max_linear_inequality_error'],
                        float(np.maximum(T.lb-z,z-T.hb).max()),0.)
                if proof['passed'] and fit<least:
                    least=fit;choice=i;path=out/'coupled-radius-and-two-meridians.npz'
                    np.savez_compressed(path,option=i,spans=T.x,physical_length=T.L,weights_w=T.w,
                        long_short_carriers=T.c,coefficients=z,height=result['height'],L=T.L,
                        rational_radius_definition=json.dumps(definition),data=json.dumps(D),configuration=args.config.read_bytes().decode())
                    doc['best']=dict(index=i,archive=path.name,bytes=path.stat().st_size,sha256=file_sha(path),
                        both_axis_endpoint_max_error=fit,physical_height=result['height'],
                        intrinsic_certificate=proof,source_accuracy='Stored original-material Cartesian endpoints; no full shoulder enclosure.')
            save()
            if choice is not None and least<opt['position_goal']:break
        doc['passed_axis_search']=bool(choice is not None and least<opt['position_goal'])
        doc['scope']='The old mirror test uses exact dyadic positions, tangents and radius jets and rigorous rational trigonometric bounds. New radius polynomials and signed shape bounds are enclosed on every span. Terminal axis displacements are numerical quadratures on two independent orders. The remaining whole angular bridge, two-dimensional isometry and reach tests require separate work.'
        doc['status']='complete';save()
    except Exception as exc:
        doc.update(status='partial',exception=repr(exc),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
