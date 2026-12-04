"""Change the common radius while preserving both independently registered unit-speed mirror curves."""
import json
from fractions import Fraction as F
from math import comb
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from flint import arb
import r938_test_the_covariant_turn_of_a_full_latitude_using_only_the_two_fixed_spindle_mirrors as frame

ar=frame.ar
poly=frame.exact


def fixed_geometry(z,depth):
    d=json.loads(str(z['data']));ref=json.loads(str(z['rational_radius_definition']))
    L=poly.fraction(z['L']);knots=[L*poly.fraction(x) for x in z['spans']]
    c=[list(map(poly.fraction,row)) for row in z['long_short_carriers']];w=list(map(poly.fraction,z['weights_w']))
    n=len(knots);b=[[poly.fraction(x) for x in row] for row in z['coefficients'][n:3*n].reshape(2,n)]
    theta=[poly.fraction(x['angle']) for x in d['ports'][0]]
    pos=[[ar(poly.fraction(x)) for x in entry['position']] for entry in d['ports'][0]]
    geom=[];diam=(2*ar(poly.fraction(z['height']))).lower()
    for j,H in enumerate(y-x for x,y in zip(knots[:-1],knots[1:],strict=True)):
        h=H/(1<<depth);fields=[]
        for i in (0,1):
            f=poly.product(poly.product(w[j:j+2],c[i][j:j+2]),b[i][j:j+2])
            t=poly.integral(f,theta[i],H);theta[i]=t[-1]
            fields.extend((poly.parts(t,depth),poly.parts(f,depth)))
        for k,(t0,f0,t1,f1) in enumerate(zip(*fields,strict=True)):
            mid=[];turn=[];nextpos=[];whole=[]
            for i,(t,f) in enumerate(((t0,f0),(t1,f1))):
                halves=poly.split(t);ang=ar(halves[0][-1]);turn.append(ang)
                g=ar(max(map(abs,f)));gp=ar(max((len(f)-1)*abs(y-x)/h for x,y in zip(f[:-1],f[1:],strict=True)))
                dh=ar(h/2);err=(g**2+gp)*dh**3/24
                def advance(previous,part):
                    angle=ar(poly.split(part)[0][-1])
                    return [q+dh*v+(-err).union(err) for q,v in zip(previous,(angle.sin(),angle.cos()),strict=True)]
                q=advance(pos[i],halves[0]);mid.append(q);nextpos.append(advance(q,halves[1]))
                whole.append([x+(-dh).union(dh) for x in q])
                diam=max(diam,(2*frame.norm(q)).lower())
            geom.append((j,k,knots[j]+(k+F(1,2))*h,mid,turn,whole,[frame.bounds(t0),frame.bounds(t1)],ar(poly.split(f0)[0][-1]),frame.bounds(f0)))
            pos=nextpos
    return geom,diam,knots,b,c,w,ref


def hard_balls(geom,H,r):
    X=[];N=[];tags=[]
    for j,k,s,P,T,*_ in geom:
        for i in (0,1):
            rad,z=P[i];angle=T[i]
            for sign in (-1,1):
                for up in (-1,1):
                    q=[ar(0),ar(0),up*z];q[i]=sign*rad
                    n=[ar(0),ar(0),-up*angle.sin()];n[i]=sign*angle.cos()
                    X.append(q);N.append(n);tags.append([j,k,i,sign,up])
    for up in (-1,1):
        X.append([ar(0),ar(0),up*H]);N.append([ar(0),ar(0),ar(up)]);tags.append(['pole',up])
    f=lambda rows:np.asarray([[float(x.mid()) for x in row] for row in rows])
    q,n=f(X),f(N);rr=float(r.mid());tree=cKDTree(q);best=None
    for sign in (-1,1):
        dist,idx=tree.query(q+sign*rr*n,k=4);ii=np.broadcast_to(np.arange(len(q))[:,None],idx.shape)
        score=rr**2-dist**2;score=np.where(ii==idx,-np.inf,score)
        ids=np.argpartition(score.ravel(),-32)[-32:]
        for id in ids:
            i,j=np.unravel_index(id,score.shape);t=idx[i,j]
            d=[v-u for u,v in zip(X[i],X[t],strict=True)]
            res=(2*r*sign*frame.dot(N[i],d)-frame.norm(d)**2).lower()
            if best is None or best[0]<res:best=(res,i,t,sign)
    return dict(proved=bool(best[0]>0),defect_lower=str(best[0]),numeric=float(best[0]),source=tags[best[1]],target=tags[best[2]],sign=best[3],positions=len(X))


def affine_radius(knots,c,w,kdepth):
    """For each original span, Bernstein coefficients of p, p', p'' are affine in the original a nodes."""
    n=len(knots);unit=np.eye(n+1)
    W=[];val=unit[0].copy()*0;vel=val.copy()
    for j,hh in enumerate(np.diff(np.asarray(knots,dtype=float))):
        # The final coordinate is the coefficient of the constant one.
        cc=[np.asarray([float(z) for z in row[j:j+2]]) for row in (w,*c)]
        mult=np.asarray(list(map(float,poly.product(poly.product(w[j:j+2],c[0][j:j+2]),c[1][j:j+2]))))
        A=np.zeros((5,n+1))
        for k in range(5):
            if k<4:A[k,j]+=(4-k)*mult[k]/4
            if k>0:A[k,j+1]+=k*mult[k-1]/4
        V=np.concatenate((vel[None],vel+hh*np.cumsum(A,axis=0)/5))
        P=np.concatenate((val[None],val+hh*np.cumsum(V,axis=0)/6))
        W.append((P,V,A));val=P[-1];vel=V[-1]
    return W


def evaluate(row,t):
    deg=len(row)-1
    return np.einsum('i,i...->...',np.asarray([comb(deg,j)*t**j*(1-t)**(deg-j) for j in range(deg+1)]),row)


def full_rows(z,geom,knots,b,c,w,ref,depth,B,radius_max):
    n=len(knots);base=affine_radius(knots,c,w,depth);pg=float(F(ref['p0']));vg=float(F(ref['v0']))
    rows=[];vals=[];db=[];I=np.eye(n+1)
    def require(A):rows.append(-A[:-1]);vals.append(A[-1])
    def elevate(coeff,deg):
        v=coeff
        while len(v)-1<deg:
            n0=len(v);t=np.arange(1,n0)[:,None]/n0
            v=np.concatenate((v[:1],t*v[:-1]+(1-t)*v[1:],v[-1:]))
        return v
    for j,(P,V,A) in enumerate(base):
        # Add the initial affine solution in the constant column.
        P[:,-1]=pg+vg*np.linspace(float(knots[j]),float(knots[j+1]),len(P))
        V[:,-1]=vg
        for p,a in zip(P,elevate(A,len(P)-1),strict=True):
            require(p-.475*I[-1]);require(radius_max*I[-1]-p)
            require(B**2*p-a);require(B**2*p+a)
        sign=[np.sign(float(c[i][j]+c[i][j+1])) for i in (0,1)]
        if 0 in sign:raise ValueError('An entire mirror carrier span is zero')
        # Keep K nonpositive before both physical turns have become negative.
        # A span with two negative turns may pay positive curvature.
        allow_pos=sign==[-1,-1]
        if not allow_pos:
            for a in A:require(a)
        for i in (0,1):
            v0,v1=map(float,b[i][j:j+2]);d=len(P)
            pb=np.zeros((d+1,n+1));pb[:d]+=P*np.arange(d,0,-1)[:,None]*v0/d;pb[1:]+=P*np.arange(1,d+1)[:,None]*v1/d
            v0,v1=map(float,c[1-i][j:j+2])
            AC=np.stack((v0*I[j],(v0*I[j+1]+v1*I[j])/2,v1*I[j+1]))
            for left,right in zip(B*pb,elevate(AC,d),strict=True):
                require(left+right);require(left-right)
    for j,k,s,mid,T,whole,wide,f0,ff in geom:
        t=(k+.5)/(1<<depth);P,V,A=[evaluate(m,t) for m in base[j]]
        st=frame.state(ar(1),ar(0),ar(0),T,mid,f0);D,N=st[4],st[3]
        to=lambda a:np.array([float(x.mid()) for x in a])
        delta=to(D);dn=to([y-x for x,y in zip(*N,strict=True)]);dt=to(st[2])
        signs=[np.sign(float(c[i][j]+c[i][j+1])) for i in (0,1)]
        db.append((P,V,A,delta,dn,dt,signs==[-1,-1]))
        require(np.pi/2*P-(np.linalg.norm(delta)+.002)*I[-1])
    last=base[-1]
    E=np.stack((last[0][-1],last[1][-1],I[0],I[n-1]))
    rhs=np.array([float(F(ref['p1'])),float(F(ref['v1'])),float(F(ref['a'][0])),float(F(ref['a'][-1]))])-E[:,-1]
    return np.asarray(rows),np.asarray(vals),E[:,:-1],rhs,db

def matrices(db,B):
    records=[]
    for P,V,A,delta,dn,dt,pos in db:
        # Columns are multiplied by p. In a positive chamber both the signed
        # and the unconditional bound must hold.
        second=np.outer(dt,P)-np.outer(delta,V)
        cols=[np.einsum('d,k->dk',dn,(P+A/B**2)/2)]
        if pos:cols.append(np.outer(dn,P)-np.outer(delta,(B*P-A/B)/2))
        records.append((P,V,A,[np.stack((first,second),axis=1) for first in cols],pos))
    return records


def active_checks(records,a,B):
    z=np.r_[a,1.];allrows=[]
    for i,(P,V,A,cols,pos) in enumerate(records):
        p,v,c=P@z,V@z,A@z
        q=B*p*p+p*c/B
        for j,M in enumerate(cols):
            u,d,vh=np.linalg.svd(M@z,full_matrices=False)
            lin=np.einsum('i,ijk,j->k',u[:,0],M,vh[0],optimize=True)
            allrows.append((float(d[0]-np.pi*q/4),i,j,lin))
        if pos:
            b=(B*p-c/B)/2;value=np.hypot(v,b)
            winding=max(1,2*round((value-1)/2)+1)
            signed=value-winding;sg=1 if signed>=0 else -1
            ln=sg*((v*V+b*(B*P-A/B)/2)/value)
            ln[-1]-=sg*winding
            ln-=(B*P+A/B)/2
            allrows.append((float(ln@z),i,'winding',ln))
    return allrows


def solve_profile(archive,geom,kr,B,opt):
    knots,b,c,w,ref=kr;n=len(knots)
    R,h,E,rhs,database=full_rows(archive,geom,knots,b,c,w,ref,opt['work_depth'],B,opt['maximum_radius'])
    records=matrices(database,B);ext=3
    # Variables are the new a nodes, common violation, maximum |a|, and largest adjacent jump.
    data=np.c_[R,np.zeros((len(R),ext))];bounds=h.tolist()
    extra=[];I=np.eye(n)
    for u in I:
        for v in (u,-u):extra.append(np.r_[v,0.,-1.,0.]);bounds.append(0.)
    for u in np.diff(I,axis=0):
        for v in (u,-u):extra.append(np.r_[v,0.,0.,-1.]);bounds.append(0.)
    data=np.vstack((data,extra));rhs0=np.asarray(bounds);eq=np.c_[E,np.zeros((4,ext))]
    box=[(-opt['amplitude_limit'],opt['amplitude_limit'])]*n+[(0.,None)]*ext
    obj=np.r_[np.zeros(n),1.,.00005,.00010]
    first=linprog(obj,A_ub=data,b_ub=rhs0,A_eq=eq,b_eq=rhs,bounds=box,method='highs')
    if not first.success:return None,dict(status='new_radius_linear_chamber_failed',solver=first.message,repeat_mirror_solves=0)
    a=first.x[:n];history=[];best=a.copy();best_score=np.inf
    for trust in opt['acceleration_trust']:
        old=a.copy();state=np.r_[old,1.];A0=np.stack([r[2] for r in records]);bound_acc=A0@state
        def append(oldrows,oldrhs,row):
            oldrows.append(row[:-1]);oldrhs.append(-row[-1])
        core=[];fixed=[]
        for j,q in enumerate(A0):
            for sign in (-1,1):
                diff=sign*q.copy();diff[-1]-=sign*bound_acc[j]+trust
                append(core,fixed,diff)
        hard=np.c_[np.asarray(core),np.zeros((len(core),ext))]
        cut=[];right=[];a_cand=old.copy();log=[]
        for cycle in range(opt['separation_rounds']):
            candidates=active_checks(records,a_cand,B)
            bad=max(item[0] for item in candidates)
            # Record each chamber's worst values even when they are already negative.
            top=sorted(candidates,key=lambda x:-x[0])[:opt['directions_per_round']]
            log.append(dict(round=cycle,worst=bad,physical_index=top[0][1],row=top[0][2]))
            for violation,i,kind,linear in top:
                P,V,A,_,_=records[i];p=P@state;c=A@state
                if kind=='winding':
                    cut.append(np.r_[linear[:-1],-1.,0.,0.]);right.append(-linear[-1]);continue
                # q_- replaces the positive second-order square by zero. On the
                # trust box y^2 <= trust*|y|, so both signs give a linear restriction.
                target=(2*B*p+c/B)*P+(p/B)*A
                target[-1]-=B*p*p+p*c/B
                for sg in (-1,1):
                    q=linear-np.pi*target/4+sg*(np.pi/4)*trust*A/(4*B**3)
                    q[-1]-=sg*(np.pi/4)*trust*c/(4*B**3)
                    cut.append(np.r_[q[:-1],-1.,0.,0.]);right.append(-q[-1])
            lp=linprog(obj,A_ub=np.vstack((data,hard,cut)),b_ub=np.r_[rhs0,fixed,right],A_eq=eq,b_eq=rhs,bounds=box,method='highs')
            if not lp.success:
                log[-1]['failure']=lp.message;break
            a_cand=lp.x[:n]
        options=[]
        for alpha in (1.,.75,.5,.25,0.):
            work=old+alpha*(a_cand-old)
            bad=max(row[0] for row in active_checks(records,work,B))
            options.append((bad,alpha,work))
        score,take,a=min(options,key=lambda row:row[0])
        if score<best_score:best_score=score;best=a.copy()
        history.append(dict(trust=trust,accepted_fraction=take,separations=log,
            actual_maximum_sampled_defect=score,amplitude=float(np.max(abs(a)))))
        if score< -opt['target_margin']:break
    return best,dict(status='new_radius_working_candidate',history=history,max_violation=best_score,
        radius_variables=n,real_frame_stations=len(records),fixed_mirror_turns=True,repeat_mirror_solves=0)

def exact_radius_fields(ref,knots,c,w,depth):
    a=list(map(F,ref['a']));p,v=F(ref['p0']),F(ref['v0'])
    for j,h in enumerate(np.diff(np.asarray(knots,dtype=object))):
        acc=poly.product(poly.product(w[j:j+2],c[0][j:j+2]),poly.product(c[1][j:j+2],a[j:j+2]))
        V=poly.integral(acc,v,h);P=poly.integral(V,p,h);p,v=P[-1],V[-1]
        for group in zip(*[poly.parts(x,depth) for x in (P,V,acc)],strict=True):
            yield tuple(ar(poly.split(q)[0][-1]) for q in group),tuple(frame.bounds(q) for q in group)
    if p!=F(ref['p1']) or v!=F(ref['v1']):raise ArithmeticError('The two exact radius endpoint moments changed')


def old_witness(geom,params,depth,index,B):
    knots,b,c,w,ref=params
    for g,(point,_) in zip(geom,exact_radius_fields(ref,knots,c,w,depth),strict=True):
        j,k,s,mid,theta,_,_,f,_=g
        if [j,k]!=index:continue
        p,v,acc=point;st=frame.state(p,v,acc,theta,mid,f)
        _,K,R,N,D,_=st;sg=1 if f>0 else -1 if f<0 else 0
        h=sg*(B+K/B)/2;d=(B-K/B)/2;delta=[y-x for x,y in zip(*N,strict=True)]
        return dict(s=str(s),p=str(p),v=str(v),p_second=str(acc),K=str(K),f0=str(f),normal_sign=sg,
            delta_world=list(map(str,D)),delta_normal=list(map(str,delta)),tangent_residual=list(map(str,R)),
            first_column=list(map(str,[n+h*x for n,x in zip(delta,D,strict=True)])),d=str(d),
            defect_lower=str(frame.paired_defect(st,B)))
    raise ValueError('Missing the unique directed witness from the previous result')


def operator_upper(A,C):
    a=frame.norm(A)**2;c=frame.norm(C)**2;z=frame.dot(A,C)
    return (((a+c+frame.norm([a-c,2*z]))/2).upper()).sqrt().upper()


def verify(geom,params,ref,depth,B):
    knots,b,c,w,_=params
    worst={};forbidden=None;failed_sign=False
    def record(key,q,j,k):
        lo=q.lower()
        if key not in worst or lo<worst[key][0]:worst[key]=(lo,j,k)
    for g,(point,box) in zip(geom,exact_radius_fields(ref,knots,c,w,depth),strict=True):
        j,k,s,mid,T,Q,H,f0,fbox=g
        pos=all(c[i][j]+c[i][j+1]<0 for i in (0,1))
        p,v,acc=box
        if not p>0:raise ValueError('New radius interval crosses zero')
        lo,hi=acc.lower(),acc.upper()
        # The sign is checked exactly below on the original rational coefficient endpoints;
        # an interval ending at zero can otherwise have a negligible outward sign overlap.
        a=list(map(F,ref['a'][j:j+2]));prod=c[0][j]+c[0][j+1];prod*=c[1][j]+c[1][j+1]
        sign=-1 if pos else 1
        if not pos and any(prod*aa<0 for aa in a):failed_sign=True
        st=frame.state(p,v,acc,H,Q,fbox);_,K,R,N,delta,_=st
        d=(B-K/B)/2;l=arb.pi()*p/2
        record('gauss',B**2-abs(K),j,k);record('quarter_chord',l-frame.norm(delta),j,k)
        record('scalar_frame',l*d-frame.norm(R),j,k)
        dn=[y-x for x,y in zip(*N,strict=True)]
        if d>0:
            first=[x/B for x in dn];second=[x/d for x in R]
            record('unconditional_joint_frame',l-operator_upper(first,second),j,k)
            # The uniform lower support uses the worst possible two endpoint projections,
            # both zero. Passing is sufficient for all projected necessary rows.
            G=B*l
            lower=(1-1/G) if G>2 else G/4 if G<2 else ar(0.5)-abs(G-2)
            record('all_direction_sufficient_margin',d*l*lower-frame.norm(R),j,k)
            if pos and not K<=0:
                # Both physical meridian curvatures are negative in the open chamber.
                h=-(B+K/B)/2
                A=[(n+h*x)/d for n,x in zip(dn,delta,strict=True)]
                record('positive_joint_frame',l-operator_upper(A,second),j,k)
                omega=frame.norm([v,(B*p-acc/B)/2]);odd=max(1,2*round((float(omega.mid())-1)/2)+1)
                record('positive_spin',p*d-abs(omega-odd),j,k)
        else:record('unconditional_joint_frame',-ar(100),j,k)
        chk=frame.paired_defect(frame.state(*point,T,mid,f0),B)
        if chk is not None and chk>0 and (forbidden is None or chk>forbidden[0]):forbidden=(chk,j,k)
    serialize=lambda row:dict(bound=str(row[0]),value=float(row[0]),span=row[1],subcell=row[2])
    keys=['gauss','quarter_chord','scalar_frame','unconditional_joint_frame','positive_joint_frame','positive_spin']
    return dict(whole_curvature_chambers=not failed_sign,
        all_joint_spin_and_chord_margins_positive=not failed_sign and all(key in worst and worst[key][0]>0 for key in keys),
        all_projected_rows_paid_by_uniform_lower=worst.get('all_direction_sufficient_margin',(ar(-1),))[0]>0,
        whole_bounds={k:serialize(v) for k,v in worst.items()},
        positive_physical_exclusion=None if forbidden is None else serialize(forbidden))

def rationalize(knots,b,c,w,ref,trial,B):
    n=len(knots);B=F(str(B));a=[poly.fraction(v) for v in trial]
    old=list(map(F,ref['a']));a[0],a[-1]=old[0],old[-1]
    for j in range(n-1):
        aa,bb=[c[i][j]+c[i][j+1] for i in (0,1)]
        if aa<0 and bb<0:continue
        for k in (j,j+1):
            if aa*bb*a[k]<0:
                if k in (0,n-1) or abs(a[k])>F(1,100000):raise ValueError('The proposed curvature chamber is inconsistent')
                a[k]=F(0)
    def evaluate(aa,check=False):
        p=F(ref['p0']);v=F(ref['v0']);margin=None;fmargin=None;floor=p
        for j,hh in enumerate(np.diff(np.asarray(knots,dtype=object))):
            C=poly.product(poly.product(w[j:j+2],c[0][j:j+2]),poly.product(c[1][j:j+2],aa[j:j+2]))
            V=poly.integral(C,v,hh);P=poly.integral(V,p,hh);p,v=P[-1],V[-1]
            if check:
                floor=min(floor,*P)
                for i in (0,1):
                    pb=poly.product(P,b[i][j:j+2]);ac=poly.product(aa[j:j+2],c[1-i][j:j+2])
                    ac=poly.product(ac,[F(1)]*(len(pb)-len(ac)+1))
                    delta=min(B*x-abs(y) for x,y in zip(pb,ac,strict=True))
                    mu=B-max(map(abs,poly.product(poly.product(w[j:j+2],c[i][j:j+2]),b[i][j:j+2])))
                    margin=delta if margin is None else min(margin,delta)
                    fmargin=mu if fmargin is None else min(fmargin,mu)
        return p,v,margin,fmargin,floor
    p,v,*_=evaluate(a);pt=F(ref['p1']);vt=F(ref['v1'])
    # Pick two pivots away from any zero/sign transition. Both applied corrections are rational.
    ids=[i for i in range(1,n-1) if abs(a[i])>F(1,1000)]
    if len(ids)<2:raise ValueError('The two exact endpoint moment pivots are unavailable')
    # Factor the exact endpoint sensitivity without repeating the entire radius for each probe.
    weights=[]
    for i in ids:
        mo=F(0);vv=F(0)
        for j,local in ((i-1,[F(0),F(1)]),(i,[F(1),F(0)])):
            h=knots[j+1]-knots[j]
            C=poly.product(poly.product(w[j:j+2],c[0][j:j+2]),poly.product(c[1][j:j+2],local))
            V=poly.integral(C,F(0),h);P=poly.integral(V,F(0),h)
            vv+=V[-1];mo+=P[-1]+(knots[-1]-knots[j+1])*V[-1]
        weights.append((mo,vv))
    pi,pk=max(((i,k) for i in range(len(ids)) for k in range(i)),key=lambda ik:abs(weights[ik[0]][0]*weights[ik[1]][1]-weights[ik[1]][0]*weights[ik[0]][1]))
    x,y=weights[pi];u,wv=weights[pk];det=x*wv-u*y
    if not det:raise ValueError('Dependent exact endpoint moments')
    fix=[((pt-p)*wv-u*(vt-v))/det,(x*(vt-v)-y*(pt-p))/det]
    for idx,q in zip((ids[pi],ids[pk]),fix,strict=True):a[idx]+=q
    p,v,em,fm,lo=evaluate(a,True)
    if p!=pt or v!=vt or a[0]!=old[0] or a[-1]!=old[-1]:raise ArithmeticError('Exact p, slope or end curvature trace lost')
    out={**ref,'a':list(map(str,a))}
    return out,dict(exact_ends=True,pivots=[ids[pi],ids[pk]],adjustments=list(map(str,fix)),
        circumferential_shape_margin=str(em),meridian_shape_margin=str(fm),radius_floor=str(lo),
        both_shape_rows_strict=bool(em>0 and fm>0 and lo>0))
