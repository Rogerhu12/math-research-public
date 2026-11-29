"""Exchange exact signed principal-strain supports on both actual R327 linearization grids."""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_array


def value(q):
    e,f,g=np.moveaxis(q,-1,0)
    return abs((e+g)/2)+np.hypot((e-g)/2,f)


def fields(sets,x):
    return [np.stack([q+J@x[ix] for q,(ix,J) in zip(d["q"],d["rows"])]) for d in sets]


def maxray(q0,q1,iterations=29):
    """Exact convex line objective and one-sided slope, with a bisection over the entire [0,1]."""
    changes=[b-a for a,b in zip(q0,q1)]
    def score(t):
        tabs=[a+t*d for a,d in zip(q0,changes)];walls=[value(a) for a in tabs]
        peak=max(float(z.max()) for z in walls);slope=-np.inf
        # Includes roundoff-tied old maxima on both grids. At a repeated eigenvalue
        # use the upper eigenvalue of each signed perturbation in its eigenspace.
        for tab,change,wall in zip(tabs,changes,walls):
            near=wall>=peak-2e-15
            if not np.any(near):continue
            e,f,g=tab[near].T;de,df,dg=change[near].T
            m=(e+g)/2;v=(e-g)/2;w=np.hypot(v,f);dm=(de+dg)/2;dv=(de-dg)/2
            dw=np.where(w>1e-17,(v*dv+f*df)/np.maximum(w,1e-300),np.hypot(dv,df))
            for side in (-1.,1.):
                active=side*m+w>=peak-2e-15
                if np.any(active):slope=max(slope,float(np.max((side*dm+dw)[active])))
        return peak,slope
    p0,d0=score(0.);p1,d1=score(1.)
    if d0>=0:return 0.,p0,d0
    if d1<=0:return 1.,p1,d0
    a,b=0.,1.
    for _ in range(iterations):
        mid=(a+b)/2
        if score(mid)[1]>=0:b=mid
        else:a=mid
    candidates=[(score(t)[0],t) for t in (0.,a,(a+b)/2,b,1.)]
    v,t=min(candidates);return t,v,d0


def search(sets,mode,base,nc,sp,mo,x0,say,rounds=16):
    nd=len(x0);n=nd if mode=="joint" else nc;ch=2*mo+1
    bands=np.r_[np.arange(mo+1),np.arange(1,mo+1)]
    scales=np.r_[np.tile(.00016/(1+bands/6),sp-1),np.full(nd-nc,1.25)][:n]
    cuts={};meta=[];rhs=[];row_v=[];col_v=[];entries=[]
    def add(gi,ir,iu,side,angle):
        co,si=np.cos(angle),np.sin(angle);w=side*np.array([co*co,2*co*si,si*si])
        stamp=(gi,ir,iu,int(side),int(np.rint(co*co*1e8)),int(np.rint(co*si*1e8)))
        if stamp in cuts:return
        d=sets[gi];ix,J=d["rows"][ir];keep=ix<n;ix=ix[keep]
        data=(w@J[iu])[keep]*scales[ix]/base
        sel=abs(data)>0
        j=len(rhs);cuts[stamp]=j
        row_v.extend([j]*(int(sel.sum())+1));col_v.extend(ix[sel].tolist()+[n]);entries.extend(data[sel].tolist()+[-1.])
        rhs.append(-float(w@d["q"][ir,iu])/base)
        meta.append((gi,int(ir),int(iu),int(side),float(angle),float(d["t"][ir]),float(d["u"][iu])))
    def supports(tables,lower,first=False):
        old=len(rhs)
        for gi,q in enumerate(tables):
            e,f,g=np.moveaxis(q,-1,0);mid=(e+g)/2;half=(e-g)/2;delta=np.hypot(half,f);angle=.5*np.arctan2(f,half)
            for side in (1.,-1.):
                wall=side*mid+delta;ang=angle+(0. if side==1 else np.pi/2)
                threshold=max(.55*base if first else .35*base,lower)
                flat=wall.ravel();count=min(len(flat),48);ids=list(np.argpartition(flat,len(flat)-count)[-count:])
                # Add independent radial/angular maxima, so the exchange cannot spend an
                # entire pass on many nearly identical neighbours of one site.
                for a in range(0,wall.shape[0],6 if first else 10):
                    for b in range(0,wall.shape[1],11 if first else 18):
                        box=wall[a:a+(6 if first else 10),b:b+(11 if first else 18)]
                        i,j=np.unravel_index(box.argmax(),box.shape)
                        if box[i,j]>=threshold:ids.append((a+i)*wall.shape[1]+b+j)
                for k in set(ids):
                    i,j=divmod(int(k),wall.shape[1])
                    if wall[i,j]>=threshold:add(gi,i,j,side,ang[i,j])
        return len(rhs)-old
    x=x0.copy();q=fields(sets,x);best=max(float(value(a).max()) for a in q);supports(q,.56*base,True)
    for step in range(rounds):
        mat=coo_array((np.asarray(entries),(np.asarray(row_v,dtype=np.int32),np.asarray(col_v,dtype=np.int32))),shape=(len(rhs),n+1)).tocsr()
        # A zero coefficient direction and objective 1 is an explicit feasible baseline.
        answer=linprog(np.r_[np.zeros(n),1.],A_ub=mat,b_ub=np.asarray(rhs),
                       bounds=[(-1.,1.)]*n+[(0.,1.0000005)],method="highs",
                       options={"dual_feasibility_tolerance":1e-9,"primal_feasibility_tolerance":1e-9})
        if not answer.success:
            say("principal-strain-exchange-lp",mode=mode,step=step,status=int(answer.status),message=answer.message);break
        y=np.zeros(nd);y[:n]=scales*answer.x[:n];pred=fields(sets,y);raw=max(float(value(a).max()) for a in pred)
        alpha,v,slope=maxray(q,pred);oldbest=best
        if v<best:
            x=x+alpha*(y-x);q=fields(sets,x);best=max(float(value(a).max()) for a in q)
        lb=base*answer.x[-1];duals=-np.asarray(answer.ineqlin.marginals)
        important=np.argsort(duals)[-3:][::-1]
        active=[dict(grid=meta[j][0],t=meta[j][5],u=meta[j][6],side=meta[j][3],weight=float(duals[j])) for j in important if duals[j]>1e-12]
        added=supports(pred,lb*(1+2e-7)-1e-13);added+=supports(q,best*(1-2e-6))
        say("principal-strain-exchange",mode=mode,step=step+1,cuts=len(rhs),added=added,lp_lower=lb,raw=raw,old=oldbest,actual_linear=best,ray_alpha=alpha,
            initial_right_derivative=slope,top_duals=active,dual_sum=float(duals.sum()),scales=[float(scales.min()),float(scales.max())])
        if (raw-lb)<=2e-11 or added==0:break
    return x,best
