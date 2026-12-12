"""Reprice the entire material transition while changing the attained physical torus by positive spatial matrices."""
from pathlib import Path
from fractions import Fraction as F
import json
import numpy as np
from scipy.optimize import linprog
import three_obstruction_disks as previous

parent=previous.parent
RUN=48949992395
HASH='e3c29ba0f0e3203cf0545998da4205544afadd7c724981db958963b183acdc40'
UNIT=1<<22
OUT='finite_world_and_material_transition_steps_after_the_three_exact_center_repairs.json'
PAR='positive_spatial_matrix_and_first_order_material_disk_controls_of_the_affine_ridge_torus.npz'
AX=np.array([(1,0,0),(0,1,0),(0,0,1),(3/5,4/5,0),(3/5,-4/5,0),(3/5,0,4/5),(3/5,0,-4/5),(0,3/5,4/5),(0,3/5,-4/5),(1/3,2/3,2/3)])
GEN=np.eye(3)[None]+AX[:,:,None]*AX[:,None,:]


def centers_and_radii(a,p,site):
    failed=json.loads((p/previous.OUT).read_text())
    if not failed['finished'] or failed['parent']!=previous.RUN or failed['choice']!=previous.CHOICE or failed['best_joint'] is not None or failed['best_registration_or_scale'] is not None:
        raise ValueError('the measured three-disk parent is missing')
    q=site((73,79),.421);T=a.frame(q,1.);W=np.linalg.inv(np.linalg.cholesky(a.target(q)));m,M=previous.metric(W,T)
    C=[]
    def insert(z):
        z=np.asarray(z,dtype=float)
        if all(np.linalg.norm((z-c+.5)%1-.5)>.045 for c in C):C.append(z)
    for z in np.asarray(failed['where'][0])[:,1:]:insert(z)
    for z in a.centers:insert(z)
    for cost in (1-m,M-1):
        target=len(C)+3
        for i in np.argsort(-cost):
            insert(q[i])
            if len(C)>=target:break
    C=np.array(C);marks=np.unique(np.vstack([g['q'] for g in a.guards]),axis=0)
    def dist2(x,y):
        z=[F(float(v))-F(float(w)) for v,w in zip(x,y)]
        return sum((v-round(v))**2 for v in z)
    radii=[];allow=[]
    for i,c in enumerate(C):
        mark=[dist2(c,p0) for p0 in marks];allow.append(all(d>0 for d in mark))
        stop=min([F(1,22)]+[d for d in mark if d>0]+[dist2(c,v)/4 for k,v in enumerate(C) if k!=i])
        k=int(np.sqrt(float(stop))*.965*4096)
        while k and F(k,4096)**2>=stop:k-=1
        if k<=0:raise ArithmeticError('empty material disk')
        radii.append(k)
    return C,np.array(radii,dtype=np.int64),np.array(allow,dtype=bool)


def local(z,rad,allow):
    s=np.sum(z*z,axis=1)/rad**2;v=np.maximum(0.,1-s);w=v**3;grad=(-6*v*v/rad**2)[:,None]*z
    f=np.column_stack([w*z[:,0],w*z[:,1],w*rad*allow])
    d=np.stack([grad*z[:,0,None]+w[:,None]*np.array([1.,0.]),
                grad*z[:,1,None]+w[:,None]*np.array([0.,1.]),grad*rad*allow],axis=1)
    return f,d


def warp(q,C,radii,allow,coef):
    x=q.copy();J=np.broadcast_to(np.eye(2),(len(q),2,2)).copy();active=np.zeros(len(q),bool)
    for c,r0,at,law in zip(C,radii,allow,coef):
        if not np.any(law):continue
        r=r0/4096;z=(q-c+.5)%1-.5;ix=np.flatnonzero(np.sum(z*z,axis=1)<r*r)
        if not len(ix):continue
        if np.any(active[ix]):raise ArithmeticError('overlapping distinct material disks')
        active[ix]=True;Fv,D=local(z[ix],r,at)
        x[ix]=(q[ix]+Fv@law)%1;J[ix]+=np.einsum('pki,kj->pij',D,law)
    return x,J,active


def training_rows(a,q,t,C,radii,allow):
    T=a.frame(q,t);W=np.linalg.inv(np.linalg.cholesky(a.target(q)));Z=W@T
    E,V=np.linalg.eigh(Z@Z.swapaxes(1,2))
    included=np.unique(np.r_[np.argsort(E[:,0])[:270],np.argsort(-E[:,1])[:270],
                            np.argmin(np.linalg.norm((q[:,None,:]-C+.5)%1-.5,axis=2),axis=0)])
    q=q[included];T=T[included];W=W[included];E=E[included];V=V[included];G=T@T.swapaxes(1,2)
    h=2.**-18;dG=[]
    for axis in np.eye(2):
        gp=a.frame((q+h*axis)%1,t);gm=a.frame((q-h*axis)%1,t)
        dG.append((gp@gp.swapaxes(1,2)-gm@gm.swapaxes(1,2))/(2*h))
    rows=[];cost=[]
    for sign,ii in ((-1,0),(1,1)):
        v=np.einsum('ni,nij->nj',V[:,:,ii],W);w=np.einsum('ni,nij->nj',v,T);Gv=np.einsum('pi,pij->pj',v,G)
        move=np.stack([np.einsum('ni,nij,nj->n',v,D,v) for D in dG],axis=1)
        material=np.zeros((len(v),len(C),3,2))
        for i,(c,r0,at) in enumerate(zip(C,radii,allow)):
            r=r0/4096;z=(q-c+.5)%1-.5;ix=np.flatnonzero(np.sum(z*z,axis=1)<r*r)
            if not len(ix):continue
            fv,D=local(z[ix],r,at);df=np.einsum('pki,pi->pk',D,v[ix])
            material[ix,i]=2*df[:,:,None]*Gv[ix,None,:]+fv[:,:,None]*move[ix,None,:]
        physical=2*np.einsum('pi,kij,pj->pk',w,GEN,w)
        rows.append(sign*np.column_stack([material.reshape(len(v),-1),physical]))
        cost.append(sign*(E[:,ii]-1.))
    return np.vstack(rows),np.concatenate(cost)


def fit(rows,cost,n,allow,tr,physical,limit):
    m=6*n;d=len(GEN);A=np.column_stack([rows[:,:m],-rows[:,:m],rows[:,m:],-np.ones(len(rows))])
    B=np.zeros((n+1,2*m+d+1));w=np.array([1.,1.,1.,1.,2.,2.])
    bounds=[]
    for j in range(n):
        B[j,6*j:6*j+6]=w;B[j,m+6*j:m+6*j+6]=w
        bounds.extend([(0.,tr)]*4+[(0.,tr if allow[j] else 0.)]*2)
    B[-1,2*m:2*m+d]=1.;rhs=np.r_[np.full(n,.58),limit]
    opt=linprog(np.r_[np.full(2*m+d,1.e-8),1.],A_ub=np.vstack([A,B]),b_ub=np.r_[-cost,rhs],
                bounds=bounds+bounds+[(0.,limit if physical else 0.)]*d+[(0.,4.)],method='highs')
    if not opt.success:raise ArithmeticError(opt.message)
    y=opt.x;v=np.trunc(UNIT*np.r_[y[:m]-y[m:2*m],y[2*m:2*m+d]]).astype(np.int64)
    return v,float(opt.fun)


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);a=previous.World(p);site=parent.core.parent.points
    C,radii,allow=centers_and_radii(a,p,site);n=len(C);radius,endcap,endpoint=a.endpoint_budget()
    angle=2*np.pi*np.arange(28)/28;circle=np.c_[np.cos(angle),np.sin(angle)]
    rings=np.vstack([(c+rr/4096*x*circle)%1 for c,rr in zip(C,radii) for x in (.12,.35,.6,.83,1.04)])
    q=np.unique(np.vstack([site((53,61),.283),site((43,47),.771),C,rings]),axis=0)
    times=np.unique(np.r_[0.,.5,.65,.74,.8,.85,.9,.94,.97,.985,.995,1.,a.mt[a.mt>.80][::7]])
    ceiling=F(endcap-previous.UNIT,2*previous.UNIT);kinds=[(0.,False),(.065,False),(0.,True),(.035,True),(.09,True),(.18,True)]
    laws=[];est=[]
    for t in times:
        row=[];v0=[];A,b=training_rows(a,q,t,C,radii,allow) if t>.5 else (None,None)
        for tr,physical in kinds:
            if t<=.5:x=np.zeros(6*n+len(GEN),dtype=np.int64);v=0.
            else:x,v=fit(A,b,n,allow,tr,physical,float(ceiling) if t==1 else .045)
            row.append(x);v0.append(v)
        laws.append(row);est.append(v0)
    laws=np.asarray(laws).swapaxes(0,1)
    for j in (3,4,5):
        for k in (0,1,2):laws=np.concatenate([laws,np.trunc((laws[j]+laws[k])/2).astype(np.int64)[None]])
    ends=[];lip=[]
    for law in laws:
        x=law[:,:6*n].reshape(len(times),n,3,2)
        b=np.max(np.sum(abs(x[:,:,:2]),axis=(2,3))+2*np.sum(abs(x[:,:,2]),axis=2))
        if 5*int(b)>=3*UNIT or np.any(x[:,~allow,2]) or np.any(law[:,6*n:]<0):raise ValueError('failed global material or physical cone')
        lip.append(int(b));u=F(2*int(law[-1,6*n:].sum()),UNIT)
        if u>2*ceiling:raise ArithmeticError('escaped true shoulder mark budget')
        signs=[]
        for sign,num,den in endpoint['signed']:
            v=F(num,den)-u*radius/a.cap;signs.append([sign,v.numerator,v.denominator])
        if not all(10*x>3*y for _,x,y in signs):raise ArithmeticError('new endpoint witnesses too small')
        ends.append(dict(signed=signs,image=endpoint['image']))
    np.savez_compressed(o/PAR,source=RUN,sha256=HASH,knots=times,controls=laws,centers=C,radii4096=radii,allow_translation=allow,
                        unit=UNIT,physical_axes=AX)
    D=dict(finished=False,source=RUN,sha256=HASH,accepted_physical_donor=previous.RUN,donor_choice=previous.CHOICE,
           complete_tube=a.d['radius'],diameter=a.ep['D_rational'],terminal=ends,material_lip_numerators=lip,
           fixed_target=a.d['static_reference'],linearized=est,centers=C.tolist(),radii4096=radii.tolist())
    def save():(o/OUT).write_text(json.dumps(D))
    save()
    qf=np.unique(np.vstack([q,site((73,79),.523),site((67,71),.817),site((47,53),.123),*(np.asarray(g['q']) for g in a.guards)]),axis=0)
    W=np.linalg.inv(np.linalg.cholesky(a.target(qf)));Hstar=np.asarray(a.d['reference_area_periods'][1:]).reshape(2,2)
    wh=np.linalg.inv(np.linalg.cholesky(Hstar));sh=(41,43);qh=site(sh,.511)
    ts=np.unique(np.r_[times,a.tk,a.mt,a.ft,a.st,(a.tk[1:]+a.tk[:-1])/2,(np.arange(173)+.423)/173,(np.arange(151)+.649)/151])
    ht=set(np.r_[times,1.]);low=np.full(len(laws),np.inf);high=-low.copy();where=np.zeros((len(laws),2,3));hist=[[] for _ in laws]
    for step,t in enumerate(ts):
        T=a.frame(qf,t);hh=a.frame(qh,t) if t in ht else None;i,z=parent.at(t,times)
        for j,law in enumerate(laws):
            c=((1-z)*law[i]+z*law[i+1])/UNIT;M=np.eye(3)+np.tensordot(c[6*n:],GEN,axes=1);coeff=c[:6*n].reshape(n,3,2)
            x,J,ix=warp(qf,C,radii,allow,coeff);new=T.copy()
            if np.any(ix):new[ix]=J[ix]@a.frame(x[ix],t)
            m,L=previous.metric(W,new@M);lo=m.argmin();hi=L.argmax()
            if m[lo]<low[j]:low[j]=m[lo];where[j,0]=[t,*qf[lo]]
            if L[hi]>high[j]:high[j]=L[hi];where[j,1]=[t,*qf[hi]]
            if hh is not None:
                h=parent.PeriodicForms((hh@M).reshape(*sh,2,3));E=np.linalg.eigvalsh(wh@h.H@wh.T)
                hist[j].append([float(t),float(h.area),*h.H.ravel().tolist(),float(np.log(E[-1]))])
        if (step+1)%180==0:D.update(priced=step+1,lower=low.tolist(),upper=high.tolist());save()
    peak=np.maximum(1-low,high-1);win=min((i for i in range(1,len(laws)) if peak[i]<peak[0]-1.e-8),key=lambda j:peak[j],default=None)
    joint=min((i for i in range(3,len(laws)) if np.any(laws[i,:,6*n:]) and np.any(laws[i,:,:6*n]) and peak[i]<min(peak[:3])-1.e-8),
              key=lambda j:peak[j],default=None)
    D.update(finished=True,selected=win,selected_joint=joint,grid=[len(ts),len(qf)],peaks=peak.tolist(),lower=low.tolist(),upper=high.tolist(),worst=where.tolist(),periods=hist);save()
    print('transition-aware disk and real physical matrix',win,joint,D['grid'],low,high,flush=True)
    for i in sorted({0,1,2,*([win] if win is not None else []),*([joint] if joint is not None else [])}):
        print('terminal true motion and physical harmonic matrix',i,where[i],ends[i],max(x[-1] for x in hist[i]),flush=True)


if __name__=='__main__':main()
