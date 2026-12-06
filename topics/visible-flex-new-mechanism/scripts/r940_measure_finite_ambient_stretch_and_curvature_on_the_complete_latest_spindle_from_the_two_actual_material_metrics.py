"""Fit spatial tangent stretches and normal bending fields to the actual fully composed endpoint."""
from pathlib import Path
import json
import sys
import time
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r940_combine_the_original_low_shoulder_coefficient_changes_and_the_later_quintic_graph_repairs_on_one_complete_moving_spindle as combined

fit=combined.fit
core=combined.core
repair=combined.repair
read=combined.read_np


def normalized(x):
    return x/np.linalg.norm(x,axis=-1,keepdims=True)


class Field:
    def __init__(self,center,output,direction,radius,degree):
        self.center=np.array(center);self.e=np.array(output);self.v=np.array(direction);self.r=float(radius);self.degree=int(degree)
        if min(self.r,self.center[2]-self.r-.052)<=0 or self.degree not in (1,2):raise ValueError('Invalid free support')
        self.lip=1.0000001*np.linalg.norm(self.e)*np.linalg.norm(self.v)**degree*(1. if degree==1 else 3/16)
    def scalar(self,X):
        y=(X-self.center)/self.r
        ids=np.flatnonzero(np.einsum('ni,ni->n',y,y)<1.)
        y=y[ids];q=1-(y*y).sum(axis=1);v=y@self.v
        d=self.degree;g0=np.broadcast_to(self.v,y.shape) if d==1 else v[:,None]*self.v
        h0=np.zeros((3,3)) if d==1 else np.outer(self.v,self.v)
        p=v if d==1 else v*v/2
        grad=q[:,None]**5*g0-10*(p*q**4)[:,None]*y
        Hess=(q[:,None,None]**5*h0-10*q[:,None,None]**4*(g0[:,:,None]*y[:,None,:]+y[:,:,None]*g0[:,None,:])
              +(80*p*q**3)[:,None,None]*(y[:,:,None]*y[:,None,:])-(10*p*q**4)[:,None,None]*np.eye(3))/self.r
        return ids,self.r*q**5*p,grad,Hess


def field_rows(W,N,G=None):
    T=W[1:3].transpose(1,0,2)
    metric=T@T.transpose(0,2,1);inv=np.linalg.inv(np.linalg.cholesky(metric))
    a=W[3:].transpose(1,0,2);sec=-(a*N[:,None,:]).sum(axis=2)
    II=np.stack([sec[:,[0,1]],sec[:,[1,2]]],axis=1)
    k,vec=np.linalg.eigh(inv@II@inv.transpose(0,2,1))
    V=(vec.transpose(0,2,1)@inv@T)
    if G is None:return k,V,None,None
    inv0=np.linalg.inv(np.linalg.cholesky(G));lam,ev=np.linalg.eigh(inv0@metric@inv0.transpose(0,2,1))
    return k,V,lam-1,ev.transpose(0,2,1)@inv0@T


def transformed(n,fields,c):
    X=abs_upper(n)
    pos=X.copy();J=np.broadcast_to(np.eye(3),(len(X),3,3)).copy();H=np.zeros((len(X),3,3,3))
    for f,a in zip(fields,c,strict=True):
        if not a:continue
        ids,v,grad,h=f.scalar(X)
        pos[ids]+=a*v[:,None]*f.e
        J[ids]+=a*f.e[:,None]*grad[:,None,:]
        H[ids]+=a*f.e[:,None,None]*h[:,None,:,:]
    sign=np.ones_like(X);sign[n[:,2]<0,2]=-1.
    return pos*sign,J*sign[:,:,None]*sign[:,None,:],H*sign[:,:,None,None]*sign[:,None,:,None]*sign[:,None,None,:]


def abs_upper(x):
    a=x.copy();a[:,2]=abs(a[:,2]);return a


def normals(N,J):
    return normalized(np.linalg.solve(J.transpose(0,2,1),N[:,:,None])[:,:,0])


def apply(W,N,fields,c):
    result=np.empty_like(W);unit=np.empty_like(N)
    for lo in range(0,len(N),3072):
        sl=slice(lo,min(len(N),lo+3072));w=W[:,sl]
        X,J,H=transformed(w[0],fields,c);result[0,sl]=X
        result[1:,sl]=np.einsum('nij,pnj->pni',J,w[1:])
        for out,i,j in ((3,1,1),(4,1,2),(5,2,2)):
            result[out,sl]+=np.einsum('nijk,nj,nk->ni',H,w[i],w[j])
        unit[sl]=normals(N[sl],J)
    return result,unit


def geometries(X,N,fields,c):
    pos=[];nu=[]
    for l in range(0,len(X),3072):
        sl=slice(l,l+3072);p,J,_=transformed(X[sl],fields,c);pos.append(p);nu.append(normals(N[sl],J))
    return np.vstack(pos),np.vstack(nu)


def derivatives(F,X,N,k,V,datum,U):
    n=len(X);dk=np.zeros((n,2));dg=None if datum is None else np.zeros((n,2))
    ids,val,g,H=F.scalar(X)
    for h in (0,1):
        v=V[ids,h];ef=N[ids]@F.e
        dk[ids,h]=k[ids,h]*(ef*(g*N[ids]).sum(axis=1)-2*(v@F.e)*(v*g).sum(axis=1))-ef*np.einsum('ni,nij,nj->n',v,H,v)
        if dg is not None:
            u=U[ids,h];dg[ids,h]=2*(u@F.e)*(g*u).sum(axis=1)
    return dk,dg


def add_centers(fields,kind,dataset,scores,directions,ncenters,radii,cover,hard):
    k,V,g,U=dataset['geometry'];X,N=dataset['W'][0],dataset['N']
    order=np.argsort(scores)[::-1];picked=[]
    for i in order[:min(len(order),1400)]:
        C=X[i]
        if C[2]<.054 or any(np.linalg.norm(C-a)<.065 for a in picked):continue
        room=min(C[2]-.0520002,cover[0].query(C)[0]-cover[1]-.0014,hard.query(C)[0]-.0009)
        if room<.014:continue
        h=np.argmax(abs(g[i])) if kind==1 else np.argmax(abs(k[i]))
        v=normalized(U[i,h] if kind==1 else V[i,h])
        e=v if kind==1 else N[i]
        for r in sorted(set(round(min(float(y),.95*room),7) for y in radii)):
            if r<.012:continue
            if any(old.degree==kind and abs(old.r-r)<1e-6 and np.linalg.norm(old.center-C)<.012 and abs(old.v@v)>.96 for old in fields):continue
            fields.append(Field(C,e,v,r,kind))
        picked.append(C)
        if len(picked)==ncenters:break


def ball_linear(measure):
    rows=[]
    for item in measure['signs']:
        for typ in ('ratio_witness','gap_witness'):
            p=item[typ];A=np.array(p['source_point']);B=np.array(p['target_point']);N=np.array(p['normal'])
            rows.append((item['sign'],typ,A,B,N))
    return rows


def candidate(cfg,op,base,parts,hard_geom,cap,area,area_idx,roll,state):
    sh=parts[-1];marked=parts[:-1]
    fields=[]
    for m in marked[-2:]:
        e=np.max(abs(m['geometry'][2]),axis=1)
        add_centers(fields,1,m,e,None,9,[.085,.16,.25],cap,hard_geom)
    for d in [sh,*marked[-2:]]:
        a=np.max(abs(d['geometry'][0]),axis=1)
        add_centers(fields,2,d,a,None,4,[.025,.065,.12],cap,hard_geom)
    if not fields:return None,{}
    # Keep every near-extremal ray across all physical and superseded material
    # charts, and a deterministic background sample in every finite layout.
    sets=[]
    for i,d in enumerate(parts):
        k,V,g,U=d['geometry'];peak=np.max(abs(k),axis=1)
        chosen=np.unique(np.r_[np.argsort(peak)[-80:],np.flatnonzero(peak>max(2.79,peak.max()-.12))[::3],
                               np.arange(0,len(peak),max(1,len(peak)//128))])
        if g is not None:chosen=np.unique(np.r_[chosen,np.argsort(np.max(abs(g),axis=1))[-140:]])
        for f in fields:
            inside=np.flatnonzero(np.linalg.norm(d['W'][0]-f.center,axis=1)<f.r)
            if len(inside):chosen=np.union1d(chosen,inside[np.argsort(peak[inside])[-9:]])
        sets.append(chosen)
    blocks=[];rhs=[];n=len(fields)
    def constrain(value,A,upper,goal):
        a=np.asarray(value).ravel()
        for sg in (-1,1):
            blocks.append(np.column_stack((sg*A.reshape(len(a),n),-np.ones(len(a)) if goal else np.zeros(len(a)))))
            rhs.append(upper-sg*a)
    for i,(d,idx) in enumerate(zip(parts,sets,strict=True)):
        k,V,g,U=d['geometry'];g=None if g is None else g[idx];U=None if U is None else U[idx]
        di=[derivatives(f,d['W'][0,idx],d['N'][idx],k[idx],V[idx],g,U) for f in fields]
        K0=float(np.max(abs(k)))
        constrain(k[idx],np.stack([z[0] for z in di],axis=-1),K0+.00022,False)
        if g is not None:
            act=i in (len(marked)-2,len(marked)-1)
            ceiling=max(base['g'][-2:]) if act else base['g'][i]+.00012
            constrain(g,np.stack([z[1] for z in di],axis=-1),ceiling,act)
    # The original curved and direct area rules are differentiated separately on
    # their true nodes. A shared additive error is deliberately not assumed.
    sw=sh['W'][:,area_idx];sn=sh['N'][area_idx];step=.00012
    ja=[]
    for f in fields:
        w1,_=apply(sw,sn,[f],[step]);w2,_=apply(sw,sn,[f],[-step])
        ja.append((area(w1)-area(w2))/(2*step))
    ja=np.array(ja).T
    for sg in (-1,1):
        blocks.append(np.column_stack((sg*ja*1e5,np.zeros(2))));rhs.append(np.full(2,cfg['area_model_change']*1e5))
    # Derivatives of the two measured ordered-pair extrema involve both actual
    # points and the source normal. Reflections are applied before differencing.
    for sg,typ,A,B,N in ball_linear(roll):
        d=B-A;norm2=d@d;r=cfg['radius']
        if norm2<1.e-8*(1.-1e-10):raise ArithmeticError('Malformed ordered witness')
        grad=[]
        for f in fields:
            X=np.stack([A,B]);P,J,_=transformed(X,[f],[1.])
            delta=(P[1]-B)-(P[0]-A);jac=J[0]-np.eye(3);dN=-(jac.T@N-N*(N@jac.T@N))
            if typ=='ratio_witness':
                v=2*sg*(dN@d+N@delta)/norm2-4*sg*(N@d)*(d@delta)/norm2**2
            else:
                direction=d-sg*r*N;v=-(direction@(delta-sg*r*dN))/np.linalg.norm(direction)
            grad.append(v)
        blocks.append(np.r_[grad,0.][None,:]);rhs.append(np.array([.00016 if typ=='ratio_witness' else 3.e-7]))
    A=np.vstack(blocks);b=np.concatenate(rhs);sizes=np.array([f.lip for f in fields])
    # Use split nonnegative variables so the norm of the entire finite spatial
    # displacement derivative stays below the same scalar budget everywhere.
    AA=np.column_stack((A[:,:n],-A[:,:n],A[:,-1]))
    AA=np.vstack([AA,np.r_[sizes,sizes,0.]])
    bb=np.r_[b,cfg['global_lip_budget']]
    res=linprog(np.r_[np.zeros(2*n),1.],A_ub=AA,b_ub=bb,bounds=[(0,.075)]*(2*n)+[(-.18,0.)],method='highs')
    meta=dict(columns=n,rows=len(b),supports=[list(map(float,f.center)) for f in fields],maximum_raw_g=max(base['g'][-2:]),success=bool(res.success),status=res.message)
    if not res.success:return None,meta
    z=res.x[:n]-res.x[n:2*n];meta['predicted_decrease']=-float(res.x[-1]);meta['global_bound']=float(sizes@abs(z))
    if meta['predicted_decrease']<=1e-6 or meta['global_bound']>cfg['global_lip_budget']+1e-8:return None,meta
    return (fields,z),meta


def main(cfg,src,out):
    start=time.perf_counter();log=[]
    def emit(tag,**kw):
        row=dict(event=tag,seconds=time.perf_counter()-start,**kw);log.append(row)
        (out/'summary.json').write_text(json.dumps(log,allow_nan=False))
        print('REGISTERED_TERMINAL_STRETCH_CURVATURE',json.dumps(row,allow_nan=False),flush=True)
    pc=json.loads((Path(__file__).resolve().parents[1]/cfg['physical_config']).read_text())
    M=combined.Movie(pc,src);j=8;t=M.ts[j]
    H=M.hard(t);P,rem=M.clearance(H[:2],1.49,.723,192,29);cover=(cKDTree(P),rem);hard=cKDTree(H[0])
    sh=read(src/'accepted-combined-shell-and-area-8.npz')
    D=[read(src/f'accepted-combined-registered-world-8-{i}.npz') for i in range(8)]
    mesh=[read(src/f'accepted-combined-closed-mesh-8-{i}.npz') for i in range(8)]
    refs=[]
    for i in range(8):
        ref=read(src/cfg['reference'][i%2])
        refs.append(dict(lower=ref['CR'],upper=ref['P1'],pl=combined.legacy.area.pl(ref['X'],ref['F'])))
    q,_,_,_,_,area=combined.measured.input_mesh(src,j);idx={tuple(a):i for i,a in enumerate(sh['coordinate'])}
    ai=np.array([idx[tuple(a)] for a in q])
    roll=json.loads((src/'combined-full-oriented-rolling-8-1.0.json').read_text())
    for d in D+[sh]:
        d['geometry']=field_rows(d['W'],d['N'],d.get('reference_G'))
        if np.max(abs(d['K']-d['geometry'][0]))>1.e-6:raise ArithmeticError('Saved curvature orientation changed')
    def measures(DD,S,SM,RR):
        k,g,ar=combined.legacy.old.diag(DD)
        return dict(K=k.tolist(),g=g.tolist(),areas=ar.tolist(),shell=float(abs(S['K']).max()),bare_area=area(S['W'][:,ai]).tolist(),
                    pl=[float(combined.legacy.area.pl(m['X'],m['F'])/r['pl']-1) for m,r in zip(SM,refs,strict=True)],
                    inv=[r['maximum_inverse_radius'] for r in RR['signs']],gap=[r['maximum_penetration'] for r in RR['signs']])
    pp,nn=fit.oriented_data(D,sh,H[:2]);mask=np.array([1.,1.,-1.])
    P0=np.vstack([pp,pp*mask]);N0=np.vstack([nn,nn*mask])
    if len(P0)!=roll['points']:raise ArithmeticError('The true donor cloud changed its original length')
    for qroll in roll['signs']:
        for key in ('ratio_witness','gap_witness'):
            wr=qroll[key];a=wr['source'];b=wr['target']
            if max(np.max(abs(P0[a]-wr['source_point'])),np.max(abs(P0[b]-wr['target_point'])),np.max(abs(N0[a]-wr['normal'])))>1.e-8:
                raise ArithmeticError('A complete ordered-pair witness changed location')
    baseline=measures(D,sh,mesh,roll);emit('baseline',measure=baseline)
    update,meta=candidate(cfg,None,baseline,D+[sh],hard,cover,area,ai,roll,None)
    emit('finite_model',**meta)
    if update is None:return
    fields,z=update
    roller=combined.measured.rolling.RollingPairs()
    for alpha in (1.,.62,.36,.18,.08,.035):
        c=alpha*z;new=[]
        for d in D+[sh]:
            w,n=apply(d['W'],d['N'],fields,c)
            v=fit.replace_data({k:x for k,x in d.items() if k!='geometry'},w)
            if np.min(np.sum(n*v['N'],axis=1))<.999999999:raise ArithmeticError('Two normal constructions disagree')
            new.append(v)
        DD=new[:-1];S=new[-1]
        mnew=[]
        for m in mesh:
            x,n=geometries(m['X'],m['N'],fields,c);mnew.append(dict(m,X=x,N=n))
        pp,nn=fit.oriented_data(DD,S,H[:2]);mask=np.array([1.,1.,-1.])
        rr=roller.read(np.vstack([pp,pp*mask]),np.vstack([nn,nn*mask]),cfg['radius'])
        vals=measures(DD,S,mnew,rr);reasons=[]
        if any(a>=b-1.e-6 for a,b in zip(vals['g'][-2:],baseline['g'][-2:])):reasons.append('current_metric')
        for k,tol,ab in [('shell',.00025,False),('K',.00025,False),('g',.0002,False),('areas',6.e-6,True),('bare_area',1.5e-6,True),
                         ('pl',5.e-6,True),('inv',.00065,False),('gap',1.6e-6,False)]:
            now=np.array(vals[k]);beg=np.array(baseline[k])
            if ab:now=abs(now);beg=abs(beg)
            if np.any(now>beg+tol):reasons.append(k)
        if not reasons:
            sys_new=core.old.middle.systems([(m['X'],m['N'],m['F']) for m in mnew],refs,cfg['loads'])
            vals['spectra']=[float(max(v['ratios'])) for v in sys_new]
            if np.any(np.array(vals['spectra'])>np.array([max(m['ratios']) for m in mesh])+.00012):reasons.append('closed_spectrum')
        emit('physical_trial',amplitude=alpha,measure=vals,rejected=reasons)
        if reasons:continue
        for i,d in enumerate(DD):np.savez_compressed(out/f'accepted-spatial-metric-and-curvature-terminal-8-{i}.npz',**d)
        np.savez_compressed(out/'accepted-spatial-metric-and-curvature-bare-shell-8.npz',**S)
        np.savez_compressed(out/'accepted-spatial-metric-and-curvature-fields-8.npz',center=[f.center for f in fields],axis=[f.e for f in fields],direction=[f.v for f in fields],radius=[f.r for f in fields],degree=[f.degree for f in fields],co=c,time=t)
        for i,d in enumerate(sys_new):np.savez_compressed(out/f'accepted-spatial-metric-and-curvature-closed-8-{i}.npz',**d)
        (out/'actual-terminal-metric-and-curvature-rolling.json').write_text(json.dumps(rr,allow_nan=False))
        return


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]),Path(sys.argv[3]))
