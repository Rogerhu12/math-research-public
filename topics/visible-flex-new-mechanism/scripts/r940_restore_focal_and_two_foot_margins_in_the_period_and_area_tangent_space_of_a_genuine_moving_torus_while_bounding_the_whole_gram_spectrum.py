"""Restore the signed rolling and focal margins while allowing the common
periods, area and initial diameter to move. The saved fourth-layer fields are
the starting point. Every nonlinear candidate has new physical world jets."""
import json
from pathlib import Path

import clarabel
import numpy as np
import scipy.sparse as sp
from scipy.interpolate import CubicSpline
from scipy.spatial import ConvexHull
from scipy.spatial.distance import pdist, squareform

import r940_correct_both_actual_periods_and_area_at_once_through_the_whole_dynamic_radius_torus_using_measured_local_world_responses as act

chart, world, pr, reg = act.chart, act.world, act.pr, act.reg
NB = 33
BLOCK = 3 * NB
NT = 33
NPHYS = NT * BLOCK
ITARGET = NPHYS
IDIAM = NPHYS + 3
ISLACK = IDIAM + 1
NVAR = ISLACK + 1
SCALE = np.repeat(np.r_[np.full(3, .065), np.full(NB-3, .026)], 3)
TARGET_SCALE = np.array([.006, .002, .006])
D_SCALE = .08
R_BUFFER = .0020

def read(name):
    return np.load(next(Path('.').rglob(name)))

def extrema(X):
    ids = ConvexHull(X).vertices
    dis = squareform(pdist(X[ids]))
    return ids, dis

class Rows:
    def __init__(self):
        self.row = []
        self.col = []
        self.data = []
        self.rhs = []
        self.n = 0

    def add(self, rhs, blocks=(), extra=()):
        rhs = np.atleast_1d(rhs)
        size = len(rhs)
        rr = np.arange(self.n, self.n + size)
        for j,A in blocks:
            A = np.asarray(A).reshape(size,BLOCK) * SCALE
            weights=[(j,1.)] if np.isscalar(j) else enumerate(j)
            for t,w in weights:
                if abs(w)<1e-13:continue
                self.row.append(np.repeat(rr,BLOCK))
                self.col.append(np.tile(t*BLOCK+np.arange(BLOCK),size))
                self.data.append((w*A).ravel())
        for j,v in extra:
            v = np.broadcast_to(v,(size,))
            self.row.append(rr)
            self.col.append(np.full(size,j))
            self.data.append(v)
        self.rhs.extend(rhs.tolist())
        self.n += size

    def matrix(self):
        return sp.csr_matrix((np.concatenate(self.data),
                             (np.concatenate(self.row),np.concatenate(self.col))), shape=(self.n,NVAR))

def subset_peaks(values,n,m,nr=9,mr=5,limit=48):
    v=values.reshape(n,m)
    out=list(np.argsort(values)[-limit:])
    for a in np.array_split(np.arange(n),nr):
        for b in np.array_split(np.arange(m),mr):
            i,j=np.unravel_index(np.argmax(v[np.ix_(a,b)]),(len(a),len(b)))
            out.append(a[i]*m+b[j])
    return np.unique(out)

class Geom:
    def __init__(self,scene,h,n,m,sites,widths,shift=0.):
        self.n=n
        self.m=m
        self.scene=scene
        self.h=h
        self.width=widths
        self.x=(chart.grid(n,m)+np.array([shift/n,shift/m]))%1
        self.W=scene.six(h,self.x)
        self.centers=scene.six(h,sites)[:,0]

    def eval(self,c):
        return world.eval_world(self.W,c,self.centers,self.width,True)

    def add_geometry(self,rows,j,c,r,dref):
        Y,G,N,K,axes,inv,phi,grad,delta,ga=self.eval(c)
        for q,sign in ((0,-1.),(1,1.)):
            mag=sign*K[:,q];ids=subset_peaks(mag,self.n,self.m)
            ids=ids[mag[ids]>1/r-.065]
            if not len(ids):continue
            tangent=axes[ids,q]
            pre=np.einsum('pij,pj->pi',inv[ids],tangent)
            deriv=np.einsum('pbi,pi->pb',grad[ids],pre)
            second=world.hess(delta[ids],ga[ids],self.width,pre,pre)
            delta_nload=np.einsum('pij,pj->pi',inv[ids],K[ids,q,None]*N[ids]-second@c)
            b=second+np.einsum('pbi,pi->pb',grad[ids],delta_nload)
            dk=sign*(b[:,:,None]*N[ids,None,:]-2*K[ids,q,None,None]*deriv[:,:,None]*tangent[:,None,:])
            rows.add(1/r-mag[ids],[(j,dk)],[(IDIAM,.1*D_SCALE/r**2),(ISLACK,-1.)])
        _,contacts=world.collect_balls(Y,N,True)
        for la,lb,i,ii,dist in contacts:
            dx=Y[i]-Y[ii];a=la*N[i]-lb*N[ii];nn=np.sum((N[i]-N[ii])**2,1) if la*lb==-1 else np.zeros(len(i))
            ds=dist**2;dot=np.sum(dx*a,axis=1)
            g=(ds+2*r*dot-r*r*nn)/ds
            keep=np.argsort(g)[:54];i=i[keep];ii=ii[keep]
            ds=ds[keep];dot=dot[keep];nn=nn[keep];v=dx[keep]+r*a[keep]
            def load(ids,sign):
                u=v-N[ids]*np.einsum('pi,pi->p',v,N[ids])[:,None]
                pre=np.einsum('pij,pj->pi',inv[ids],u)
                bend=np.einsum('pbi,pi->pb',grad[ids],pre)
                return phi[ids,:,None]*v[:,None,:]-r*sign*bend[:,:,None]*N[ids,None,:]
            # ds is held fixed as the positive normalizer of this row.
            deriv=-2*(load(i,la)-load(ii,lb))/ds[:,None,None]
            slope=-(2*dot-2*r*nn)/ds
            rows.add(g[keep],[(j,deriv)],[(IDIAM,.1*D_SCALE*slope),(ISLACK,-2.)])
        if np.isscalar(j) and j==0:
            ids,dis=extrema(Y)
            a,b=np.where(np.triu(dis>dis.max()-.075,1));order=np.argsort(dis[a,b])[-160:]
            u=ids[a[order]];v=ids[b[order]];d=dis[a[order],b[order]]
            row=(phi[u]-phi[v])[:,:,None]*(Y[u]-Y[v])[:,None,:]/d[:,None,None]
            rows.add(dref-d,[(0,row)],[(IDIAM,-D_SCALE)])

def add_spectrum(rows,geoms,c,cap):
    G=[];T=[];D=[]
    for j,s in enumerate(geoms):
        phi,grad,*_=world.phys(s.W[:,0],s.centers,s.width)
        dn=s.W[:,1:3];dphi=np.einsum('pid,pbd->pib',dn,grad)
        tt=dn+dphi@c[j]
        T.append(tt);D.append(dphi);m=tt@tt.swapaxes(1,2);G.append(m[:,(0,0,1),(0,1,1)])
    peak,v=reg.pa.pair_extrema(np.array(G))
    ids=subset_peaks(peak,geoms[0].n,geoms[0].m,9,6,55)
    ids=ids[peak[ids]>cap-.08]
    for ang in (0.,.17,-.17):
        a=np.arctan2(v[ids,1],v[ids,0])+ang
        direction=np.stack([np.cos(a),np.sin(a)],axis=1)
        cost=[];loads=[]
        for tt,d in zip(T,D):
            vv=np.einsum('pi,pij->pj',direction,tt[ids]);sq=np.sum(vv*vv,1)
            jac=np.einsum('pi,pib->pb',direction,d[ids])
            cost.append(np.log(sq));loads.append(2*jac[:,:,None]*vv[:,None]/sq[:,None,None])
        cost=np.asarray(cost);order=np.argsort(cost,axis=0)
        for hi,lo in ((-1,0),(-2,0),(-1,1)):
            for ij in range(len(ids)):
                j=int(order[hi,ij]);k=int(order[lo,ij])
                if j==k:continue
                rows.add([cap-cost[j,ij]+cost[k,ij]],[(j,loads[j][ij]),(k,-loads[k][ij])])

def direction(geoms,extra,fit,c,target,dref,cap,trust):
    r=.1*dref+R_BUFFER
    obs=Rows()
    for j,(g,st) in enumerate(zip(geoms,fit)):
        v,B=st.invariants(c[j],True)
        for d in range(3):
            for s in (-1,1):
                obs.add([3e-7-s*(v[d]-target[d])],[(j,s*B[d])],[(ITARGET+d,-s*TARGET_SCALE[d])])
        g.add_geometry(obs,j,c[j],r,dref)
    for station,weights in extra:
        station.add_geometry(obs,weights,np.tensordot(weights,c,axes=1),r,dref)
    add_spectrum(obs,geoms,c,cap)
    a=obs.matrix()
    box=sp.vstack((sp.eye(NVAR,format='csr'),-sp.eye(NVAR,format='csr')),format='csr')
    lim=np.r_[np.full(NPHYS,trust),np.full(3,.9),.6,.12]
    low=lim.copy();low[ISLACK]=0
    A=sp.vstack((a,box),format='csc');b=np.r_[obs.rhs,lim,low]
    delta=sp.diags([np.ones(NT-2),-2*np.ones(NT-2),np.ones(NT-2)],[0,1,2],shape=(NT-2,NT),format='csr')
    P=sp.block_diag((sp.kron(sp.eye(NT)*.00016+.0009*(delta.T@delta),sp.eye(BLOCK)),
                     sp.diags([.00015,.00015,.00015,.0006,.00001])),format='csc')
    q=np.zeros(NVAR);q[ISLACK]=12.;q[IDIAM]=.0001
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=140
    settings.tol_gap_abs=1e-8;settings.tol_feas=1e-8
    sol=clarabel.DefaultSolver(sp.triu(P,format='csc'),q,A,b,[clarabel.NonnegativeConeT(len(b))],settings).solve()
    x=np.asarray(sol.x)
    if x.shape!=(NVAR,) or not np.isfinite(x).all():raise ArithmeticError(str(sol.status))
    violation=float(np.max(A@x-b))
    if violation>2e-5:raise ArithmeticError(str([str(sol.status),violation]))
    return (x[:NPHYS].reshape(NT,NB,3)*SCALE.reshape(1,NB,3),
            x[ITARGET:ITARGET+3]*TARGET_SCALE,
            dict(status=str(sol.status),rows=obs.n,linear_violation=violation,
                 predicted_slack=float(x[-1]),diameter_allowance=dref+x[IDIAM]*D_SCALE))
def project(st,c,target):
    c=c.copy()
    for _ in range(3):
        v,G=st.invariants(c,True);res=v-target
        if max(abs(res))<5e-11:break
        m=G*SCALE
        step=(-SCALE*(m.T@np.linalg.solve(m@m.T,res))).reshape(NB,3)
        c+=step
    return c

def audit(states,hs,hk,c,sites,full=True):
    line=CubicSpline(hk,c,axis=0)
    G=[];rmin=[];radii=[];ends=[];marks=[]
    for j,st in enumerate(states):
        h=float(hs[j]);cf=line(h)
        W=world.composed_six(st.W,cf,st.centers,st.width)
        x=W[:,0];v=W[:,1:3]
        m=v@v.swapaxes(1,2);inv=np.linalg.inv(np.linalg.cholesky(m))
        normal=np.cross(v[:,1],v[:,0]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        b=np.einsum('pij,pj->pi',W[:,3:],normal)[:,[0,1,1,2]].reshape(-1,2,2)
        k=np.linalg.eigvalsh(inv@b@inv.swapaxes(1,2));rmin.append(float(1/abs(k).max()))
        radii.append(world.collect_balls(x,normal)[0])
        G.append(m[:,(0,0,1),(0,1,1)])
        if j in (0,len(hs)-1):
            ends.append(float(pdist(x[ConvexHull(x).vertices]).max()))
            yy=st.scene.six(h,np.array([[1/8,0.],[5/8,0.]]))[:,0]
            phi=world.phys(yy,st.centers,st.width)[0]
            marks.append(float(np.linalg.norm(np.diff(yy+phi@cf,axis=0))))
    peak=float(reg.pa.pair_extrema(np.asarray(G))[0].max())
    by=np.column_stack((rmin,radii));k=np.unravel_index(np.argmin(by),by.shape)
    return dict(registered_peak_log=peak,minimum_radii=by.min(0).tolist(),min_gap=float(by.min()-.1*ends[0]),
                worst_phase=float(hs[k[0]]),worst_kind=int(k[1]),D0=ends[0],DE=ends[1],material=abs(marks[1]-marks[0])/2)

def ambient_rate(hs,c,width):
    spline=CubicSpline(hs,c,axis=0);v=spline(hs,1);dt=hs[1]-hs[0]
    return float(pr.lip(np.concatenate([c[:-1],c[1:],c[:-1]+dt*v[:-1]/3,c[1:]-dt*v[1:]/3]),width))

def invcheck(scene,hs,knots,c,sites,widths,target,n=121,m=57):
    f=CubicSpline(knots,c,axis=0);obs=[]
    for h in hs:
        b=act.Station(scene,float(h),n,m,sites,widths);obs.append(b.invariants(f(h)))
    out=np.array(obs)
    return dict(span=np.ptp(out,axis=0).tolist(),target_err=np.max(abs(out-target),axis=0).tolist())

def main():
    book=read('repaired-whole-torus-after-strict-localized-world-fields.npz')
    fields=read('whole-torus-coupled-period-pressure-and-rolling-update.npz')
    matched=read('physical-torus-after-matching-two-actual-periods-and-area.npz')
    assert np.array_equal(matched['current_parent'],fields['controls'])
    sites,widths=matched['sites'],matched['widths'];hk=matched['time_knots'];control=matched['controls'].copy()
    target=matched['target'].copy();scene=chart.Current(book,fields);assert control.shape==(NT,NB,3)
    fit=[act.Station(scene,float(h),89,43,sites,widths) for h in hk]
    geom=[Geom(scene,float(h),96,36,sites,widths) for h in hk]
    hm=np.linspace(0,.7,65)
    held=[Geom(scene,float(h),176,48,sites,widths) for h in hm]
    start=audit(held,hm,hk,control,sites);best=start;cap=start['registered_peak_log']+.0018
    history=[control.copy()];log=[];targets=[target.copy()]
    extra_h={float(best['worst_phase'])}
    interp=CubicSpline(hk,np.eye(NT),axis=0)
    for it in range(6):
        # An independent stagger changes sampled material points without
        # changing any spline or any existing surface coefficient.
        if it in (2,4):
            geom=[Geom(scene,float(h),120+12*it,40+2*it,sites,widths,.247) for h in hk]
        trust=(1.15,.9,.8,.65,.48,.4)[it]
        extra=[]
        for ht in sorted(extra_h):
            grid_here=Geom(scene,ht,168,54,sites,widths,.319)
            w=interp(ht);extra.append((grid_here,w))
        dv,dt,q=direction(geom,extra,fit,control,target,best['D0'],cap,trust)
        attempts=[];ok=False
        for a in (1.,.65,.4,.22,.10,.045,.015):
            goal=target+a*dt
            new=np.stack([project(st,c+a*d,goal) for st,c,d in zip(fit,control,dv)])
            lip=ambient_rate(hk,new,widths)
            if lip>.5:continue
            result=audit(held,hm,hk,new,sites)
            attempts.append([a,result,lip]);extra_h.add(float(result['worst_phase']))
            if (result['min_gap']>best['min_gap']+1e-6 and
                    result['registered_peak_log']<=cap and result['material']>.3*result['D0']+.095 and
                    result['DE']>result['D0']+.6):
                control=new;target=goal;best=result;history.append(new.copy());targets.append(goal.copy());ok=True;break
        log.append(dict(qp=q,attempts=attempts,accepted=bool(ok)))
        print('PHYSICAL',it,ok,best,flush=True)
        if best['min_gap']>.0010:break
        if not ok and it>=3:break
    dense_h=np.linspace(0,.7,97)
    final_states=[Geom(scene,float(h),192,58,sites,widths,.193) for h in dense_h]
    independent=audit(final_states,dense_h,hk,control,sites)
    inv=invcheck(scene,hm,hk,control,sites,widths,target)
    sp=CubicSpline(hk,control,axis=0);six=[]
    hout=np.linspace(0,.7,57)
    for h in hout:
        s=Geom(scene,float(h),96,32,sites,widths)
        six.append(world.composed_six(s.W,sp(h),s.centers,widths).reshape(96,32,6,3))
    np.savez_compressed('whole-period-matched-torus-after-physical-margin-restoration.npz',six=np.asarray(six),
        phase=hout,controls=control,time_knots=hk,unit_coordinates=chart.grid(96,32),
        sites=sites,widths=widths,current_parent=fields['controls'],target=target,
        accepted_control_history=history,reference_history=targets)
    result=dict(initial=start,accepted_steps=len(history)-1,final=best,independent97=independent,invariants65=inv,
                initial_target=targets[0].tolist(),final_target=target.tolist(),full_slope=ambient_rate(hk,control,widths),
                capped_full_pair_log=cap)
    with open('period-area-constrained-geometry-restoration.json','w') as fp:
        json.dump(dict(result=result,attempts=log),fp)
    print('RESULT '+json.dumps(result,separators=(',',':')))
if __name__=='__main__':main()
