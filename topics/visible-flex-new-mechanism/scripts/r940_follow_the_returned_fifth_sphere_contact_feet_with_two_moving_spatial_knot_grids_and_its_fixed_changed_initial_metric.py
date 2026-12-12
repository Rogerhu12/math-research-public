"""Continue only the saved physical half-step with two spatial grids tracking its true contacts."""
import json
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import hstack,vstack,eye,csr_matrix

import r940_correct_the_two_sided_curvature_and_hard_waist_contacts_of_the_attained_variable_initial_fifth_sphere as old

local,sec,mid=old.local,old.sec,old.mid
keys=old.keys


def interpolate(t,times,values):
    i=np.clip(np.searchsorted(times,t,side='right')-1,0,len(times)-2);u=(t-times[i])/(times[i+1]-times[i])
    return (1-u)*values[i]+u*values[i+1]


def restore(world,first,middle,axis,affine,nonlinear,initial,last,merit):
    base,_=old.restore(world,first,middle,axis,affine,nonlinear,initial,merit)
    raw=json.loads(Path(last).read_text());ts=np.array(raw['knots']);co=np.array(raw['controls']);box=raw['box']
    rows=next(a['rows'] for a in raw['independent'] if a['gain']==.5 and a['rows'] and a['rows'][-1]['t']==1.)
    prior=next(a['rows'] for a in raw['independent'] if a['gain']==0 and a['rows'] and a['rows'][-1]['t']==1.)
    if any(max(q[k] for q in rows)>=max(q[k] for q in prior) for k in ('gram','focal','ordinary','cylinder')):
        raise ArithmeticError('the intended completed four-way physical improvement is required')
    heights={}
    def actual(t,q):
        if t not in heights:heights[t]=float(base(t,np.zeros((1,2)))[0,0,2])
        return local.world(t,q,base,.5*interpolate(t,ts,co),box,heights[t])
    return actual,rows,box


def local_box(x,H,broad,ratio):
    dx,dy=(max(.065,ratio*v) for v in broad[2:4])
    dz=max(.042,abs(abs(x[2])-H)/3.5)
    return [x[0]-2.5*dx,x[1]-2.5*dy,dx,dy,dz]


def materialize(t,p,orig,co,boxes,H):
    z=orig(t,p);ans=z.copy()
    def shared(tt,pp):return z
    for c,b in zip(co,boxes):
        ans+=local.world(t,p,shared,c,b,H)-z
    return ans


def model(z,ref,a,hard,r,H,boxes,forced=None):
    banks=[old.rows(z,ref,a,hard,r,H,b,forced) for b in boxes]
    if not np.array_equal(banks[0][1],banks[1][1]) or not np.array_equal(banks[0][2],banks[1][2]):
        raise ArithmeticError('the two spatial dictionaries used different contacts')
    return hstack([b[0] for b in banks]).tocsr(),banks[0][1],banks[0][2]


def solve(bank,boxes):
    A,values,kind=bank;n=A.shape[1]
    limits=np.concatenate([np.full(432,.27/(2*np.sqrt(3*np.sum(1/np.square(b[2:]))))) for b in boxes])
    I=eye(n);zero=csr_matrix((n,2))
    C=hstack((A,-csr_matrix((kind==0)[:,None],dtype=float),-csr_matrix((kind==1)[:,None],dtype=float),csr_matrix((len(kind),n))))
    # Two independent slacks and a scaled coefficient norm stabilize small fine cells.
    matrix=vstack((C,hstack((I,zero,-I)),hstack((-I,zero,-I)))).tocsr()
    rhs=np.r_[np.where(kind==0,.566,.963)-values,np.zeros(2*n)]
    cost=np.r_[np.zeros(n),2.5,7.,.00003/limits]
    sol=linprog(cost,A_ub=matrix,b_ub=rhs,bounds=[(-v,v) for v in limits]+[(0,None)]*2+[(0,v) for v in limits],method='highs')
    if not sol.success:raise ArithmeticError(sol.message)
    return sol.x[:n].reshape(2,144,3),sol.x[n:n+2].tolist()


def run(world,first,middle,axis,affine,nonlinear,initial,last,grid,contact,r,folder,merit):
    orig,history,broad=restore(world,first,middle,axis,affine,nonlinear,initial,last,merit)
    hot=[max(history,key=lambda x:x[k]) for k in keys]
    base_labels=[p for row in hot for p in old.labels(row)]
    times=np.unique(np.r_[np.linspace(0,1,15),[q['t'] for q in hot]])
    folder=Path(folder);folder.mkdir(parents=True,exist_ok=True)
    out=folder/'two-moving-spatial-knot-grids-on-the-returned-real-fifth-sphere-half-step.json'
    obj=dict(physical_parent_gain=.5,knots=times.tolist(),controls=[],boxes=[],exchange=[],independent=[])
    rim=np.c_[np.zeros(229),np.arange(229)/229]
    for t in times:
        q=sec.canonical(grid(18,37,.386,base_labels));ref=orig(0.,q);z=orig(t,q)
        hard=mid.perimeter(orig(t,rim));H=hard[2]
        start,a=old.measured(z,ref,q,t,orig,contact,r,hard)
        a0=int(np.argmax(a['focal']));a1=int(np.argmax(a['dscore']))
        if np.linalg.norm(z[a0,0,:2]-z[a1,0,:2])<.12:
            a1=int(np.argmin(np.sum((q-start['material_feet'][5])**2,axis=1)))
        boxes=[local_box(z[a0,0],H,broad,.56),local_box(z[a1,0],H,broad,1.02)]
        if t==0:
            co=np.zeros((2,144,3));obj['exchange'].append(dict(initial=start))
        else:
            B=model(z,ref,a,hard,r,H,boxes);co,prior=solve(B,boxes)
            def trial(s,q):return materialize(s,q,orig,co,boxes,H)
            q2=sec.canonical(grid(23,47,.734,base_labels));zz=trial(t,q2);R=orig(0.,q2)
            check,au=old.measured(zz,R,q2,t,trial,contact,r,hard)
            ids=old.top(au['dscore'],12)
            pairs=[(q2[i],q2[au['endpoint'][i]%len(q2)],bool(au['endpoint'][i]>=len(q2))) for i in ids]
            extra=old.labels(check)+[p for x,y,_ in pairs for p in (x,y)]
            cylinder=[]
            for kind in ('cap','waist'):
                groups=[u for u in old.cylinder_feet(zz[:,0],au['N'],hard,r) if u[0]==kind]
                aa,points,nn,dots=(np.concatenate([g[j] for g in groups]) for j in range(1,5))
                for j in old.top(abs(dots),10):
                    p=q2[aa[j]];extra.append(p);cylinder.append((kind,p,points[j],nn[j]))
            fine=sec.canonical(np.r_[q,np.asarray(extra)])
            def ix(p):
                d=fine-np.asarray(p);d[:,1]-=np.rint(d[:,1]);return int(np.argmin(np.sum(d*d,axis=1)))
            force=([ix(p) for p in extra],[(ix(p),ix(v),s) for p,v,s in pairs],[(k,ix(p),v,n) for k,p,v,n in cylinder])
            v=orig(t,fine);R=orig(0.,fine);_,ax=old.measured(v,R,fine,t,orig,contact,r,hard)
            BB=model(v,R,ax,hard,r,H,boxes,force)
            co,final=solve((vstack((B[0],BB[0])),np.r_[B[1],BB[1]],np.r_[B[2],BB[2]]),boxes)
            obj['exchange'].append(dict(t=float(t),start=start,first=check,slack=prior,final_slack=final))
        obj['controls'].append(co.tolist());obj['boxes'].append(boxes);local.save(out,obj)
    co=np.array(obj['controls']);bs=np.array(obj['boxes'])
    q=sec.canonical(grid(29,59,.624,base_labels));ref=orig(0.,q);rim=np.c_[np.zeros(519),np.arange(519)/519]
    for gain in (0.,.125,.25,.5,.75,1.):obj['independent'].append(dict(gain=gain,rows=[]))
    tt=np.unique(np.r_[times,.27*times[:-1]+.73*times[1:],.69*times[:-1]+.31*times[1:]])
    for t in tt:
        cv=interpolate(t,times,co);boxes=interpolate(t,times,bs);H=orig(t,np.zeros((1,2)))[0,0,2]
        hard=mid.perimeter(orig(t,rim));cache={}
        def base(s,p):
            k=(s,p.shape,np.ascontiguousarray(p).tobytes())
            if k not in cache:cache[k]=orig(s,p)
            return cache[k]
        for qv in obj['independent']:
            def actual(s,p):return materialize(s,p,base,qv['gain']*cv,boxes,H)
            row,_=old.measured(actual(t,q),ref,q,t,actual,contact,r,hard);qv['rows'].append(row)
        local.save(out,obj)
    for qv in obj['independent']:
        print('TWO ATTAINED FIFTH CONTACT FIELDS IN MOVING SPATIAL KNOT BOXES',qv['gain'],{k:max(x[k] for x in qv['rows']) for k in keys},flush=True)
    return obj
