"""Close the mean-free translation equations on complete nonplanar latitudes before changing the entire movie."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog

from r939_reduce_all_center_velocities_of_a_family_of_true_material_latitudes_to_three_scalar_unknowns import reduce_centers, recover_centers

import r939_integrate_two_finite_rotations_of_every_latitude_tangent_and_change_the_six_spatial_frame_velocities_of_the_entire_sphere as f

b=f.b
wide=f.wide
BASE=f.NCTRL
CENTER=np.array([-3.78,-1.89,0.,1.89,3.78])
WIDTH=np.array([1.13,1.52,1.62,1.52,1.13])
EXTRA=5*5*3
base_pr=f.pr


def bern(t):
    return np.array([(1-t)**4,4*t*(1-t)**3,6*t*t*(1-t)**2,4*t**3*(1-t),t**4])


def bands(s):
    x=(s[:,None]-CENTER)/WIDTH
    h=np.maximum(0.,1.-x*x)
    return h**4,-8*x*h**3/WIDTH


def velocity(z,t,s,p,second=False):
    c=base_pr(z[:BASE],t,s,p,second)
    coef=(bern(t)@z[BASE:].reshape(5,-1)).reshape(5,3)
    h,hp=bands(s)
    if not second:return c[0]+h@coef,c[1]
    sec,v,w,vp,wp,r,rp,rpp=c
    return sec,v+h@coef,w,vp+hp@coef,wp,r,rp,rpp


def initial_bound(z,p,cx):
    s=np.unique(np.r_[np.linspace(-b.POLE,b.POLE,613),b.ARM,-b.ARM,b.CUT,-b.CUT,p.edges,0.,
                       CENTER-WIDTH,CENTER+WIDTH])
    ws=f.Station(s,b.TAU*(np.arange(101)+.217)/101,p)
    Q=ws.read(z,0.,True)[1][0]
    g,_=f.poses(z,0.,s,p,.018)
    X=(g[:,:3,:3]@Q.transpose(0,2,1)).transpose(0,2,1)+g[:,:3,3][:,None]
    X=X.reshape(-1,3);center=np.array([cx,0.,0.]);best=np.inf
    for j in range(20):
        d=np.linalg.norm(X-center,axis=1);i=np.argmax(d);best=min(best,d[i])
        center+=(X[i]-center)/(9+j)
    row=f.times(z[:BASE],0.);modes=z[:BASE][-6:]
    v=1+sum(np.linalg.norm(row[:,4:7],axis=1))+sum(np.linalg.norm(z[BASE:].reshape(5,5,3)[0],axis=1))
    gv=np.pi/p.mass;ds=.5*(gv*(abs(modes[0])+2*abs(modes[1])+4*abs(modes[2]))+
                3*(abs(modes[4])+abs(modes[5]))/min(wide.WIDTH))
    spin=1/b.R+ds+sum(np.linalg.norm(row[:,7:],axis=1))
    # The t=0 body still has its genuine extra center velocity on all supported radii.
    qs=np.sum(3*abs(row[:,:4])/wide.WIDTH[:,None])
    speed=v+spin*b.A*np.pi/2+np.pi*(1+b.A*qs)/2
    return float(2*(best+speed*np.max(np.diff(s))/2+np.pi*b.A/101)),float(2*best),float(speed)


def edges(p):
    return np.unique(np.r_[-b.POLE,b.POLE,0.,b.ARM,-b.ARM,b.CUT,-b.CUT,p.edges,
                 wide.CENTER-wide.WIDTH,wide.CENTER+wide.WIDTH,CENTER-WIDTH,CENTER+WIDTH])


def volumes(z,p,order):
    a,d=np.polynomial.legendre.leggauss(order);ed=edges(p)
    mid=(ed[:-1]+ed[1:])/2;width=np.diff(ed)/2
    s=(mid[:,None]+width[:,None]*a).ravel();weights=(width[:,None]*d).ravel()
    station=f.Station(s,b.TAU*np.arange(43)/43,p);ans=[]
    for t in (0.,1.):
        Q,V,Qu=station.read(z,t,True)[1][:3]
        v=velocity(z,t,s,p)[0]
        area=.5*b.TAU*np.mean(np.cross(Q,Qu),axis=1)
        integrand=np.sum(v*area,axis=-1)+b.TAU*np.mean(np.sum(Q*np.cross(Qu,V-v[:,None]),axis=-1),axis=1)/3
        sa=b.TAU*np.mean(np.linalg.norm(np.cross(Qu,V),axis=-1),axis=1)
        ans.append([float(weights@integrand),float(weights@sa)])
    return ans


def marks(z,p,phase,dh):
    s=np.unique(np.r_[-b.POLE,b.POLE,np.linspace(-b.CUT,b.CUT,15),wide.CENTER,-b.ARM,b.ARM])
    u=b.TAU*(np.arange(16)+phase)/16
    W=f.Station(s,u,p);dist=[];world=[]
    for t in (0.,1.):
        Q=W.read(z,t,True)[1][0];g,_=f.poses(z,t,s,p,dh)
        xyz=(g[:,:3,:3]@Q.transpose(0,2,1)).transpose(0,2,1)+g[:,:3,3][:,None]
        xyz=xyz.reshape(-1,3);world.append(xyz)
        dist.append(np.linalg.norm(xyz[:,None]-xyz[None],axis=-1))
    delta=dist[1]-dist[0];i,j=np.unravel_index(np.argmax(abs(delta)),delta.shape)
    labels=[[float(s[k//len(u)]),float(u[k%len(u)])] for k in (i,j)]
    return dict(value=float(abs(delta[i,j])/2),sign=int(np.sign(delta[i,j])),labels=labels,
                distances=[float(D[i,j]) for D in dist])


def chordgrad(z,t,p,labels):
    se=np.array([x[0] for x in labels]);ue=np.array([x[1] for x in labels])
    s=np.unique(np.r_[edges(p),np.linspace(-b.POLE,b.POLE,171),se])
    G,_=f.poses(z,t,s,p,.022);R=G[:,:3,:3];C=G[:,:3,3];ii=np.searchsorted(s,se)
    W=f.Station(se,ue,p);take=lambda y:y[1][0][np.arange(2),np.arange(2)]
    Q=take(W.read(z,t,True));Y=C[ii]+(R[ii]@Q[...,None])[...,0];delta=Y[1]-Y[0]
    unit=delta/np.linalg.norm(delta);v,w=velocity(z,t,s,p);grad=np.zeros(len(z))
    for j in range(len(z)):
        h=2e-6;zz=z.copy();zz[j]+=h;vv,ww=velocity(zz,t,s,p)
        dQ=take(W.read(zz,t,True))-Q if j<BASE else np.zeros_like(Q)
        out=[]
        for m,rho in enumerate(se):
            mask=(s>=min(0.,rho))&(s<=max(0.,rho))
            f1=(R@(vv-v)[...,None])[...,0]+np.cross((R@(ww-w)[...,None])[...,0],Y[m]-C)
            out.append(np.sign(rho)*np.trapezoid(f1[mask],s[mask],axis=0)+R[ii[m]]@dQ[m])
        grad[j]=unit@(out[1]-out[0])/h
    return np.linalg.norm(delta),grad


def translated(z,p,times):
    s=np.linspace(-4.80,4.80,39);u=b.TAU*np.arange(31)/31;w=f.Station(s,u,p)
    V=[];E=[];P=[]
    for t in times:
        J=w.read(z,t,True)[1];V.append(J[1]);E.append(J[2]/b.shape(s)[1][:,None,None])
        P.append(velocity(z,t,s,p)[0])
    V=np.asarray(V);E=np.asarray(E);P=np.asarray(P);nt=len(times);sz=3*nt
    offsets=[];diagnostics=[];ranks=[]
    for k in range(len(s)):
        rows=[];rhs=[]
        for t in range(1,nt):
            vn=V[t,k];vo=V[0,k];en=E[t,k];eo=E[0,k]
            n=np.sum(vn*vn,axis=-1);o=np.sum(vo*vo,axis=-1)
            h=np.zeros((2*len(u)+1,sz))
            h[:len(u),3*t:3*t+3]=en;h[:len(u),:3]=-eo
            h[len(u):-1,3*t:3*t+3]=2*(vn-P[t,k]);h[len(u):-1,:3]=-2*(vo-P[0,k])
            h[-1,3*t:3*t+3]=2*P[t,k]*np.sqrt(len(u));h[-1,:3]=-2*P[0,k]*np.sqrt(len(u))
            rows.append(h);rhs.extend(np.r_[np.sum(eo*vo-en*vn,axis=-1),o-o.mean()-n+n.mean(),
                             (o.mean()-n.mean())*np.sqrt(len(u))])
        M=np.vstack(rows);r=np.asarray(rhs)
        q=np.linalg.lstsq(np.vstack([M,.65*np.eye(sz)]),np.r_[r,np.zeros(sz)],rcond=1e-10)[0]
        red=reduce_centers(E[:,k],V[:,k]-P[:,k,None,:]);basis=red["basis"]
        coords=basis.T@(P[0,k]-red["origin"]);sol=recover_centers(red,coords,preferred=P[:,k])
        exact_direction=sol["p"]-P[:,k];length=np.max(np.linalg.norm(exact_direction,axis=1))
        exact_direction=exact_direction/max(1.,length/.12)
        ranks.append(dict(s=float(s[k]),nullity=int(basis.shape[1]),projected_singular=red["projected_singular_values"].tolist(),
                  residual=float(np.linalg.norm(red["linear_residual"])),mixed=float(np.max(abs(sol["mixed_difference"]))),
                  radial=float(np.max(abs(sol["radial_difference"]))),unit=float(red["tangent_unit_error"]),
                  max_mean=float(np.max(np.abs(red["velocity_mean"])))))
        offsets.append(.78*q.reshape(nt,3)+.22*exact_direction);diagnostics.append([float(np.linalg.norm(r)/np.sqrt(len(r))),
                                     float(np.linalg.norm(M@q-r)/np.sqrt(len(r)))])
    X=np.einsum('ta,sb->stab',np.stack([bern(t) for t in times]),bands(s)[0]).reshape(len(s)*nt,25)
    out=np.linalg.lstsq(np.vstack([X,.25*np.eye(25)]),np.vstack([np.array(offsets).reshape(-1,3),np.zeros((25,3))]),
                        rcond=1e-9)[0].reshape(-1)
    ratio=max(1.,np.max(abs(out))/.065)
    return np.r_[np.zeros(BASE),out/ratio],dict(means=np.array(diagnostics).mean(axis=0).tolist(),ranks=ranks)


def solve(z,W,ts,prev,witness):
    I=np.stack([W.read(z,t) for t in ts]);G,ev,V=f.b.comparison(I)
    rs=abs(ev-1).ravel();ordered=np.argsort(rs);idx=np.unique(np.r_[ordered[-970:],ordered[::max(1,len(rs)//500)]])
    tt,ii,sgn=np.unravel_index(idx,ev.shape);q=V[tt,ii,:,sgn];val=ev[tt,ii,sgn]
    sgn=np.sign(val-1);n=len(z);cols=[]
    for j in range(n):
        cc=z.copy();cc[j]+=2e-6;m=np.stack([W.read(cc,t) for t in ts])
        d=m[tt,ii]-I[tt,ii]-val[:,None,None]*((m[0,ii]+m[-1,ii])/2-G[ii])
        cols.append(sgn*np.einsum('ni,nij,nj->n',q,d,q)/2e-6)
    s=witness['sign'];h0,g0=chordgrad(z,0.,W.p,witness['labels']);h1,g1=chordgrad(z,1.,W.p,witness['labels'])
    use=s*(g1-g0)/2
    D=np.stack(cols,axis=1);m=len(idx)
    mat=np.block([[D,np.zeros((m,n)),-np.ones((m,1))],
                [-use[None,:],np.zeros((1,n+1))],
                [np.eye(n),-np.eye(n),np.zeros((n,1))],[-np.eye(n),-np.eye(n),np.zeros((n,1))]])
    bd=[(-.025,.025) if j>=BASE else ((-.033,.033) if j<BASE-6 else (-.043,.043)) for j in range(n)]
    r=linprog(np.r_[np.zeros(n),np.full(n,.0021),1.],A_ub=mat,
              b_ub=np.r_[-rs[idx],s*(h1-h0)/2-.30*prev['D0']-.012,np.zeros(2*n)],
              bounds=bd+[(0,None)]*n+[(0,None)],method='highs')
    if not r.success:raise RuntimeError(r.message)
    return r.x[:n],float(r.x[-1])


def evaluate(z,W,ts,cx,dh,angle=False,volorder=7):
    q=f.check(W,z,ts,cx,dh,angle)
    m=marks(z,W.p,.273,dh)
    v=volumes(z,W.p,volorder)
    q.update(marked=m,volume_area=v,volume_difference=abs(abs(v[1][0])-abs(v[0][0])))
    return q


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2])
    wide.setup(cfg['front']);f.pr=velocity;f.initial_bound=initial_bound
    p=b.Phase(cfg['width'],np.pi);ts=np.linspace(0,1,9);_,cx,_=b.base_budget()
    archived=np.load('previous/recover.npz')['control']
    assert len(archived)==BASE and np.max(abs(CENTER)+WIDTH)<b.CUT
    z=np.r_[archived,np.zeros(EXTRA)];wd=f.layout(*cfg['guard'],.273,p)
    prev=evaluate(z,wd,ts,cx,.024);result=dict(initial=prev,steps=[],source_controls=BASE,translation_controls=EXTRA)
    def save():
        (out/'summary.json').write_text(json.dumps(result,indent=2,default=lambda x:x.item())+'\n')
        np.savez_compressed(out/'recover.npz',control=z,body_times=ts,centers=CENTER,widths=WIDTH)
    def slim(q):return {k:v for k,v in q.items() if k not in ('frames','pole_chords')}
    save();print('CENTER_VOLUME_INITIAL',json.dumps(slim(prev)),flush=True)
    for j in range(cfg['stages']):
        W=f.layout(*cfg['work'],.137+.121*j,p);step,lin=solve(z,W,ts[::2],prev,prev['marked'])
        dp,project=translated(z,p,ts)
        dirs=[('joint',step),('half-project',.72*step+.28*dp),('project',dp)]
        trials=[];pick=None;best=prev['error']
        for name,direc in dirs:
            scales=[1.,.63,.34,.16,.07] if name!='project' else [1.,.45,.16]
            for amp in scales:
                q=z+amp*direc;cur=evaluate(q,wd,ts,cx,.024)
                balls=max(cur['balls']);m=cur['marked']['value'];h=cur['hausdorff']
                ok=bool(cur['curv']*cur['D0']*.1<.998 and balls<2.5e-7 and m>.30*cur['D0']+.003
                        and (h>.006 or cur['volume_difference']>.012))
                trials.append([name,amp,cur['error'],cur['curv'],balls,cur['D0'],m,h,cur['volume_difference'],ok])
                if ok and cur['error']<best-1e-7:best=cur['error'];pick=q,cur,name,amp
        if pick is not None:z,prev=pick[:2]
        row=dict(j=j,begin_linear=lin,local_translation_rms=project,trials=trials,
                 accepted=None if pick is None else pick[2:],controls=z.tolist(),joint=step.tolist(),project=dp.tolist())
        result['steps'].append(row);save()
        print('CENTER_VOLUME_STEP',json.dumps({k:v for k,v in row.items() if k not in ('controls','project','joint','local_translation_rms')},
                  default=lambda x:x.item()),flush=True)
    result['held']=[evaluate(z,f.layout(*ll,sh,p),ts,cx,ds,True,no) for ll,sh,ds,no in
                    zip(cfg['held'],[.228,.488],[.014,.009],[10,15])]
    result['last']=z.tolist();save();print('CENTER_VOLUME_HELD',
               json.dumps([slim(q) for q in result['held']],default=lambda x:x.item()),flush=True)

if __name__=='__main__':main()
