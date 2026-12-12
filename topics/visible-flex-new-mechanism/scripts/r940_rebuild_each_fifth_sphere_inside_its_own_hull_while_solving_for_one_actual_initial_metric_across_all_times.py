"""Release a common actual initial metric with time-dependent convex combinations of real material points."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix, hstack, vstack

import r940_fit_shared_interior_and_exterior_cylinder_fields_to_the_retained_fifth_sphere_without_freezing_the_solid_waist as fields

old,boxes,sec,mid=fields.old,fields.boxes,fields.sec,fields.mid
keys=old.keys


def score(rows):
    g,f,o,h,z=[max(x[k] for x in rows) for k in keys[:5]]
    return 3*max(f,o,h)+.8*(f+o+h)+1.3*g+3*max(z,0.)


def restore(world,first,middle,axis,affine,nonlinear,initial,last,saved,report,merit):
    parent,_=fields.restore(world,first,middle,axis,affine,nonlinear,initial,last,saved,merit)
    doc=json.loads(Path(report).read_text())
    finished=[v for v in doc['independent'] if v['rows'] and v['rows'][0]['t']==0 and v['rows'][-1]['t']==1]
    if len(finished)!=6:raise ArithmeticError('all six completed independent physical gains are required')
    win=min(finished,key=lambda v:score(v['rows']));gain=win['gain']
    co=np.array(doc['controls']);ts=np.array(doc['knots']);hard={}
    rim=np.c_[np.zeros(151),np.arange(151)/151]
    def original(t,q):
        if t not in hard:hard[t]=fields.dictionary(mid.perimeter(parent(t,rim)))
        return fields.apply(parent(t,q),hard[t],gain*boxes.interpolate(t,ts,co))
    return original,win


def design(orig,history,grid):
    rim=np.c_[np.zeros(433),np.arange(433)/433];P,N,H,*_=mid.perimeter(orig(0.,rim))
    edge=np.roll(P,-1,axis=0)-P
    outer=edge[:,::-1]*np.array([1.,-1.])/np.linalg.norm(edge,axis=1)[:,None]
    if np.max(np.sum((P.mean(axis=0)-P)*outer,axis=1))>0:outer=-outer
    def clearance(x):
        # Inside the chord polygon or outside a genuine supporting tangent line.
        inward=np.min(np.sum((P-x[:2])*outer,axis=1))
        outside=np.max(np.sum((x[:2]-P)*N,axis=1))
        return np.hypot(max(0.,inward,outside),max(0.,abs(x[2])-H))
    peaks=[max(history,key=lambda a:a[k]) for k in keys]
    labels=[p for a in peaks for p in old.labels(a)]
    for a in sorted(history,key=lambda row:-row['gram'])[:10]:labels.append(a['material_feet'][0])
    gridq=sec.canonical(grid(22,55,.211,labels))
    seed=sec.canonical(np.r_[np.asarray(labels),gridq[::max(1,len(gridq)//28)]])
    offsets=[(0.,0.),(.032,.009),(-.032,-.009),(.013,-.027),(-.013,.027)]
    centers=sec.canonical(np.vstack([np.c_[np.clip(seed[:,0]+dy,.0,.999999),np.mod(seed[:,1]+du,1.)] for dy,du in offsets]))
    centers=sec.canonical(np.r_[centers[np.linspace(0,len(centers)-1,min(len(centers),92),dtype=int)],np.asarray(labels)])
    xyz=orig(0.,centers)[:,0];sample=orig(0.,gridq)[:,0]
    full=np.r_[sample,sample*np.array([1.,1.,-1.])]
    physical=[];widths=[];targets=[];signs=[]
    for j,x in enumerate(xyz):
        clear=clearance(x);w=min(.53,.83*clear)
        if w<.025:continue
        delta=full-x;rr=np.linalg.norm(delta,axis=1)
        for direction in np.r_[np.eye(3),-np.eye(3)]:
            # The six actual endpoint labels follow each individual section.
            # A favorably aligned chord on the local physical scale avoids
            # manufacturing a huge translation from a narrow support.
            ids=np.flatnonzero((rr>.32*w)&(rr<1.6*w))
            if not len(ids):continue
            i=ids[np.argmax((delta[ids]@direction)/(w+.45*rr[ids]))]
            if delta[i]@direction<.12*w:continue
            physical.append(x);widths.append(w);targets.append(gridq[i%len(sample)])
            signs.append(-1. if i>=len(sample) else 1.)
    if not widths:raise ArithmeticError('no actual convex chord can move the caps')
    return np.array(physical),np.array(widths),np.array(targets),np.array(signs),labels


def weights(initial,center,width,tilt=None):
    X=initial[:,None,:,:];d=(X[:,:,0]-center)/width[None,:,None]
    V=X[:,:,1:3]/width[None,:,None,None]
    Q=np.sum(d*d,axis=2);p=np.maximum(0.,1.-Q)
    J=2*np.einsum('pka,pksa->pks',d,V)
    D2=2*np.einsum('pka,pksa->pks',d,X[:,:,3:]/width[None,:,None,None])
    for i,(a,b) in enumerate(((0,0),(0,1),(1,1))):D2[:,:,i]+=2*np.sum(V[:,:,a]*V[:,:,b],axis=2)
    W=np.empty((len(initial),len(center),6));W[:,:,0]=p**4
    W[:,:,1:3]=-4*p[:,:,None]**3*J
    W[:,:,3:]=-4*p[:,:,None]**3*D2
    for i,(a,b) in enumerate(((0,0),(0,1),(1,1)),3):W[:,:,i]+=12*p*p*J[:,:,a]*J[:,:,b]
    if tilt is not None:
        tilted=np.any(tilt!=0.,axis=1)
        factor=np.where(tilted[None,:],.5*(1.+np.einsum('pka,ka->pk',d,tilt)),1.)
        first=.5*np.einsum('pksa,ka->pks',V,tilt)
        second=.5*np.einsum('pksa,ka->pks',X[:,:,3:]/width[None,:,None,None],tilt)
        polarized=W*factor[:,:,None]
        polarized[:,:,1:3]+=W[:,:,0,None]*first
        polarized[:,:,3:]+=W[:,:,0,None]*second
        for j,(a,b) in enumerate(((0,0),(0,1),(1,1)),3):
            polarized[:,:,j]+=W[:,:,a+1]*first[:,:,b]+W[:,:,b+1]*first[:,:,a]
        return polarized
    return W


def columns(z,W,target):
    # Only used on the selected rows. Output is points by controls by six jets by XYZ.
    d=target[None,:,:]-z[:,None,0,:]
    D=W[:,:,:,None]*d[:,:,None,:]
    D[:,:,1:]-=W[:,:,0,None,None]*z[:,None,1:]
    for j,(i,k) in enumerate(((1,1),(1,2),(2,2)),3):
        D[:,:,j]-=W[:,:,i,None]*z[:,None,k]+W[:,:,k,None]*z[:,None,i]
    return D


def apply(z,W,target,c):
    result=z.copy();active=np.flatnonzero(c!=0.)
    if not len(active):return result
    W=W[:,active];target=target[active];c=c[active]
    for i in range(0,len(z),64):
        ix=slice(i,i+64);result[ix]+=np.einsum('k,pkjd->pjd',c,columns(z[ix],W[ix],target))
    return result


def temporal(t,knots):
    i=np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2)
    f=(t-knots[i])/(knots[i+1]-knots[i]);a=np.zeros(len(knots));a[i:i+2]=[1-f,f]
    return a


def section_rows(z,ref,W,tar,tar0,aux,hard,r,clock,stage,budget_target=None,separate_feet=False,physical_columns=None):
    T=z[:,1:3];T0=ref[:,1:3];normal=aux['N'];dual=np.linalg.solve(T@T.swapaxes(1,2),T)
    def bound_columns(i):
        return physical_columns(i) if physical_columns is not None else columns(z[i],W[i],tar)
    rows=[];e=[];kind=[]
    def add(J,val,tag,J0=None):
        c=J[:,None,:]*clock[None,:,None]
        if J0 is not None:c[:,0]+=J0
        rows.append(csr_matrix(c.reshape(len(c),-1)));e.extend(val);kind.extend([tag]*len(c))
    def eig(T,B):
        L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
        l,V=np.linalg.eigh(L@B@L.swapaxes(1,2));return l,L.swapaxes(1,2)@V
    def choose(x):return old.top(x,27)
    def dots(i,D,U,coeff):
        v=np.einsum('pi,pid->pd',coeff,U[i])
        return 2*np.einsum('pi,pkid,pd->pk',coeff,D[:,:,1:3],v)
    l,V=eig(T0,T@T.swapaxes(1,2))
    if stage!=0:
        for k,sg in ((0,-1),(1,1)):
            val=sg*(l[:,k]-1);i=choose(val);b=V[i,:,k]
            dt=bound_columns(i);d0=np.zeros_like(dt) if physical_columns is not None else columns(ref[i],W[i],tar0)
            if budget_target is None:
                add(sg*dots(i,dt,T,b),val[i],0,-sg*l[i,k,None]*dots(i,d0,T0,b))
            else:
                cap,eps=budget_target
                # Jensen with the certified local sum of the actual cutoffs.
                # At zero cutoff the entire one-jet vanishes exactly.
                relative=1.+sg*eps
                dnow=sg*dots(i,dt,T,b);dstart=-sg*relative*dots(i,d0,T0,b)
                positive=dt if sg==1 else d0
                vectors=np.einsum('pi,pkid->pkd',b,positive[:,:,1:3]);chi=W[i,:,0]
                sq=np.einsum('pkd,pkd->pk',vectors,vectors)
                price=np.divide(sq,chi,out=np.zeros_like(sq),where=chi>0)
                if sg==1:dnow+=cap*price
                else:dstart+=relative*cap*price
                add(dnow,val[i],0,dstart)
    B=np.einsum('pid,pd->pi',z[:,3:],normal)[:,[0,1,1,2]].reshape(-1,2,2)
    l,V=eig(T,B)
    for k,sg in ((0,-1),(1,1)):
        val=sg*r*l[:,k];i=choose(val);v=V[i,:,k];v2=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
        D=bound_columns(i);original=np.einsum('pj,pjd->pd',v2,z[i,3:])
        tang=np.einsum('pid,pd->pi',dual[i],original)
        ds=np.einsum('pj,pkjd,pd->pk',v2,D[:,:,3:],normal[i])-np.einsum('pj,pkjd,pd->pk',tang,D[:,:,1:3],normal[i])
        add(sg*r*(ds-l[i,k,None]*dots(i,D,T,v)),val[i],1)
    def feet(i,y,n,role,j=None,parity=None):
        d=y-z[i,0];s=np.sum(d*d,axis=1);keep=s>1.e-10
        i=i[keep];d=d[keep];s=s[keep];n=n[keep]
        if not len(i):return
        D=bound_columns(i);change=-D[:,:,0]
        if j is not None:
            j=j[keep];change+=bound_columns(j)[:,:,0]*parity[keep,None,:]
        dot=np.sum(d*n,axis=1);val=2*r*dot/s
        der=np.einsum('pkd,pd->pk',change,n)
        if role!='waist':
            a=np.einsum('pid,pd->pi',dual[i],d)
            der-=np.einsum('pj,pkjd,pd->pk',a,D[:,:,1:3],n)
        der=2*r*(der/s[:,None]-2*(dot/s**2)[:,None]*np.einsum('pkd,pd->pk',change,d))
        add(np.sign(val[:,None])*der,abs(val),2 if separate_feet and role=="ordinary" else 3 if separate_feet else 1)
    i=old.top(aux['dscore'],55);raw=aux['endpoint'][i];j=raw%len(z)
    p=np.ones((len(i),3));p[raw>=len(z),2]=-1
    feet(i,z[j,0]*p,normal[i],'ordinary',j,p)
    groups=old.cylinder_feet(z[:,0],normal,hard,r)
    for role in ('cap','waist'):
        f=[g for g in groups if g[0]==role]
        i,y,n,vals=(np.concatenate([g[k] for g in f]) for k in range(1,5))
        k=old.top(abs(vals),48);ii=i[k]
        feet(ii,y[k],normal[ii] if role=='cap' else n[k],role)
    return vstack(rows),np.array(e),np.array(kind)



def finite_exchange(z,ref,weights,targets,target0,time_weight,coeff,budget,eps):
    ct=time_weight@coeff;c0=coeff[0]
    def bounds(x,tar,co):
        T=x[:,1:3];G=T@T.swapaxes(1,2);i=np.flatnonzero(co>0.)
        if not len(i):return G,G
        blocks=[];cost=[]
        for p in range(0,len(x),96):
            cut=slice(p,p+96);ww=weights[cut][:,i];d=columns(x[cut],ww,tar[i])[:,:,1:3]
            ad=np.einsum('k,pkia->pia',co[i],d);tt=T[cut];lin=tt@ad.swapaxes(1,2)+ad@tt.swapaxes(1,2)
            inv=np.divide(1.,ww[:,:,0],out=np.zeros_like(ww[:,:,0]),where=ww[:,:,0]>0.)
            q=np.einsum('k,pk,pkia,pkja->pij',co[i],inv,d,d,optimize=True)
            blocks.append(G[cut]+lin);cost.append(budget*q)
        lo=np.concatenate(blocks);return lo,lo+np.concatenate(cost)
    lt,ut=bounds(z,targets,ct);l0,u0=bounds(ref,target0,c0);T=z[:,1:3];T0=ref[:,1:3]
    L=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)));A=[];vals=[];extrema=[]
    for sg,pen in ((1,ut-(1+eps)*l0),(-1,(1-eps)*u0-lt)):
        eig,V=np.linalg.eigh(L@pen@L.swapaxes(1,2));ix=old.top(eig[:,1],44);v=np.einsum('pji,pj->pi',L[ix],V[ix,:,1])
        def data(x,tar):
            D=columns(x[ix],weights[ix],tar)[:,:,1:3];U=np.einsum('pi,pia->pa',v,x[ix,1:3]);w=np.einsum('pi,pkia->pka',v,D)
            chi=weights[ix,:,0];q=np.einsum('pka,pka->pk',w,w)
            q=np.divide(q,chi,out=np.zeros_like(q),where=chi>0.)
            return 2*np.einsum('pa,pka->pk',U,w),budget*q,np.sum(U*U,axis=1)
        dt,pt,nt=data(z,targets);d0,p0,n0=data(ref,target0);relative=1+sg*eps
        jt=sg*dt+(pt if sg==1 else 0.);j0=-sg*relative*d0+(relative*p0 if sg==-1 else 0.)
        rows=jt[:,None,:]*time_weight[None,:,None];rows[:,0]+=j0
        A.append(csr_matrix(rows.reshape(len(ix),-1)));vals.extend(sg*(nt-n0));extrema.append(float(np.max(eig[:,1])))
    return (vstack(A),np.array(vals),np.zeros(len(vals),dtype=int)),extrema

def solve(banks,n,knots,budget=None,limit=None,signed_later=False,separate_feet=False):
    A=vstack([a for a,b,k in banks]).tocsr();e=np.concatenate([b for a,b,k in banks]);k=np.concatenate([k for a,b,k in banks])
    limit=.85 if limit is None else limit
    if budget is None:budget=csr_matrix(np.kron(np.eye(len(knots)),np.ones((1,n))))
    count=n*len(knots)
    bounds=[(0.,.22)]*count
    if signed_later:
        # Only the initial body needs the old convex hull to bound its diameter.
        # The overlap budget measures the sum of both polarities at every knot.
        A=hstack((A,-A),format='csr')
        budget=hstack((budget,budget),format='csr')
        bounds.extend([(0.,0.)]*n+[(0.,.22)]*(count-n))
    penalties = [3.4, 4., 6., 2.] if separate_feet else [3.4, 6.]
    levels = np.array([.50, .967, .967, .967] if separate_feet else [.50, .967])
    slack = [-csr_matrix((k == tag)[:, None], dtype=float) for tag in range(len(penalties))]
    full = hstack([A, *slack])
    B = vstack((full, hstack((budget, csr_matrix((budget.shape[0], len(slack))))))).tocsr()
    rhs = np.r_[levels[k.astype(int)]-e, np.full(budget.shape[0], limit)]
    cost = np.r_[np.full(len(bounds), 1.5e-5), penalties]
    ans = linprog(cost, A_ub=B, b_ub=rhs, bounds=bounds+[(0,None)]*len(slack), method='highs')
    if not ans.success:raise ArithmeticError(ans.message)
    controls=ans.x[:count]
    if signed_later:controls=controls-ans.x[count:2*count]
    return controls.reshape(len(knots),n)


def run(world,first,middle,axis,affine,nonlinear,initial,last,saved,report,grid,contact,r,folder,merit):
    orig,win=restore(world,first,middle,axis,affine,nonlinear,initial,last,saved,report,merit)
    return fit_sections(orig,win,grid,contact,r,folder)


def ordinary_directions(orig, history, grid, material):
    """Put actual chord gradients at both ordered feet of the largest retained contacts."""
    base = material.design(orig, history, grid, sys.modules[__name__])
    centers, widths, target, signs, labels = base
    ids = np.unique(np.linspace(0, len(widths)-1, min(170, len(widths)), dtype=int))
    records = [(centers[i], widths[i], target[i], signs[i]) for i in ids]
    chosen = sorted(history, key=lambda row: -row['ordinary'])
    # Keep distinct constraint addresses and a few temporal representatives.
    cases = []
    seen = set()
    for row in chosen:
        p, q, reflected = row['material_feet'][2:5]
        key = (*np.round(p, 4), *np.round(q, 4), reflected, int(row['t'] * 6))
        if key not in seen:
            seen.add(key)
            cases.append(row)
        if len(cases) == 14:
            break
    pool = sec.canonical(grid(25, 67, .351, labels))
    clouds = {}
    for row in cases:
        p, q, reflected = row['material_feet'][2:5]
        ti = row['t']
        if ti not in clouds:
            xyz = orig(ti, pool)[:, 0]
            clouds[ti] = np.concatenate((xyz, xyz * [1., 1., -1.]))
        pool_xyz = clouds[ti]
        pair = np.asarray([p, q])
        Z = orig(ti, pair)
        parity = np.array([1., 1., -1. if reflected else 1.])
        chord = Z[1, 0] * parity - Z[0, 0]
        normal = np.cross(Z[0, 1], Z[0, 2])
        normal /= np.linalg.norm(normal)
        d2 = chord @ chord
        if d2 <= 1.e-10:
            continue
        # Exact gradient with respect to the displaced second endpoint.
        direction = normal - 2 * chord * ((normal @ chord)/d2)
        print('ATTAINED ORDERED ORDINARY CONTACT', ti, row['ordinary'], p, q,
              reflected, 'squared chord', d2, flush=True)
        for foot, x, aims in [(p, Z[0, 0], [direction, normal]), (q, Z[1, 0], [direction*parity])]:
            y, u = foot
            if not 0. < y < 1.:
                continue
            radial = min(.14, .91*y, .91*(1-y))
            angular = .105
            for dy, du in ((0., 0.), (.40, 0.), (-.40, 0.), (0., .40), (0., -.40)):
                cy, cu = y + radial*dy, (u + angular*du) % 1.
                ry = min(radial, .95*cy, .95*(1-cy))
                if ry < 1.e-6:
                    continue
                dx = pool_xyz-x
                lengths = np.linalg.norm(dx, axis=1)
                local = min(.24, max(.035, 1.5*ry))
                near = np.flatnonzero((lengths > .11*local) & (lengths < 1.9*local))
                if not len(near):
                    continue
                for axis in aims:
                    projection = (dx[near] @ axis) / (.30*local + lengths[near])
                    for j in (near[np.argmin(projection)], near[np.argmax(projection)]):
                        records.append(([cy, cu, angular], ry, pool[j % len(pool)],
                                        -1. if j >= len(pool) else 1.))
    # Repeated hot pairs need one actuator, including its literal target sign.
    unique = {}
    for center, width, q, sign in records:
        unique[(*center, width, *q, sign)] = (center, width, q, sign)
    return (*[np.asarray(v) for v in zip(*unique.values())], labels)


def fit_sections(orig,win,grid,contact,r,folder,spatial=None,polar=None,material=None,signed_later=False,separate_feet=False):
    if signed_later and (material is None or spatial is None or polar is None):
        raise ValueError('signed later chords require the material cover and the complete paired-frame oracle')
    if separate_feet:
        center,width,targetq,signs,labels=ordinary_directions(orig,win['rows'],grid,material)
    elif material is None:
        center,width,targetq,signs,labels=design(orig,win['rows'],grid)
    else:
        center,width,targetq,signs,labels=material.design(orig,win['rows'],grid,sys.modules[__name__])
    tilt=None
    if spatial is not None and material is None:
        center,width,targetq,signs,tilt=spatial.polarized(orig,center,width,targetq,signs,labels)
    n=len(width)
    knots=np.linspace(0,1,8);parity=np.c_[np.ones((n,2)),signs];targets={}
    def real_targets(t):
        if t not in targets:targets[t]=orig(t,targetq)[:,0]*parity
        return targets[t]
    def W(zz):
        # Bound temporary memory independently of the number of true contacts.
        out=np.empty((len(zz),n,6))
        for i in range(0,len(zz),80):out[i:i+80]=weights(zz[i:i+80],center,width,tilt)
        return out
    def docfield(q):
        z=orig(0.,q);return z,W(z) if material is None else material.weights(q,center,width)
    def part(t,q):return orig(t,q)
    rim=np.c_[np.zeros(173),np.arange(173)/173]
    def hard(t):return mid.perimeter(orig(t,rim))
    hot=[max(win['rows'],key=lambda row:row[k]) for k in keys]
    times=np.unique(np.r_[knots,.5*(knots[:-1]+knots[1:]),[row['t'] for row in hot]])
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    path=folder/('common-variable-initial-fifth-sphere-from-convex-combinations-of-real-material-chords.json' if spatial is None else 'new-fifth-sphere-with-spatially-local-joint-convex-chord-budgets.json')
    if polar is not None:
        path=folder/'fully-separated-paired-variable-fifth-sphere-metric-frames.json'
    if material is not None:
        path=folder/'fifth-sphere-true-world-chords-on-the-entire-material-cap-after-the-paired-frame-half-step.json'
    if signed_later:path=folder/'fifth-sphere-signed-later-material-chords-with-a-convex-initial-body.json'
    if separate_feet:path=folder/'fifth-sphere-ordered-two-foot-chords-and-three-independent-geometry-penalties.json'
    doc=dict(ridge_gain=win['gain'],knots=knots.tolist(),centers=center.tolist(),widths=width.tolist(),
             target_material=targetq.tolist(),target_sign=signs.tolist(),exchange=[],independent=[])
    if tilt is not None:doc['weight_linear_axes']=tilt.tolist()
    if material is not None:doc['material_circle_weights']=True
    if signed_later:doc['signed_material_chords_after_initial_time']=True
    probe=sec.canonical(np.asarray(labels));zt=orig(1.,probe);zi,Wprobe=docfield(probe)
    coeff=np.ones(n)/n;end=real_targets(1.);vel=np.array([.62,-.43]);sq=np.array([vel[0]**2,2*np.prod(vel),vel[1]**2])
    def ray(z,h):return z[:,0]+h*np.einsum('i,pid->pd',vel,z[:,1:3])+h*h/2*np.einsum('i,pid->pd',sq,z[:,3:])
    def check(h):
        x=ray(zi,h);y=ray(zt,h);d=(x[:,None,:]-center)/width[None,:,None];w=np.maximum(1-np.sum(d*d,axis=2),0.)**4
        if tilt is not None:w*=np.where(np.any(tilt!=0.,axis=1)[None,:],.5*(1.+np.einsum('pka,ka->pk',d,tilt)),1.)
        return y+np.einsum('k,pk,pkd->pd',coeff,w,end-y[:,None,:])
    if material is None:
        jets=apply(zt,Wprobe,end,coeff);h=8e-6;v=np.einsum('i,pid->pd',vel,jets[:,1:3]);a=np.einsum('i,pid->pd',sq,jets[:,3:])
        err1=float(np.max(abs((check(h)-check(-h))/(2*h)-v)/(1+abs(v))))
        err2=float(np.max(abs((check(h)-2*check(0.)+check(-h))/h**2-a)/(1+abs(a))))
        if max(err1,err2)>1.2e-4:raise ArithmeticError(('actual product six-jet finite difference failed',err1,err2))
    else:
        err1,err2=material.audit(orig,probe,center,width,real_targets,coeff,sys.modules[__name__])
        if err1>3.e-5 or err2>4.e-4:raise ArithmeticError(('material chord six-jet failed',err1,err2))
    doc['world_jet_difference']=[err1,err2]
    if polar is not None:
        doc['unit_circle_oracle_audit']=list(polar.audit())
    rounded=(material.cover(center,width,spatial.SCALE) if material is not None else
             spatial.octant_rows(center,width) if spatial is not None else None)
    budget=spatial.temporal_budget(rounded,knots) if spatial is not None else None
    cap=None if spatial is None else .24
    finite=None if spatial is None or polar is not None else (cap,.50)
    banks=[]
    for turn in range(2):
        q=sec.canonical(grid(16+5*turn,35+10*turn,.263+.419*turn,labels));ref,ws=docfield(q)
        for t in times:
            zz=orig(t,q);hard_t=hard(t);row,aux=old.measured(zz,ref,q,t,part,contact,r,hard_t)
            banks.append(section_rows(zz,ref,ws,real_targets(t),real_targets(0.),aux,hard_t,r,temporal(t,knots),t,finite,separate_feet))
        co=solve(banks,n,knots,budget,limit=None if cap is None else cap-.001,signed_later=signed_later,separate_feet=separate_feet)
        if spatial is not None:
            for phase in range(2):
                prior=co if signed_later else np.maximum(co,0.)
                price=[]
                for t in times[times>0]:
                    h=temporal(t,knots);zz=orig(t,q)
                    if polar is None:
                        addition,mx=finite_exchange(zz,ref,ws,real_targets(t),real_targets(0.),h,prior,cap,.50)
                    else:
                        addition,stats=polar.cut_bank(sys.modules[__name__],zz,ref,ws,real_targets(t),real_targets(0.),h,prior,.50)
                        mx=[entry['violation_upper'] for entry in stats]
                        gap=max(entry['largest_primal_dual_gap'] for entry in stats)
                        if gap>1.e-8:
                            raise ArithmeticError(('incomplete full-circle separation',gap))
                    banks.append(addition);price.append(mx)
                name='complete_two_sided_affine_pencil_exchange' if polar is None else 'complete_paired_speed_window_exchange'
                doc.setdefault(name,[]).append(dict(round=turn,phase=phase,largest=list(np.max(price,axis=0))))
                co=solve(banks,n,knots,budget,limit=cap-.001,signed_later=signed_later,separate_feet=separate_feet)
            if signed_later:
                co[0]=np.maximum(co[0],0.)
                doc['negative_later_coefficients']=int(np.count_nonzero(co[1:]<0))
            else:
                co=np.maximum(co,0.)
        doc['controls']=co.tolist()
        if spatial is None:
            if max(co.sum(axis=1))>.85000001 or co.min()<-1.e-9:raise ArithmeticError('global coefficient budget')
        else:
            value,ok=spatial.certify(rounded,np.abs(co) if signed_later else co,spatial.Fraction(6,25))
            if not ok:raise ArithmeticError(('local all-space convex cover failed',str(value)))
            doc['whole_initial_space_weight_bound']=[value.numerator,value.denominator]
            doc['cover_rows']=len(rounded)
        doc['exchange'].append(dict(points=len(q),max_weight=float(co.sum(axis=1).max())))
        fields.loc.save(path,doc)
        if turn==0:
            fine=sec.canonical(grid(19,43,.563,labels));base,ws=docfield(fine);refnew=apply(base,ws,real_targets(0.),co[0])
            for t in times:
                c=temporal(t,knots)@co
                def actual(s,p):
                    _,w=docfield(p);return apply(orig(s,p),w,real_targets(s),c)
                row,_=old.measured(apply(orig(t,fine),ws,real_targets(t),c),refnew,fine,t,actual,contact,r,hard(t))
                labels.extend(old.labels(row));doc['exchange'][0].setdefault('trial',[]).append(row)
            fields.loc.save(path,doc)
    gains=(0.,.125,.25,.5,.75,1.);doc['independent']=[dict(gain=float(g),rows=[]) for g in gains]
    fine=sec.canonical(grid(29,63,.807,labels));base,ws=docfield(fine)
    refs=[apply(base,ws,real_targets(0.),g*co[0]) for g in gains]
    S=base[:,1:3];L=np.linalg.inv(np.linalg.cholesky(S@S.swapaxes(1,2)))
    for row,refg in zip(doc['independent'],refs):
        T=L@refg[:,1:3];row['actual_initial_metric_change']=float(np.max(abs(np.linalg.eigvalsh(T@T.swapaxes(1,2))-1)))
    for t in np.unique(np.r_[times,.29*times[:-1]+.71*times[1:],.73*times[:-1]+.27*times[1:]]):
        zz=orig(t,fine);c=temporal(t,knots)@co;hard_t=mid.perimeter(orig(t,np.c_[np.zeros(509),np.arange(509)/509]))
        for row,reference in zip(doc['independent'],refs):
            g=row['gain']
            def actual(s,p):
                if s!=t:raise ArithmeticError('unexpected time')
                _,w=docfield(p);return apply(orig(t,p),w,real_targets(t),g*c)
            y=apply(zz,ws,real_targets(t),g*c)
            out,_=old.measured(y,reference,fine,t,actual,contact,r,hard_t);row['rows'].append(out)
        fields.loc.save(path,doc)
    for row in doc['independent']:
        print('WHOLE FIFTH SPHERE WITH ONE JOINTLY MOVED INITIAL METRIC AND INDIVIDUAL REAL HULL CHORDS',
              row['gain'],row['actual_initial_metric_change'], {k:max(v[k] for v in row['rows']) for k in keys},flush=True)
    return doc
