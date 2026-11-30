"""Physical lifted paths, calibrated true boundary lengths and the common integer for the actual 28-step annulus."""
import argparse, hashlib, heapq, json, math, time
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from scipy.interpolate import CubicHermiteSpline
from scipy.optimize import minimize
from r937_twenty_eight_step_internal_rim_distance_and_physical_variations import fields,segments,TARGET_ARCHIVE,ETA
from r937_first_derivative_boxes_for_the_actual_twenty_cartesian_steps import FirstBoxes
from r937_restore_the_true_limiting_radius_descent_return import restore
from r937_repair_the_actual_bvp_contact_and_curvature import put
from r937_transfer_the_swept_geometric_margins_to_seven_accepted_steps import checked,member
from r894_certified_mass_energy_on_registered_tangent_boxes import PI,interval,hull
from r937_two_real_hard_rim_chords_on_the_original_eight_angle_metric import LEFT,RIGHT


def records(path):
    table={}
    with checked(path,TARGET_ARCHIVE) as archive:
        root=json.loads(member(archive,'summary.json'))
        if not root['complete'] or root['material']!='original eight-angle R937':raise ValueError('target differs')
        for lev in root['levels']:
            if not lev['full_partition']:continue
            raw=member(archive,'complete-paths-'+str(lev['refinement'])+'.json')
            if hashlib.sha256(raw).hexdigest()!=lev['table_sha256']:raise ValueError('fixed material table mismatch')
            for case in json.loads(raw):
                if not case['kind'].startswith('two Clairaut geodesics '):continue
                pp=Q(case['kind'].split()[-1]);L=tuple(map(Q,case['length']))
                for row in case['labels']:
                    p=pp*row['offset_sign'];d=tuple(map(Q,row['endpoint_offset_turns']))
                    old=table.get(p,(L,d))
                    table[p]=[(max(x[0],y[0]),min(x[1],y[1])) for x,y in zip(old,(L,d),strict=True)]
        if not table or any(a>b for pair in table.values() for a,b in pair):raise ValueError('inconsistent material intervals')
    return table


def quadrature(shape,knots,turns,order,save=None):
    t=np.array(knots,float);v=np.asarray(turns);width=np.diff(t)
    q,w=np.polynomial.legendre.leggauss(order);q=(1+q)/2;w=w/2
    ts=t[:-1,None]+width[:,None]*q
    p=2*np.pi*((1-q)*v[:-1,None]+q*v[1:,None])
    # Work in the segment coordinate u, not dt; this remains well conditioned on tiny knots.
    angle=2*np.pi*np.diff(v)
    y=fields(shape,ts,p);der=width[:,None,None]*y[:,:,1]+angle[:,None,None]*y[:,:,2]
    speed=np.linalg.norm(der,axis=-1)
    if not np.isfinite(speed).all():raise ArithmeticError('physical path speed is nonfinite at '+str(np.argwhere(~np.isfinite(speed))[:4].tolist()))
    good=speed>0
    unit=np.divide(der,speed[:,:,None],out=np.zeros_like(der),where=good[:,:,None])
    if np.any(~good):
        # The length of a parametrized path also makes sense at a stationary point.
        # Its zero-speed norm derivative is here represented by the zero subgradient.
        print(json.dumps(dict(zero_speed_subgradient=[[str(knots[i]),str(knots[i+1]),float(ts[i,j]),float(p[i,j])]
             for i,j in np.argwhere(~good)[:12]])),flush=True)
    cur=width[:,None,None]*y[:,:,4]+angle[:,None,None]*y[:,:,5]
    tilt=(unit*y[:,:,2]).sum(axis=-1)
    pos=(unit*cur).sum(axis=-1)
    grad=np.zeros(len(v))
    grad[:-1]=2*np.pi*((pos*(1-q)-tilt)@w)
    grad[1:]+=2*np.pi*((pos*q+tilt)@w)
    length=float((speed@w).sum())
    if save is not None:
        # Exact formula differentiated in each local spatial coefficient, discretized
        # on the same physical path; the full derivative is retained, not only its norm.
        spatial=np.zeros_like(save.q)
        for j in range(len(width)):
            B=save.basis(ts[j],p[j])
            db=width[j]*B[:,1]+angle[j]*B[:,2]
            spatial+=np.einsum('n,nk,nj->kj',w,db,unit[j])
        return length,grad,spatial
    return length,grad



def numerical_knots(actual):
    # These are vertices of a proposed path. Formula boundaries are applied to
    # the rigorously defined path separately, including distinct exact cuts that
    # have identical binary64 representations.
    candidates=sorted({LEFT,RIGHT}|{t for t in actual.edges if LEFT<t<RIGHT}|
                      {LEFT+(RIGHT-LEFT)*j/32 for j in range(33)})
    v=[LEFT]
    for t in candidates[1:-1]:
        if float(t)-float(v[-1])>2e-10 and float(RIGHT)-float(t)>2e-10:v.append(t)
    v.append(RIGHT)
    if min(np.diff(np.asarray(v,float)))<=0:raise ArithmeticError('nonpositive proposed radial edge')
    return v


class Proposal:
    def __init__(self,shape,ts,N=64):
        self.ts=np.asarray(ts,float);self.pgrid=np.arange(N+1)*2*np.pi/N
        z,w=np.polynomial.legendre.leggauss(4);self.z=(1+z)/2;self.w=w/2
        self.width=np.diff(self.ts);t=self.ts[:-1,None]+self.width[:,None]*self.z
        self.inter=[]
        for group in np.array_split(np.arange(len(t)),max(1,(len(t)+3)//4)):
            tb=t[group]
            tt=np.broadcast_to(tb[:,:,None],(len(tb),len(z),N))
            pp=np.broadcast_to(self.pgrid[:-1],tt.shape)
            y=fields(shape,tt,pp)
            y=np.concatenate((y,y[:,:,:1]),axis=2)
            for row in y:
                self.inter.append([CubicHermiteSpline(self.pgrid,rv[:,[1,2]],rv[:,[4,5]],axis=0,extrapolate='periodic') for rv in row])

    def edges(self,l,r):
        l=np.asarray(l);r=np.asarray(r)
        z=self.z;w=self.w;rr=(r-l)*2*np.pi
        a=2*np.pi*((1-z)*l[...,None]+z*r[...,None])
        Q0=[];Q1=[]
        for k,spl in enumerate(self.inter):
            arc=a[k]
            Q0.append(np.stack([s(arc[...,j]) for j,s in enumerate(spl)],axis=-3))
            Q1.append(np.stack([s(arc[...,j],1) for j,s in enumerate(spl)],axis=-3))
        T=np.stack(Q0);dT=np.stack(Q1)
        width=self.width.reshape((-1,)+(1,)*(l.ndim-1))
        vel=width[...,None,None]*T[...,0,:]+rr[...,None,None]*T[...,1,:]
        length=np.linalg.norm(vel,axis=-1)
        if np.any(length<=0) or not np.isfinite(length).all():raise ArithmeticError('invalid interpolated proposal tangent')
        V=vel/length[...,None];v=np.einsum('...i,...i->...',V,T[...,1,:])
        d=np.einsum('...i,...i->...',V,width[...,None,None]*dT[...,0,:]+rr[...,None,None]*dT[...,1,:])
        return length@w,2*np.pi*((d*(1-z)-v)@w),2*np.pi*((d*z+v)@w)

    def starts(self,p,n=48):
        ring=np.arange(n);shifts=np.arange(-3,4);m=len(self.width)
        ini=np.broadcast_to(ring[None,:,None]/n,(m,n,len(shifts)))
        end=ini+shifts[None,None,:]/n;edges=self.edges(ini,end)[0]-2*np.pi*float(p)*(end-ini)
        cost=np.zeros(n);parents=[]
        for w in edges:
            tab=(cost[:,None]+w)[(ring[:,None]-shifts)%n,np.arange(len(shifts))]
            d=shifts[np.argmin(tab,axis=-1)];parents.append(d);cost=tab.min(axis=-1)
        j=int(cost.argmin());path=[j]
        for d in reversed(parents):path.append(path[-1]-int(d[path[-1]%n]))
        return np.asarray(path[::-1])/n

    def optimized(self,momentum):
        p=float(momentum);initial=self.starts(momentum)
        def eval(turns):
            lens,a,b=self.edges(turns[:-1],turns[1:]);g=np.zeros_like(turns)
            g[:-1]=a;g[1:]+=b;g[0]+=2*np.pi*p;g[-1]-=2*np.pi*p
            return float(lens.sum()-2*np.pi*p*(turns[-1]-turns[0])),g
        z=minimize(eval,initial,jac=True,method='L-BFGS-B',bounds=[(x-.2,x+.2) for x in initial],
                   options=dict(ftol=2.e-12,maxiter=80,maxls=16))
        return [Q(int(round(x*2**25)),2**25) for x in z.x],dict(status=str(z.message),iterations=int(z.nit))


def subdivide(ts,turns,cuts):
    for a,b,u,v in segments(ts,turns):
        x=sorted({a,b}|{q for q in cuts if a<q<b})
        for l,r in zip(x[:-1],x[1:],strict=True):
            yield l,r,u+(v-u)*(l-a)/(b-a),u+(v-u)*(r-a)/(b-a)


def winding(table,U,raw,eta):
    # True length / sqrt(1-eta) <= V, independent of the chosen path direction.
    V=(interval(U)/(interval(1)-eta).sqrt()).hi;lo=hi=None;rows=[]
    for p,(L,d) in sorted(table.items()):
        L=hull(*L);d=hull(*d)
        if p==0:
            if L.lo>V:return dict(empty=True,meridian=True,lo=None,hi=None,rows=rows)
            continue
        # k in d-raw+([-V,V]-L)/(2*pi*p), with interval division preserving both signs.
        K=d-raw+(hull(-V,V)-L)/(2*PI*p)
        l,h=math.ceil(K.lo),math.floor(K.hi)
        lo=l if lo is None else max(l,lo);hi=h if hi is None else min(h,hi)
        rows.append([str(p),str(K.lo),str(K.hi),l,h])
    return dict(lo=lo,hi=hi,empty=lo is not None and hi is not None and lo>hi,meridian=False,rows=rows)


def enclose(model,ts,turns,table,goal,out,name,seconds=230):
    heap=[];U=Q(0);unknown=0;count=0
    def add(a,b,u,v):
        nonlocal U,unknown,count
        count+=1
        try:
            Y,Z=model.field(a,b,min(u,v),max(u,v))
            X=[(b-a)*y+2*PI*(v-u)*z for y,z in zip(Y,Z,strict=True)]
            length=sum(x.sq() for x in X).sqrt();l,h=length.lo,length.hi;U+=h
            rank=float(h-l)
        except ArithmeticError:
            l=h=None;unknown+=1;rank=float('inf')
        heapq.heappush(heap,(-rank,count,(a,b,u,v),l,h))
    for q in subdivide(ts,turns,set(model.edges)):add(*q)
    stop=time.monotonic()+seconds
    while (unknown or U>goal) and count<12000 and time.monotonic()<stop:
        _,_,(a,b,u,v),l,h=heapq.heappop(heap)
        if h is None:unknown-=1
        else:U-=h
        m=(a+b)/2;n=(u+v)/2;add(a,m,u,n);add(m,b,n,v)
    leaves=[[list(map(str,x)),None if l is None else str(l),None if h is None else str(h)] for _,_,x,l,h in heap]
    leaves.sort(key=lambda r:Q(r[0][0]))
    if leaves[0][0][0]!=str(ts[0]) or leaves[-1][0][1]!=str(ts[-1]) or any(Q(a[0][1])!=Q(b[0][0]) for a,b in zip(leaves[:-1],leaves[1:],strict=True)):
        raise ArithmeticError('physical path cover has a radial gap')
    put(out/(name+'-complete-cover.json'),leaves)
    return dict(upper=None if unknown else str(U),unknown=unknown,leaves=len(heap),evaluations=count,
        integer=None if unknown else winding(table,U,turns[-1]-turns[0],ETA))


def main():
    ap=argparse.ArgumentParser()
    for k in ('previous_params','original','accepted_contact','six','arclength','twelve','seventeen','twenty','twenty_four','radius_run','radius_sha','material','out'):
        ap.add_argument(k,type=str if k=='radius_sha' else Path)
    a=ap.parse_args();a.out.mkdir(parents=True,exist_ok=True)
    st=dict(complete=False,paths=[],fixed_tolerance=str(ETA),registration_excluded=False,shape_qualifies=False)
    try:
        W=restore(a,a.radius_sha);m=FirstBoxes(W);ts=numerical_knots(m)
        st.update(input_steps=W.number,radial_vertices=list(map(str,ts)),exact_formula_cuts=list(map(str,m.edges)))
        tab=records(a.material);st['calibrations']={str(p):[list(map(str,x)) for x in rec] for p,rec in tab.items()}
        ps=sorted(tab);pp=[ps[0],ps[len(ps)//4],Q(0),ps[3*len(ps)//4],ps[-1]]
        approx=Proposal(W.registered,ts);paths=[]
        for i,p in enumerate(dict.fromkeys(pp)):
            turns,opt=approx.optimized(p);v=np.asarray(turns,float)
            low=quadrature(W.registered,ts,v,6)[0];high,gt,dq=quadrature(W.registered,ts,v,12,W.extra[-1])
            np.savez_compressed(a.out/f'path-{i}-shape-variation.npz',last_centres=np.asarray(W.extra[-1].centres),
                        dlength_dq=dq,dlength_dturn=gt)
            raw=turns[-1]-turns[0];L,d=tab[p]
            aff=float(L[0])+2*np.pi*float(p)*(float(raw)-float(sum(d)/2))
            row=dict(momentum=str(p),turns=list(map(str,turns)),raw_increment=str(raw),numerical_length=[low,high],
                     fitness_at_zero_winding=high-abs(aff),proposal=opt)
            st['paths'].append(row);paths.append((high-abs(aff),i,turns,high))
            put(a.out/'summary.json',st)
        # Each sign gets at least one candidate. Every certified U subsequently uses ALL p records.
        order=[]
        for sign in (1,-1,0):
            group=[q for q in paths if np.sign(float(Q(st['paths'][q[1]]['momentum'])))==sign]
            if group:order.append(min(group,key=lambda v:v[0]))
        lower=upper=None
        for _,i,v,h in order:
            name=f'path-{i}';ans=enclose(m,ts,v,tab,Q.from_float(h*1.03),a.out,name)
            st['paths'][i]['verified']=ans;k=ans['integer']
            if k is not None:
                if k['empty']:st['registration_excluded']=True
                if k['lo'] is not None:lower=k['lo'] if lower is None else max(lower,k['lo'])
                if k['hi'] is not None:upper=k['hi'] if upper is None else min(upper,k['hi'])
            st['common_integer_interval']=[lower,upper]
            st['registration_excluded']|=lower is not None and upper is not None and lower>upper
            put(a.out/'summary.json',st)
        st['complete']=True
    except Exception as ex:
        st['error']=type(ex).__name__+': '+str(ex);raise
    finally:
        put(a.out/'summary.json',st)
        print(json.dumps(dict(complete=st['complete'],error=st.get('error'),integer=st.get('common_integer_interval'),
              excluded=st['registration_excluded'],lengths=[(v['momentum'],v['numerical_length'],v.get('verified',{}).get('upper')) for v in st['paths']]),separators=(',',':')),flush=True)

if __name__=='__main__':main()
