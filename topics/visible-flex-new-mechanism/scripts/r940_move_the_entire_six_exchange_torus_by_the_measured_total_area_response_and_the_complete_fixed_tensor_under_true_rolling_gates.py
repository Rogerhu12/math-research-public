"""Simultaneous area and whole-tensor response on the curvature-compatible fixed target."""
import json
import math
import time
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
import r940_move_the_returned_six_exchange_torus_worlds_against_one_globally_certified_fixed_curvature_metric as base
RAD=base.RAD;DMAX=base.DMAX
dot,norm=base.dot,base.norm


def area(W,V=None):
    T=W[:,1:3];g=T@T.swapaxes(1,2);rho=np.sqrt(np.linalg.det(g));mass=float(rho.mean())
    if V is None:return mass
    return mass,np.einsum('p,pij,pid,pjdk->k',rho,np.linalg.inv(g),T,V[:,1:3],optimize=True)/rho.sum()


class Centers(base.Locations):
    def __init__(self,F,W,t,p,B):
        self.F0=F;self.clock=t;self.kn=np.linspace(t[0],t[-1],9)
        T=W[:,:,1:3];area_density=norm(np.cross(T[:,:,0],T[:,:,1]));n=np.cross(T[:,:,0],T[:,:,1])/area_density[:,:,None]
        second=np.einsum('tpij,tpj->tpi',W[:,:,3:],n);G=T@T.swapaxes(-1,-2)
        H=np.einsum('tpij,tpij->tp',np.linalg.inv(G),second[:,:,[0,1,1,2]].reshape(*G.shape),optimize=True)
        e=np.linalg.eigvalsh(B[None]@G@B.swapaxes(1,2)[None]);bad=abs(e-1).max(axis=(0,2))
        pressure=(area_density*abs(H)).mean(0);q1=pressure/np.max(pressure);q2=bad/max(bad)
        spread=np.ones(len(p));sel=[]
        for i in range(24):
            k=int(np.argmax(spread*((q1+.05) if i%3 else (q2+.05))));sel.append(k)
            z=(p-p[k]+.5)%1-.5
            spread*=1-np.exp(-((z[:,0]/.083)**2+(z[:,1]/.17)**2))
        self.marks=p[sel];wc=W[:,sel];self.C=wc[:,:,0];n=n[:,sel];v=wc[:,:,1]/norm(wc[:,:,1])[:,:,None];f=np.cross(n,v)
        self.N=n;self.A=np.stack([np.broadcast_to(np.eye(3),(*n.shape[:2],3,3)),v[:,:,:,None]*v[:,:,None,:]-f[:,:,:,None]*f[:,:,None,:],
                                 f[:,:,:,None]*v[:,:,None,:]+v[:,:,:,None]*f[:,:,None,:]],axis=2)
        self.nd=4*len(sel)+6
        self.sym=np.array([np.eye(3),np.diag([1.,-1.,0]),np.diag([.5,.5,-1.]),[[0,1,0],[1,0,0],[0,0,0]],
                           [[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]])


def moving_normals(w,v):
    T=w[:,1:3];a=np.cross(T[:,0],T[:,1]);le=norm(a);n=a/le[:,None]
    vv=np.moveaxis(v,-1,1)
    d=np.cross(vv[:,:,1],T[:,None,1])+np.cross(T[:,None,0],vv[:,:,2])
    dn=(d-n[:,None]*np.einsum('pki,pi->pk',d,n)[:,:,None])/le[:,None,None]
    return n,dn


def remote_row(w,v,i,j,k):
    ids=np.array([i,j]);n,dn=moving_normals(w[ids],v[ids])
    d=w[i,0]-w[j,0];delta=(v[i,0]-v[j,0]).T;l=d@d;dl=2*(delta@d)
    if k<2:
        x=d@n[k];dx=delta@n[k]+dn[k]@d;z=2*RAD*abs(x);dz=2*RAD*np.sign(x)*dx
    else:
        x=d@n.sum(0);dx=delta@n.sum(0)+dn.sum(0)@d
        e=n[0]-n[1];z=2*RAD*abs(x)+RAD**2*(e@e)
        dz=2*RAD*np.sign(x)*dx+2*RAD**2*(dn[0]-dn[1])@e
    return 1-z/l,-dz/l+z*dl/l**2


def summary(world,ts,W,B,C,target,remote=False):
    peaks=[];areas=[];foc=[];far=[];rms=[];bad=[]
    for tm,z in zip(ts,W):
        w=world.deform(z,tm,C);v=B@w[:,1:3];ev=np.linalg.eigvalsh(v@v.swapaxes(1,2));l=np.log(ev)
        peaks.append(float(abs(l).max()));rms.append(float(np.mean(l*l)))
        bad.append(int(np.unravel_index(abs(l).argmax(),l.shape)[0]));areas.append(area(w));foc.append(float(base.shape_data(w)[0].min()))
        if remote:
            far.append(float(base.far_sets(w,2)[0].min()))
    return dict(peak=max(peaks),rms=float(np.sqrt(np.mean(rms))),area_range=[min(areas),max(areas)],area_by_time=areas,
                log_area_error=float(np.max(abs(np.log(np.array(areas)/target)))),focal=min(foc),remote=min(far) if far else None,
                worst_x=bad,worst_t=int(np.argmax(peaks)))


def marks(world,C,s,t,weights):
    X=[world.deform(q,h,C)[:,0] for q,h in zip(s,[0,t])]
    return base.macro(X,weights)


def proposal(world,C,times,ws,bs,main_count,held_net,held_worst,target,marks6,weights):
    nt,nd=C.shape;n=nt*nd;M=[];rhs=[];cones=[]
    def lp(v,g,p,q):
        M.append(-np.r_[g,p,q][None]);rhs.append(np.array([v]));cones.append(clarabel.NonnegativeConeT(1))
    def soc(A,J):
        pack=np.stack([(J[:,0,0]+J[:,1,1])/2,(J[:,0,0]-J[:,1,1])/2,J[:,0,1]])
        M.append(-np.column_stack([pack,np.zeros((3,2))]));rhs.append(base.pack(A));cones.append(clarabel.SecondOrderConeT(3))
    for j,(tm,z,B) in enumerate(zip(times,ws,bs)):
        y=world.deform(z,tm,C);F=y[:,1:3];T=B@F;G=T@T.swapaxes(1,2);e,E=np.linalg.eigh(G);l=np.log(e)
        ix=np.unique(np.r_[np.argsort(abs(l).max(1))[-14:],held_worst[j-main_count] if j>=main_count else []]).astype(int)
        focal,nn=base.shape_data(y);fo=np.argsort(focal)[:6];far,pairs=base.far_sets(y,2)
        if j==0:dia,dmax=base.diameter_pairs(y[:,0],6)
        else:dia=[]
        ids=np.unique(np.r_[ix,fo,np.array([x for _,i,k,mo in pairs for x in (i,k)],dtype=int),
                    np.array(dia,dtype=int).ravel()]).astype(int)
        dct=dict(zip(ids,np.arange(len(ids))));w,v,b=world.deform(z[ids],tm,C,True)
        def lift(g):return np.outer(b,g).ravel()
        for ii in ix:
            i=dct[ii];dt=np.einsum('ij,jdk->kid',B[ii],v[i,1:3])
            for k in (0,1):
                u=E[ii,:,k];dx=2*np.einsum('i,kid,d->k',u,dt,u@T[ii])/e[ii,k]
                for sign in (-1.,1.):lp(-sign*l[ii,k],-sign*lift(dx),0.,1.)
        if j<main_count:
            area_num=0.;darea=np.zeros(nd)
            for chunk in np.array_split(np.arange(len(z)),math.ceil(len(z)/320)):
                zc,vc,bc=world.deform(z[chunk],tm,C,True);a,grad=area(zc,vc)
                area_num+=a*len(chunk);darea+=a*len(chunk)*grad
            darea/=area_num;ar=np.log((area_num/len(z))/target)
            for sign in (-1.,1.):lp(-sign*ar,-sign*lift(darea),1.,0.)
        for ii in fo:
            i=dct[ii];Y=w[i,1:3];gg=Y@Y.T;L=np.linalg.inv(np.linalg.cholesky(gg));nrm,dn=moving_normals(w[i:i+1],v[i:i+1]);nrm=nrm[0];dn=dn[0]
            dY=v[i,1:3].transpose(2,0,1);dg=dY@Y.T+Y@dY.swapaxes(1,2);h=(w[i,3:]@nrm)[[0,1,1,2]].reshape(2,2)
            du=(np.einsum('sdk,d->ks',v[i,3:],nrm)+dn@w[i,3:].T)[:,[0,1,1,2]].reshape(-1,2,2)
            for sg in (-1.,1.):
                dP=L@(dg+sg*RAD*du)@L.T
                soc(L@(gg+sg*RAD*h)@L.T-1.4e-6*np.eye(2),np.einsum('t,kij->tkij',b,dP).reshape(n,2,2))
        for _,aa,bb,k in pairs:
            val,gr=remote_row(w,v,dct[aa],dct[bb],k)
            lp(val-1.e-6,lift(gr),0.,0.)
        for aa,bb in dia:
            i,k=dct[aa],dct[bb];d=w[i,0]-w[k,0];lg=np.linalg.norm(d)
            lp(DMAX-lg,lift(-(d/lg)@(v[i,0]-v[k,0])),0.,0.)
    ys=[];dv=[]
    for tm,mm in zip([0,world.clock[-1]],marks6):
        y,v,b=world.deform(mm,tm,C,True);ys.append(y[:,0]);dv.append((v[:,0],b))
    f=base.macro(ys,weights);a,bb=[q-weights@q for q in ys];l,ss,r=np.linalg.svd((a*weights[:,None]).T@bb)
    Q=l@r;grad=np.zeros(n)
    for y,(d,b) in zip([(a-bb@Q.T)*weights[:,None]/f,(bb-a@Q)*weights[:,None]/f],dv):
        grad+=np.outer(b,np.einsum('pi,pik->k',y,d,optimize=True)).ravel()
    lp(f-.3*DMAX-.001,grad,0.,0.)
    A=sparse.csc_matrix(np.vstack(M));y=np.concatenate(rhs);I=sparse.eye(n+2,format='csc');trust=.004
    bound=np.r_[np.full(n,trust),1.,1.];op=sparse.vstack([A,I,-I],format='csc');rhs=np.r_[y,bound,bound[:-2],0.,0.]
    cones+=[clarabel.NonnegativeConeT(n+2),clarabel.NonnegativeConeT(n+2)]
    par=clarabel.DefaultSettings();par.verbose=False;par.max_iter=90
    Z=clarabel.DefaultSolver(sparse.diags(np.r_[np.full(n,1.8),1e-6,1e-6],format='csc'),
            np.r_[np.zeros(n),1.7,.44],op,rhs,cones,par).solve()
    if str(Z.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(Z.status))
    return np.asarray(Z.x[:-2]).reshape(C.shape),dict(status=str(Z.status),area=float(Z.x[-2]),peak=float(Z.x[-1]),rows=len(rhs))


def main():
    tic=time.monotonic();F,W,t,p,ms,w,replay=base.actual_parent();H,cert=base.certified_target()
    get=lambda n,m,du,dv:(base.parent.chart.grid(n,m)+[du/n,dv/m])%1
    target_est=[]
    for n,m in ((131,69),(257,137),(509,259)):
        pp=get(n,m,.11,.31);num=0.
        for chunk in np.array_split(pp,math.ceil(len(pp)/4000)):num+=np.sqrt(np.linalg.det(H(chunk))).sum()
        target_est.append([n,m,float(num/len(pp))])
    target=target_est[-1][-1]
    B=np.linalg.inv(np.linalg.cholesky(H(p)));world=Centers(F,W,t,p,B);C=np.zeros((len(world.kn),world.nd))
    marks6=[F.six(ti,ms) for ti in (0,t[-1])]
    ts=t[np.unique(np.rint(np.linspace(0,len(t)-1,13)).astype(int))]
    ws=[W[np.argmin(abs(t-z))] for z in ts];primary=np.stack(ws)
    q=get(79,43,.29,.31);V=np.linalg.inv(np.linalg.cholesky(H(q)));tv=np.linspace(0,t[-1],25)
    vz=base.parent.old.sample(F,q,tv)
    g0=summary(world,tv,vz,V,C,target);g=g0;rows=[];history0={}
    old=next(Path('first-world').rglob('fixed-metric-actual-world-step-history.json'))
    history0=json.loads(old.read_text())
    # Bind held worst directly to its own material points and its actual phase.
    active=[0,len(tv)-1,5,11,18];active=sorted(set(active+[g['worst_t']]))
    def merit(r):return 1.7*r['log_area_error']+.44*r['peak']
    for it in range(5):
        bb=[B]*len(ws)+[V]*len(active);newtimes=list(ts)+[tv[j] for j in active]
        dx,model=proposal(world,C,newtimes,ws+[vz[j] for j in active],bb,len(ws),q,[g['worst_x'][j] for j in active],target,marks6,w)
        row=dict(i=it,cone=model,accepted=False,prices=[])
        if dx is None:rows.append(row);break
        for a in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            z=C+a*dx
            if world.map_bound(z)>.50:continue
            h=summary(world,tv,vz,V,z,target)
            if merit(h)>=merit(g)-1e-6 or h['peak']>g0['peak']+.0035 or h['log_area_error']>g['log_area_error']+2e-6 or h['focal']<RAD+1e-5:
                row['prices'].append([a,'held',h['peak'],h['log_area_error'],h['focal']]);continue
            d=base.diameter_pairs(world.deform(W[0],0,z)[:,0])[1];mk=marks(world,z,marks6,t[-1],w)
            rr=min(float(base.far_sets(world.deform(vz[j],tv[j],z),2)[0].min()) for j in range(0,len(tv),3))
            if d>DMAX or mk<.3*DMAX+.001 or rr<RAD+1e-5:
                row['prices'].append([a,'geometry',d,mk,rr]);continue
            row.update(accepted=True,alpha=a,peak=h['peak'],area=h['log_area_error'],D=d,macro=mk,remote=rr)
            C=z;g=h;active=sorted(set(active+[g['worst_t'],int(np.argmax(abs(np.log(np.array(g['area_by_time'])/target))))]));break
        rows.append(row);print('AREA WORLD',it,row,flush=True)
        np.savez_compressed('area-matched-fixed-target-new-physical-control-knots.npz',controls=C,centers=world.C,normals=world.N,
                    matrices=world.A,knots=world.kn,source_clock=t,labels=world.marks)
        Path('true-world-area-and-fixed-gram-line-search.json').write_text(json.dumps(rows))
        if not row['accepted']:break
    true=world.whole(C);qs=get(109,61,.273,.113);ti=np.linspace(0,t[-1],57)
    z=base.parent.old.sample(F,qs,ti);vh=np.linalg.inv(np.linalg.cholesky(H(qs)))
    last=summary(world,ti,z,vh,C,target);start=summary(world,ti,z,vh,C*0,target)
    result=dict(target_area_quadratures=target_est,certified_target_area_lo=float(cert['unscaled_area'][0]*float(base.F(cert['scale_on_metric']))),
           previous_rejected_direction=history0,accepted=sum(r['accepted'] for r in rows),initial=start,actual=last,held=g,
           shape=base.parent.geometry(true,qs,ti,ms,w,ext_n=3),time_seconds=time.monotonic()-tic)
    Path('whole-fixed-target-area-and-torus-world-result.json').write_text(json.dumps(result))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
