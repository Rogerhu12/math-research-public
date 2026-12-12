"""Change the complete images of the two Hu caps by radius and longitude averaging at independent physical times."""
from pathlib import Path
import json
import sys

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r940_add_gentle_initial_hu_cap_curvature_on_disjoint_true_material_disks_avoiding_the_measured_signed_marks as repair

aligned=repair.aligned
fitted=aligned.fitted
shared=fitted.shared
# Independent radial offsets (material length), integer initial longitude offsets in units of 2*pi/64.
SOURCES=((.065,0),(.15,0),(.092,3),(.092,-3),(.16,5),(.16,-5))
TIME=fitted.TIME
goal=.810777


def bump(r):
    lo,hi=.018,1.046;x=(2*r-lo-hi)/(hi-lo);p=np.maximum(1-x*x,0.);v=2/(hi-lo)
    return p**3,-6*x*p**2*v,(-6*p**2+24*x*x*p)*v*v


def true_indices(r,q):
    j=np.searchsorted(r,q);j=np.minimum(j,len(r)-1);i=np.maximum(j-1,0)
    j=np.where(abs(r[i]-q)<abs(r[j]-q),i,j)
    if np.max(abs(r[j]-q))>2.e-11:raise ArithmeticError('missing true shifted radius')
    return j


def shifted(z,ix,offset,gp,gpp,n):
    raw=z.reshape(6,-1,n,3)[:,ix]
    v=np.roll(raw,-offset,axis=2).copy()
    gp=gp[:,None,None];gpp=gpp[:,None,None]
    v[3]=gp**2*v[3]+gpp*v[1];v[4]*=gp;v[1]*=gp
    return v


def multiply_weight(d,weight):
    b,bp,bpp=[v[:,None,None] for v in weight];out=d*b
    out[1]+=bp*d[0];out[3]+=2*bp*d[1]+bpp*d[0];out[4]+=bp*d[2]
    return out


def make_bank(c,world,fields,parent_gain,parent_end,sites,nu,nrad,times,orbit):
    k,lo,hi=orbit;bum=bump(sites);rads=[sites]
    for h,_ in SOURCES:
        rads.extend((sites+h*bum[0],sites-h*bum[0]))
    raw,r=world(nrad,nu,np.unique(np.concatenate(rads)),times);P=repair.cartesian(r,nu)
    js=true_indices(r,sites);near={h:[true_indices(r,sites+sg*h*bum[0]) for sg in (-1,1)] for h,_ in SOURCES}
    sections={}
    for t,y in raw.items():
        y=repair.change(y,P,fields,t,parent_end,parent_gain)
        base=y.reshape(6,-1,nu,3)[:,js];functions=[]
        for h,turn in SOURCES:
            both=[]
            for j,sg in zip(near[h],(-1,1)):
                both.append(shifted(y,j,sg*turn*(nu//64),1+sg*h*bum[1],sg*h*bum[2],nu))
            diff=multiply_weight(.5*(both[0]+both[1])-base,bum)
            functions.append(diff.reshape(6,-1,3))
        sections[t]=(base.reshape(6,-1,3),functions)
    out={}
    for t,(z,func) in sections.items():
        zero=sections[0.][0]
        y,ref,rt,er=aligned.true_rows(z,zero,sites,nu,k,t,lo,hi)
        F=[];F0=[]
        for v,s in zip(func,sections[0.][1]):
            col,ini,_,_=aligned.true_rows(v,s,sites,nu,k,t,lo,hi);F.append(col);F0.append(ini)
        out[t]=(rt,y,ref,np.asarray(F),np.asarray(F0))
    return out


def changed(bank,t,C):
    rr,z,base,D,D0=bank[t]
    w=fitted.clock(t)@C
    return z+np.einsum('j,jkpd->kpd',w,D),base+np.einsum('j,jkpd->kpd',C[0],D0)


def measurements(bank,C,nu,r,flag):
    rows=[]
    for t in sorted(bank):
        z,b=changed(bank,t,C)
        v=aligned.inspect(z,b,bank[t][0],nu,flag,r,t==1.)
        rows.append(dict(t=float(t),**v))
    return rows


def merit(rows):
    p=aligned.angular.peaks(rows);mark=min(rows[-1]['signed'])
    return max(p['gram'],1.2*(p['focal']-1),p['ordinary']-1,.7*(p['opposite']-1),p['rim']-1)+.08*(p['gram']+.8*p['focal']+.5*p['ordinary'])+20*max(0.,goal-mark)


def rows_at(bank,C,t,rad,flag):
    rr,_,_,D,D0=bank[t];z,base=changed(bank,t,C)
    T=z[1:3].transpose(1,0,2);T0=base[1:3].transpose(1,0,2)
    G=T@T.swapaxes(1,2);G0=T0@T0.swapaxes(1,2);W=np.linalg.inv(np.linalg.cholesky(G));W0=np.linalg.inv(np.linalg.cholesky(G0))
    N=flag*np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    B=np.einsum('kpd,pd->pk',z[3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    lam,V=np.linalg.eigh(W0@G@W0.swapaxes(1,2));curv,U=np.linalg.eigh(W@B@W.swapaxes(1,2))
    data=[];rhs=[];ct=fitted.clock(t);c0=fitted.clock(0.)
    def hot(a):
        n=min(16,len(a));return np.argpartition(a,-n)[-n:]
    def add(now,ref,val):
        mat=now[:,None,:]*ct[None,:,None]
        if ref is not None:mat+=ref[:,None,:]*c0[None,:,None]
        data.extend(mat.reshape(len(val),-1));rhs.extend(val)
    for j,sg in ((0,-1),(1,1)):
        val=sg*(lam[:,j]-1);i=hot(val);v=np.einsum('pji,pj->pi',W0[i],V[i,:,j])
        def derivative(bounds,E):
            tv=np.einsum('pi,pid->pd',v,bounds[i])
            return 2*np.einsum('pi,jipd,pd->pj',v,E[:,1:3,i],tv)
        add(sg*derivative(T,D),-sg*lam[i,j,None]*derivative(T0,D0),val[i])
    invT=np.linalg.solve(G,T)
    for j in (0,1):
        val=rad*abs(curv[:,j]);i=hot(val);v=np.einsum('pji,pj->pi',W[i],U[i,:,j]);k=curv[i,j]
        vv=np.c_[v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2]
        H=np.einsum('pi,ipd->pd',vv,z[3:,i]);acc=np.einsum('jipd,pi->jpd',D[:,3:,i],vv)
        tang=np.einsum('pid,pd->pi',invT[i],H)
        acc-=np.einsum('jipd,pi->jpd',D[:,1:3,i],tang)
        phys=np.einsum('pi,pid->pd',v,T[i])
        dk=np.einsum('jpd,pd->pj',acc,N[i])-2*k[:,None]*np.einsum('pi,jipd,pd->pj',v,D[:,1:3,i],phys)
        add(1.2*rad*np.sign(k)[:,None]*dk,None,1.2*(val[i]-1))
    X=z[0];th=np.arange(192)*np.pi/96
    rim=np.vstack([np.c_[1.06*np.cos(th),1.06*np.sin(th),np.full(192,h)] for h in (-.315,.315)])
    for kind,Y in (('ordinary',X),('opposite',-X),('rim',rim)):
        _,near=cKDTree(Y).query(X,k=7);delta=Y[near]-X[:,None];dot=np.einsum('pkd,pd->pk',delta,N);d2=np.sum(delta*delta,axis=2)
        val=np.divide(2*rad*abs(dot),d2,out=np.zeros_like(d2),where=d2>1e-16)
        aa=np.arange(len(X));k=val.argmax(1);high=val[aa,k];i=hot(high);jj=near[i,k[i]]
        d=delta[i,k[i]];dot=dot[i,k[i]];den=d2[i,k[i]]
        if np.min(den)<=1.e-16:continue
        dp=-D[:,0,i].copy()
        if kind=='ordinary':dp+=D[:,0,jj]
        elif kind=='opposite':dp-=D[:,0,jj]
        tang=np.einsum('pid,pd->pi',invT[i],d)
        off=dp-np.einsum('jipd,pi->jpd',D[:,1:3,i],tang)
        grad=2*rad*np.sign(dot)[:,None]*(np.einsum('jpd,pd->pj',off,N[i])/den[:,None]-2*(dot/den**2)[:,None]*np.einsum('jpd,pd->pj',dp,d))
        weight=.7 if kind=='opposite' else 1.
        add(weight*grad,None,weight*(high[i]-1))
    return np.asarray(data),np.asarray(rhs)


def propose(bank,C,r,flag,trust):
    items=[rows_at(bank,C,t,r,flag) for t in bank];A=np.vstack([p[0] for p in items]);v=np.concatenate([p[1] for p in items])
    A=np.c_[A,-np.ones(len(A))];rhs=-v
    z,ref=changed(bank,1.,C);x,y=shared.marks(ref[0],z[0])
    D=bank[1.][3][:,0];D0=bank[1.][4][:,0]
    D=np.pad(D,((0,0),(0,64),(0,0)));D0=np.pad(D0,((0,0),(0,64),(0,0)))
    cones=[]
    for sg in (1,-1):
        wt=shared.make_weights(x,y,sg,90);i=np.flatnonzero(wt>0)
        cones.append((sg,wt[i],x[i],y[i],D0[:,i],D[:,i],shared.signed_rms(x,y,sg,wt)))
    extra=np.zeros((len(C),C.size+1))
    for j in range(len(C)):extra[j,j*C.shape[1]:(j+1)*C.shape[1]]=1
    A=np.vstack([A,extra]);rhs=np.r_[rhs,1-C.sum(axis=1)]
    d=np.zeros_like(C);lim=[(max(-trust,-u),trust) for u in C.ravel()]+[(None,None)]
    for it in range(28):
        cuts=[];debt=[]
        for sg,w,xx,yy,dx,dy,old in cones:
            vx=np.einsum('j,jpd->pd',d[0],dx);vy=np.einsum('j,jpd->pd',d[-1],dy)
            H=(w[:,None]*yy).T@xx+(w[:,None]*vy).T@xx+(w[:,None]*yy).T@vx
            U,_,V=np.linalg.svd(H);R=(U*np.array([1.,1.,sg*np.linalg.det(U@V)]))@V
            m=yy-xx@R.T;val=w@np.sum(m*m,axis=1)
            grad=np.zeros_like(C);grad[0]=-2*np.einsum('p,pd,jpd->j',w,m@R,dx);grad[-1]=2*np.einsum('p,pd,jpd->j',w,m,dy)
            bound=min(goal+.0005,old)-1.e-7
            if it==0 or val+np.sum(grad*d)<bound**2-1e-9:
                cuts.append(np.r_[-grad.ravel(),0.]);debt.append(val-bound**2)
        if not cuts:return d
        A=np.vstack((A,cuts));rhs=np.r_[rhs,debt]
        sol=linprog(np.r_[np.zeros(C.size),1.],A_ub=A,b_ub=rhs,bounds=lim,method='highs')
        if not sol.success:break
        d=sol.x[:-1].reshape(C.shape)
    return np.zeros_like(C)


def run(c,parent,make,geom,saved):
    r0=c['tube'];flag=c['flag'];world,tags,knots,ancestor=aligned.recover(parent,make,r0)
    hist=json.loads(next(parent.rglob('true-early-curvature-disks-and-protected-signed-hu-material-marks.json')).read_text())
    def area_merit(y):
        u=y['sections'];return max(z['gram'] for z in u)+max(z['focal'] for z in u)+max(0.,u[-1]['forced']-u[0]['positive_area'])
    prev=min(hist['independent'],key=area_merit);fields=hist['fields'];orbit=hist['material_clock']
    out=c['out']/'radial-and-angular-physical-hu-averages-of-the-returned-paired-caps.json'
    record=dict(material_orbit=orbit,sources=SOURCES,reference_gain=prev['gain'],reference_end=prev['end'],steps=[],independent=[])
    def save():
        a=out.with_suffix('.partial');a.write_text(json.dumps(record,separators=(',',':')));a.replace(out)
    def bank(nu,n,nn):
        k,lo,hi=orbit;turns=abs(k)*nu//64
        hot=[max(prev['sections'],key=lambda x:x[key])['t'] for key in ('gram','focal','ordinary','opposite','rim')]
        tt=np.unique(np.rint(turns*np.r_[np.linspace(0,1,nn),hot]).astype(int))/turns
        roots=[s for t in tt for s in aligned.stations(int(round(t*turns)),lo,hi)]
        sites=np.unique(np.r_[[d[0] for d in tags],np.array(c['Plate'].SPANS).ravel(),np.linspace(.0013,1.058,nn*9),roots])
        sites=sites[(sites>.001)&(sites<1.0599)]
        return make_bank(c,world,fields,prev['gain'],prev['end'],sites,nu,n,tt,orbit)
    work=bank(64,119,5);C=np.zeros((len(TIME),len(SOURCES)));base=measurements(work,C,64,r0,flag);best=merit(base);attained=[C.copy()]
    for j,trust in enumerate((.24,.36,.45,.30,.20,.14)):
        d=propose(work,C,r0,flag,trust)
        if not np.any(d):continue
        trials=[]
        for f in (1.,.5,.2,.075):
            cc=C+f*d;cc=np.maximum(cc,0.);cc/=np.maximum(1.,cc.sum(axis=1))[:,None]
            results=measurements(work,cc,64,r0,flag);trials.append((merit(results),f,cc,results))
        s,f,cc,results=min(trials,key=lambda v:v[0]);ok=s<best-1.e-7
        record['steps'].append(dict(step=j,accepted=bool(ok),coefficients=cc.tolist(),sections=results));save()
        print('POSITIVE RADIAL AND LONGITUDE HU WORLD STEP',j,ok,f,s,aligned.angular.peaks(results),results[-1]['signed'],flush=True)
        if ok:C=cc;attained.append(C.copy());best=s
    del work
    fine=bank(192,207,9)
    for cs in [attained[0],attained[-1]]:
        if record['independent'] and not np.any(cs):break
        rows=measurements(fine,cs,192,r0,flag)
        record['independent'].append(dict(coefficients=cs.tolist(),sections=rows));save()
        print('REFINED POSITIVE RADIAL AND LONGITUDE HU WORLD',np.linalg.norm(cs),aligned.angular.peaks(rows),rows[-1]['signed'],flush=True)
    return record


if __name__=='__main__':
    p=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return aligned.disks.actual.run(c,p,continuation=run)
    aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
