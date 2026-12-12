"""Fit actual common plane disks to both changed Hu caps and their variable induced initial metric."""
import json
from pathlib import Path
from fractions import Fraction as Q
import sys

import numpy as np
from scipy.optimize import minimize_scalar

import r940_change_actual_hu_latitude_lengths_at_fixed_annular_area_fractions_and_recheck_the_full_world_metric as parent_law

avg=parent_law.avg
reg=parent_law.reg
pair=parent_law.pair
tau=2*np.pi


def restore(c,parent,make):
    world,orbit,old=parent_law.restore(c,parent,make)
    allrows=json.loads(next(parent.rglob('physical-hu-shape-with-corrected-lengths-at-matched-cumulative-areas.json')).read_text())
    complete=[x for x in allrows['independent'] if x['sections'] and x['sections'][0]['t']==0. and x['sections'][-1]['t']==1.]
    if not complete:raise ValueError('the true changed physical parent must have both endpoints')
    changed=[x for x in complete if x['gain']>0. and np.any(np.asarray(x['coefficients']))]
    if not changed:raise ValueError('the fitted parent must include a genuine physical change')
    # Among the genuinely moved sheets use the resolved quarter step with
    # the lowest measured focal peak; larger steps approach a singular coframe.
    row=min(changed,key=lambda x:max(v['focal'] for v in x['sections']))
    centers=allrows['chord_and_signed_world_disks'];co=np.array(row['coefficients'])
    def position(r,nu,density,t):
        z,_=world(r,nu,density,float(t));v=avg.fitted.clock(float(t))@co
        if np.any(v):
            D=np.concatenate((parent_law.directions(r,z,nu),pair.fields(r,nu,centers,avg)),axis=0)
            z=z+np.einsum('i,ijkd->jkd',v,D)
        return z
    return position,orbit,row


def metrics(z,ref,tube):
    T=z[1:3].transpose(1,0,2);Y=ref[1:3].transpose(1,0,2)
    G=T@T.swapaxes(1,2);target=Y@Y.swapaxes(1,2)
    jac=np.cross(T[:,0],T[:,1]);J=np.linalg.norm(jac,axis=1)
    if min(np.linalg.eigvalsh(target)[:,0])<1e-13 or min(np.linalg.eigvalsh(G)[:,0])<1e-13:
        return np.full(len(J),1e7),np.full(len(J),1e7)
    W=np.linalg.inv(np.linalg.cholesky(target));metric=np.max(abs(np.linalg.eigvalsh(W@G@W.swapaxes(1,2))-1),axis=1)
    B=np.einsum('ipd,pd->pi',z[3:],jac/J[:,None])[:,[0,1,1,2]].reshape(-1,2,2)
    W=np.linalg.inv(np.linalg.cholesky(G));focal=tube*np.max(abs(np.linalg.eigvalsh(W@B@W.swapaxes(1,2))),axis=1)
    return metric,focal


def frame(z,j,r,nu):
    k,a=divmod(j,nu);u=tau*a/nu;ct=np.cos(u);st=np.sin(u)
    return np.stack((ct*z[1,j]-st*z[2,j]/r[k],st*z[1,j]+ct*z[2,j]/r[k]))


def root(G):
    d=np.sqrt(np.linalg.det(G))
    return (G+d*np.eye(2))/np.sqrt(np.trace(G)+2*d)


def sites(bank,r,nu,tube):
    ref=bank[0.];ts=list(bank);allp=avg.repair.cartesian(r,nu)[0]
    high=[]
    for t in ts:
        g,f=metrics(bank[t],ref,tube)
        high.append(np.maximum(g,1.2*(f-1))+.1*(g+f))
    high=np.stack(high);peak=high.max(0);which=high.argmax(0)
    out=[]
    for j in np.argsort(-peak):
        k,ai=divmod(int(j),nu);rc=r[k]
        if not .058<rc<1.008:continue
        tc=float(ts[which[j]]);A=frame(ref,j,r,nu);B=frame(bank[tc],j,r,nu)
        G=A@A.T;H=(G+B@B.T)/2;H*=np.sqrt(np.linalg.det(G)/np.linalg.det(H));H[1,0]=H[0,1]
        # Every real target point of the initial affine patch stays in the ball
        # already forced by the true centered 1.35 equator.
        margin=1.34999-np.linalg.norm(ref[0,j])
        h=min(.235,.87*(rc-.014),.87*(1.046-rc),.96*margin/np.sqrt(np.trace(H)))
        if h<.044:continue
        center=allp[j]
        if any(np.linalg.norm(center-s['center'])<h+s['width']+1e-6 for s in out):continue
        out.append(dict(radius=float(rc),angular_fraction=ai/nu,center=center.tolist(),width=float(h),H=H.tolist(),active_time=tc,
                        initial_affine_ball_upper=float(np.linalg.norm(ref[0,j])+h*np.sqrt(np.linalg.eigvalsh(H)[-1]))))
        if len(out)>=12:break
    if not out:raise ArithmeticError('no safe actual initial disk')
    for i,v in enumerate(out):
        x,y=map(Q,v['center']);h=Q(v['width']);M=[[Q(k) for k in row] for row in v['H']]
        if M[0][0]<=0 or M[0][0]*M[1][1]<=M[0][1]*M[1][0] or M[0][1]!=M[1][0]:
            raise ArithmeticError('nonpositive prescribed common plane metric')
        if not (Q(14,1000)+h)**2<x*x+y*y<(Q(1046,1000)-h)**2:
            raise ArithmeticError('the true plate reaches a protected collar')
        for a in out[:i]:
            xx,yy=map(Q,a['center'])
            if (x-xx)**2+(y-yy)**2<=(h+Q(a['width']))**2:raise ArithmeticError('overlapping physical disk supports')
    return out


def patch(z,r,nu,cart,site,core_fraction=.33):
    H=np.asarray(site['H']);center=np.asarray(site['center']);h=site['width']
    k=avg.true_indices(r,np.array([site['radius']]))[0];a=round(nu*site['angular_fraction'])
    if abs(a-nu*site['angular_fraction'])>1.e-8:raise ArithmeticError('missing true disk center longitude')
    j=int(k*nu+a%nu);T=frame(z,j,r,nu)
    U=root(H)@np.linalg.solve(root(T@T.T),T)
    p=cart[0]-center;dist2=np.sum(p*p,axis=1);ix=np.flatnonzero(dist2<h*h)
    mat=cart[:,ix];P=p[ix]
    # The target disk lies in the old equatorial ball even if the input
    # center is replaced by the exact continuum evaluator on a finer grid.
    cap=1.34999-h*np.sqrt(np.trace(H))
    if cap<=0.:raise ArithmeticError('the guaranteed radial budget vanished')
    fixed=z[0,j]*min(1.,cap/max(1e-30,np.linalg.norm(z[0,j])))
    raw=mat@U;raw[0]=fixed+P@U;delta=raw-z[:,ix]
    lo=(core_fraction*h)**2;den=h*h-lo;u=np.clip((dist2[ix]-lo)/den,0,1)
    w=1-u**3*(10-15*u+6*u*u);wp=-30*u*u*(1-u)**2/den
    wpp=-60*u*(1-u)*(1-2*u)/den**2
    di=2*np.einsum('ipd,pd->ip',mat[1:3],P)
    dij=2*np.einsum('ipd,pd->ip',mat[3:],P)
    chi=np.zeros((6,len(ix)));chi[0]=w;chi[1:3]=wp*di
    for c,(a,b) in enumerate(((1,1),(1,2),(2,2))):
        dij[c]+=2*np.sum(mat[a]*mat[b],axis=1)
        chi[c+3]=wp*dij[c]+wpp*di[a-1]*di[b-1]
    val=delta*w[None,:,None]
    val[1:3]+=chi[1:3,:,None]*delta[0]
    for c,(a,b) in enumerate(((1,1),(1,2),(2,2))):
        val[c+3]+=chi[c+3,:,None]*delta[0]+chi[a,:,None]*delta[b]+chi[b,:,None]*delta[a]
    jj=int(np.flatnonzero(ix==j)[0]);actual=(z[:,ix]+val)[:,jj]
    normal=np.cross(actual[1],actual[2]);normal/=np.linalg.norm(normal)
    berror=float(np.max(abs(actual[3:]@normal)))
    uv=frame_on_center(actual,site)
    gerror=float(np.max(abs(uv@uv.T-H)))
    if max(berror,gerror)>3e-9:raise ArithmeticError(('common actual plane two-jet',berror,gerror))
    return ix,val


def frame_on_center(z,site):
    u=tau*site['angular_fraction'];r=site['radius']
    return np.stack((np.cos(u)*z[1]-np.sin(u)*z[2]/r,np.sin(u)*z[1]+np.cos(u)*z[2]/r))


def choose(work,r,nu,disks,tube):
    cart=avg.repair.cartesian(r,nu);out=[]
    for s in disks:
        rr,v0=patch(work[0.],r,nu,cart,s)
        props=[(z[:,rr],patch(z,r,nu,cart,s)[1]) for z in work.values()]
        def cost(a,dual):
            target=work[0.][:,rr]+a*v0;gmax=fmax=0.
            for z,v in props:
                g,f=metrics(z+a*v,target,tube);gmax=max(gmax,float(g.max()));fmax=max(fmax,float(f.max()))
            return max(gmax,dual*(fmax-1))+.015*(gmax+dual*fmax)
        sol=[]
        for dual in (0.,1.35):
            grid=np.linspace(0,1,13);y=[cost(a,dual) for a in grid];k=int(np.argmin(y))
            lo=grid[max(0,k-1)];hi=grid[min(k+1,len(grid)-1)]
            z=minimize_scalar(lambda a:cost(a,dual),bounds=(lo,hi),method='bounded',options={'xatol':.0025,'maxiter':16})
            a=float(z.x) if z.fun<y[k] else float(grid[k])
            sol.append(dict(gain=a,prior=y[0],selected=cost(a,dual)))
        out.append(sol)
    return out


def run(c,parent,make,geom,saved):
    position,orbit,prev=restore(c,parent,make);steps=3*abs(orbit[0])
    hot=[max(prev['sections'],key=lambda row:row[k])['t'] for k in ('gram','focal','ordinary','opposite','rim')]
    def radii(n):
        q=np.unique(np.r_[saved,reg.rad,np.linspace(.002,1.059,n),np.asarray(c['Plate'].SPANS).ravel()])
        return q[(q>.001)&(q<1.05995)]
    r=radii(67);nu=64
    tw=np.unique(np.rint((steps/3)*np.r_[np.linspace(0,1,7),hot]).astype(int))/(steps/3)
    work={float(t):position(r,nu,113,t) for t in tw}
    disks=sites(work,r,nu,c['tube']);sol=choose(work,r,nu,disks,c['tube']);del work
    wanted=np.array([[z[k]['gain'] for z in sol] for k in (0,1)])
    gains=[np.zeros(len(disks)),np.ones(len(disks)),wanted[0],wanted[1],.5*wanted[1]]
    out=c['out']/'common-affine-cores-on-the-conditioned-hu-worlds-and-their-actual-initial-metrics.json'
    obj=dict(previous_pressure=prev['pressure'],previous_gain=prev['gain'],disks=disks,scalar_costs=sol,independent=[
        dict(coefficients=x.tolist(),sections=[]) for x in gains])
    reg.save(out,obj)
    r=np.unique(np.r_[radii(111),[s['radius'] for s in disks]]);nu=192;cart=avg.repair.cartesian(r,nu)
    ref=position(r,nu,177,0.);initial=[ref.copy() for _ in gains]
    for j,s in enumerate(disks):
        ix,v=patch(ref,r,nu,cart,s)
        for k,g in enumerate(gains):initial[k][:,ix]+=g[j]*v
    times=np.unique(np.rint(steps*np.r_[np.linspace(0,1,13),hot,tw]).astype(int))/steps
    for t in times:
        z=position(r,nu,177,float(t));ys=[z.copy() for _ in gains]
        for j,s in enumerate(disks):
            ix,v=patch(z,r,nu,cart,s)
            for k,g in enumerate(gains):ys[k][:,ix]+=g[j]*v
        for k,Y in enumerate(ys):
            row=parent_law.ang.aligned.inspect(Y,initial[k],r,nu,c['flag'],c['tube'],t==1.)
            row['t']=float(t);row['chord_debts']=pair.edge_data(initial[k],Y,r,nu,c['tube'],avg.shared)[0]
            if t==0.:row['actual_initial_metric_change']=float(metrics(Y,ref,c['tube'])[0].max())
            obj['independent'][k]['sections'].append(row)
        reg.save(out,obj)
    for q in obj['independent']:
        print('COMMON TRUE HU PLANE CORES INCLUDING ACTUAL INITIAL CAP',max(q['coefficients']),q['sections'][0]['actual_initial_metric_change'],
              parent_law.peaks(q['sections']),q['sections'][-1]['signed'],flush=True)
    return obj


if __name__=='__main__':
    base=Path(sys.argv[-1])
    def start(c):
        c['capture_complete_material_jets']=True
        return parent_law.ang.aligned.disks.actual.run(c,base,continuation=run)
    parent_law.ang.aligned.disks.actual.world.main(sys.argv[1:-1],experiment=start)
