"""Use all-radius bounds first, then use the physical curvature intervals to select one new radius."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from math import pi
from pathlib import Path
import time
import traceback
import numpy as np
from scipy.optimize import linprog
from flint import ctx,arb
import r938_bound_every_middle_radius_of_the_two_unchanged_spindle_mirrors_by_its_endpoint_moments_and_spin as box
import r938_choose_a_new_rational_material_radius_from_the_two_actual_closed_spindle_meridians_and_their_frames as old

ar=box.ar


def value(a):return np.array([float(x.mid()) for x in a])


def metrics(K,p,v,geo,B):
    D,N,t,sigma,quat,where=geo
    def norm(x):return np.linalg.norm(x,axis=1)
    def inner(x,y):return np.sum(x*y,axis=1)
    def op(x,y):
        a=inner(x,x);b=inner(y,y)
        return np.sqrt((a+b+np.hypot(a-b,2*inner(x,y)))/2)
    ell=pi*p/2;d=(B-K/B)/2
    c=-(B+K/B)/2;R=t-D*(v/p)[:,None]
    errors=[op(N/B,R/np.maximum(d,1e-12)[:,None])-ell]
    A=N+D*c[:,None];joint=op(A,R)-ell*d
    pc=p*c;om=np.hypot(v,pc);w=pi*om/4
    actual=quat[:,0]*np.cos(w)-pi*np.sinc(w/pi)*(quat[:,2]*pc+quat[:,3]*v)/4
    spin=pi*p*d/4
    short=np.where(spin<pi/2,np.cos(spin)-np.abs(actual),-1.)
    complete=abs(om-(2*np.rint((om-1)/2)+1))-p*d
    errors.extend([joint,short,complete])
    return np.stack(errors,axis=1)


def caps(p,v,geom,B):
    count=len(p);pos=geom[3]
    def passed(k,positive):
        e=metrics(k,p,v,geom,B)
        if positive:return np.max(e,axis=1)<=0
        return e[:,0]<=0
    z=np.zeros(count);zok=passed(z,False);canpos=zok&pos&passed(z,True)
    # The two branches meet at zero only when the extra positive-curvature
    # endpoint constraints are themselves feasible there from the positive side.
    lo=np.where(zok,0.,-B*B);hi=np.where(canpos,B*B,0.)
    troublesome=(~zok)&(~passed(lo,False))
    for _ in range(22):
        k=(lo+hi)/2;ok=np.where(canpos,passed(k,True),passed(k,False))
        lo=np.where(ok,k,lo);hi=np.where(ok,hi,k)
    return lo,troublesome


def geometry_arrays(g):
    return (np.stack([value(z['D']) for z in g]),np.stack([value(z['N']) for z in g]),
        np.stack([value(z['T']) for z in g]),np.asarray([z['negative'] for z in g]),
        np.stack([value(z['spin']) for z in g]),[z['span'] for z in g])


def expand(raw,ref):
    grid=list(map(box.poly.fraction,raw['spans']));L=box.poly.fraction(raw['L']);n=len(grid)
    def twice(a):
        out=[]
        for x,y in zip(a[:-1],a[1:],strict=True):out.extend([x,(x+y)/2])
        return out+[a[-1]]
    knots=[x*L for x in twice(grid)]
    b=[twice(list(map(box.poly.fraction,row))) for row in raw['coefficients'][n:3*n].reshape(2,n)]
    c=[twice(list(map(box.poly.fraction,row))) for row in raw['long_short_carriers']]
    w=twice(list(map(box.poly.fraction,raw['weights_w'])))
    template={**ref,'a':list(map(str,twice(list(map(F,ref['a'])))))}
    return knots,b,c,w,template


def fit(raw,ref,grid,g,B,options):
    knots,b,c,w,tmp=expand(raw,ref);n=len(knots)
    R,h,E,rhs,_=old.full_rows(raw,[],knots,b,c,w,tmp,0,B,options['radius_cap'])
    base=old.affine_radius(knots,c,w,0);p0,v0=map(F,(ref['p0'],ref['v0']))
    for j,(P,V,A) in enumerate(base):
        P[:,-1]=float(p0)+float(v0)*np.linspace(float(knots[j]),float(knots[j+1]),len(P))
        V[:,-1]=float(v0)
    samples=[]
    for x,y in zip(grid[:-1],grid[1:],strict=True):
        t=(x+y)/2
        j=box.bisect_left(knots,t)-1
        if j<0:raise ValueError('Midpoint precedes the physical rim')
        s=float((t-knots[j])/(knots[j+1]-knots[j]))
        samples.append([old.evaluate(row,s) for row in base[j]])
    P,V,A=np.asarray(samples).transpose(1,0,2)
    geo=geometry_arrays(g);a=np.array(list(map(float,map(F,tmp['a']))))
    start=a.copy();history=[];cut0=np.zeros(n+1);cut0[-1]=1.
    def physical(q):
        z=np.r_[q,1.];p,v,acc=P@z,V@z,A@z;K=-acc/p
        mat=metrics(K,p,v,geo,B);applies=(K>1.e-10)&geo[3]
        mat[:,1:]=np.where(applies[:,None],mat[:,1:],-1.)
        mat[:,0]=np.maximum(mat[:,0],np.maximum(abs(K)-B*B,np.linalg.norm(geo[0],axis=1)-pi*p/2))
        i,j=np.unravel_index(np.argmax(mat),mat.shape)
        return float(mat[i,j]),[int(i),int(j)],np.max(mat,axis=0).tolist()
    score,site,_=physical(a);best=a.copy();bestscore=score
    for idx,(trust_p,trust_v) in enumerate(options['trusts']):
        prev=np.r_[a,1.];p,v=P@prev,V@prev
        cap,dead=caps(p,v,geo,B)
        # Positive K uses the two columns and full/quarter-frame rotations.
        # For K<=0 only the sign-independent branch is applied.
        # Do not force a negative bound on K merely to obtain an interior
        # margin at a hard parabolic rim or a zero of either turn.
        cap=np.where(cap>0.,np.maximum(0.,cap-options['interior_curvature_margin']),cap)
        lrows=[-P*cap[:,None]-A,-P+(2/np.pi)*(np.linalg.norm(geo[0],axis=1)+.001)[:,None]*cut0]
        hard=[R];hardrhs=[h]
        for x in lrows[1:]:hard.append(x[:,:-1]);hardrhs.append(-x[:,-1])
        for M,oldval,trust in ((P,p,trust_p),(V,v,trust_v)):
            for sig in (1.,-1.):
                hard.append(sig*M[:,:-1]);hardrhs.append(trust+sig*(oldval-M[:,-1]))
        hard=np.vstack(hard);hardrhs=np.concatenate(hardrhs)
        # One elastic lower-acceleration row per new true cell. Penalize total
        # slope variation weakly, so the new 103-node representation stays regular.
        D=np.diff(np.eye(n),axis=0);zero=np.zeros((len(D),1));ones=-np.ones_like(zero)
        vari=np.vstack((np.c_[D,zero,ones],np.c_[-D,zero,ones]))
        q=lrows[0];flow=np.c_[q[:,:-1],-np.ones((len(q),1)),np.zeros((len(q),1))]
        obs=np.vstack((np.c_[hard,np.zeros((len(hard),2))],flow,vari))
        target=np.r_[hardrhs,-q[:,-1],np.zeros(2*len(D))]
        LP=linprog(np.r_[np.zeros(n),1.,.00002],A_ub=obs,b_ub=target,
            A_eq=np.c_[E,np.zeros((len(E),2))],b_eq=rhs,bounds=[(-35,35)]*n+[(0,None),(0,None)],method='highs')
        choices=[]
        if LP.success:
            for frac in (1.,.75,.5,.25,.125,0.):
                trial=a+frac*(LP.x[:n]-a);err,site,by=physical(trial)
                choices.append((err,frac,site,by,trial))
            score,frac,site,by,a=min(choices,key=lambda z:z[0])
            if score<bestscore:bestscore=score;best=a.copy()
        history.append(dict(trust=[trust_p,trust_v],LP=bool(LP.success),message=str(LP.message),
            skipped_negative_baseline=int(np.sum(dead)),real_trials=[dict(defect=q[0],fraction=q[1],site=q[2],rows=q[3]) for q in choices]))
        if bestscore < -options['work_margin']:break
    if np.array_equal(best,start):return None,None,dict(history=history,status='no_improving_curvature_interval_step',defect=bestscore)
    proposal,cert=old.rationalize(knots,b,c,w,tmp,best,B)
    proposal.update(physical_knots=list(map(str,knots)),curvature_carriers=[list(map(str,row)) for row in c],weight=list(map(str,w)))
    return proposal,(knots,b,c,w),dict(history=history,status='refined_basis_new_radius',defect=bestscore,exact=cert)


def local_check(cur,p,vel,x,g,B):
    b=ar(B);d=(b-cur/b)/2;length=arb.pi()*p/2;R=[v-vel/p*y for v,y in zip(g['T'],g['D'],strict=True)]
    if not d>0:return {'gauss':b*b-abs(cur),'unconditional':-ar(100)}
    rows={'gauss':b*b-abs(cur),'chord':length-box.frame.norm(g['D']),
          'unconditional':length-old.operator_upper([n/b for n in g['N']],[v/d for v in R])}
    if cur.upper()>0 and g['negative']:
        pc=-p*(b+cur/b)/2
        rows['positive_joint']=length*d-old.operator_upper([n+pc/p*t for n,t in zip(g['N'],g['D'],strict=True)],R)
        om=box.frame.norm([vel,pc]);w=arb.pi()*om/4;q=g['spin']
        dot=q[0]*w.cos()-arb.pi()/4*box.sinc(w)*(q[2]*pc+q[3]*vel)
        cost=arb.pi()*p*d/4
        rows['unsigned_quarter_spin']=abs(dot)-cost.cos() if cost.upper()<arb.pi()/2 else ar(0) if cost.lower()>=arb.pi()/2 else abs(dot)-cost.cos()
        k=2*round((float(om.mid())-1)/2)+1;rows['positive_full_spin']=p*d-abs(om-k)
    return rows


def verify_new(grid,g,parameters,ref,B):
    knots,b,c,w=parameters;a=list(map(F,ref['a']));p,v=F(ref['p0']),F(ref['v0']);worst={};excl=None;allowed=True
    for j,h in enumerate(y-x for x,y in zip(knots[:-1],knots[1:],strict=True)):
        acc=box.poly.product(box.poly.product(w[j:j+2],c[0][j:j+2]),box.poly.product(c[1][j:j+2],a[j:j+2]))
        if not all(k[j]+k[j+1]<0 for k in c) and min(acc)<0:allowed=False
        V=box.poly.integral(acc,v,h);P=box.poly.integral(V,p,h);p,v=P[-1],V[-1]
        start=box.bisect_left(grid,knots[j]);stop=box.bisect_left(grid,knots[j+1])
        if grid[start]!=knots[j] or grid[stop]!=knots[j+1]:raise ValueError('Validation partition misses a genuine radius knot')
        size=stop-start
        for k,(vp,vv,va) in enumerate(zip(*[box.divide(q,size) for q in (P,V,acc)],strict=True)):
            where=start+k;data=g[where]
            pp,vk,aa=map(box.frame.bounds,(vp,vv,va));K=-aa/pp
            rows=local_check(K,pp,vk,None,data,B)
            for name,margin in rows.items():
                q=margin.lower()
                if name not in worst or q<worst[name][0]:worst[name]=(q,where)
            # Geometric enclosures contain the middle ray independently of p.
            ar0,v0,q0=[ar(box.poly.split(z)[0][-1]) for z in (vp,vv,va)]
            K0=-q0/ar0
            if K0>0 and data['negative'] and box.impossible(-q0/ar0,(ar0,ar0),(v0,v0),data,B):
                if excl is None:excl=dict(cell=where,physical_s=str((grid[where]+grid[where+1])/2),
                    p=str(ar0),v=str(v0),K=str(K0))
    if p!=F(ref['p1']) or v!=F(ref['v1']):raise ArithmeticError('Exact validation endpoint mismatch')
    return dict(enclosed={k:dict(lower=float(vv.lower()),bound=str(vv),cell=i) for k,(vv,i) in worst.items()},
                all_enclosed_strict=allowed and all(vv>0 for vv,i in worst.values()),signed_chambers=allowed,physical_exclusion=excl)


def main():
    ap=argparse.ArgumentParser()
    for key in ('config','parent','out'):ap.add_argument('--'+key,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(exist_ok=True)
    tm=time.perf_counter_ns();doc=dict(status='entered',old_steps_repeated=0)
    def save():
        doc['inner_ns']=time.perf_counter_ns()-tm
        tmp=out/'writing.tmp';tmp.write_text(json.dumps(doc,allow_nan=False)+'\n');tmp.replace(out/'summary.json')
    save()
    try:
        files=[]
        for rec in cfg['files']:
            p=args.parent/rec['name']
            with p.open('rb') as h:
                if p.stat().st_size!=rec['bytes'] or hashlib.file_digest(h,'sha256').hexdigest()!=rec['sha256']:raise ValueError('A parent file changed')
            files.append(p)
        summ=json.loads(files[1].read_bytes());ex=summ['actual_diameter']['positive_physical_exclusion']
        if not ex or ex['value']<=0:raise ValueError('Expected a certified directed exclusion of the former radius')
        with np.load(files[0],allow_pickle=False) as f:raw={k:f[k].copy() for k in f.files}
        opt=cfg['operator'];ctx.prec=opt['precision']
        oldref=json.loads(str(raw['rational_radius_definition']));grid,g,pv=box.geometry(raw,opt['subdivisions'])
        # The poles alone give this exact relaxed curvature budget.
        B=F(5,1)/box.poly.fraction(raw['height']);doc['geometric_budget']=str(B)
        test=box.enclose(grid,g,pv,B,opt)
        if 'certified_boxes' in test:
            (out/'all-radius-endpoint-boxes.json').write_text(json.dumps(test.pop('certified_boxes'))+'\n')
        doc['all_radii']=test;doc['status']='all_radius_flow_completed';save()
        if test['status'].startswith('all_radii_excluded'):
            doc['status']='physical_mirrors_excluded_for_every_radius';save();return
        profile,params,history=fit(raw,oldref,grid,g,opt['work_B'],opt);doc['search']=history;save()
        if profile is None:doc['status']='no_improvement_from_interval_shooting';save();return
        fil=out/'new-physical-length-radius-on-fixed-curves.json';fil.write_text(json.dumps(profile)+'\n')
        doc['new_radius']=dict(bytes=fil.stat().st_size,sha256=hashlib.sha256(fil.read_bytes()).hexdigest())
        grid2,g2,_=box.geometry(raw,opt['subdivisions']*2)
        for key,bud in [('quarter',F(4)),('actual',B)]:
            doc[key]=verify_new(grid2,g2,params,profile,bud);save()
        doc['status']='new_refined_radius_read';save()
    except Exception as err:
        doc.update(status='failed',error=repr(err),traceback=traceback.format_exc());save();raise


if __name__=='__main__':main()
