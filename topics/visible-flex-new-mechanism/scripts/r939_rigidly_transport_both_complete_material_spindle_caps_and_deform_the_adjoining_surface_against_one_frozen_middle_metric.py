"""Transport both physical spindle caps and their neighbouring surface by finite, compactly supported rigid motions."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r939_evaluate_all_six_material_jets_of_the_portable_five_layout_spindle_from_polar_and_cartesian_control_arrays as portable


import r939_correct_newly_detected_spindle_focal_peaks_by_compact_normal_quadratic_fields_on_the_actual_source_surface as focal

engine=portable.design
tr=engine.tr
# Products of scalar and vector two-jets in the order value, s, u, ss, su, uu.
PRODUCT=(((0,0,1),),((0,1,1),(1,0,1)),((0,2,1),(2,0,1)),
         ((0,3,1),(1,1,2),(3,0,1)),((0,4,1),(1,2,1),(2,1,1),(4,0,1)),
         ((0,5,1),(2,2,2),(5,0,1)))
NF=6
SHAPE=(3,2,NF,6)


def clocks(t):
    z=2*t-1
    return np.array([t*z,4*t*(1-t)*z,4*t*(1-t)*z*z])


def product(a,b):
    return np.stack([sum(k*a[i]*b[j] for i,j,k in terms) for terms in PRODUCT])


def cutoff(j,low,high):
    x=np.clip((j[0]-low)/(high-low),0.,1.)
    p=1-x**3*(10+x*(-15+6*x))
    dp=-30*x*x*(1-x)**2/(high-low)
    ddp=-60*x*(1-x)*(1-2*x)/(high-low)**2
    return np.stack((p,dp*j[1],dp*j[2],dp*j[3]+ddp*j[1]**2,
                     dp*j[4]+ddp*j[1]*j[2],dp*j[5]+ddp*j[2]**2))


def support(s,u,j,p,pole,scale,extent):
    side=(s>=0).astype(int)
    arm=j.copy()
    arm[0]-=p[side]
    dot=lambda x,y: np.einsum('ij,ij->i',x,y)
    radius=np.stack([sum(k*dot(arm[i],arm[l]) for i,l,k in row) for row in PRODUCT])
    theta=np.zeros_like(radius)
    theta[0]=(pole-np.abs(s))/scale
    theta[1]=np.where(side,-1,1)/scale
    g=product(cutoff(theta,.76,4.75),cutoff(radius,.80**2,extent**2))
    complement=-g.copy();complement[0]+=1.
    sleeve=4*product(g,complement)
    basis=[g,sleeve]
    for order in (1,2):
        for phase in (0.,-np.pi/2):
            h=np.zeros_like(g);q=order*u+phase
            h[0]=np.cos(q);h[2]=-order*np.sin(q);h[5]=-order*order*h[0]
            basis.append(product(sleeve,h))
    return side,arm,np.stack(basis,axis=-1)


def skew(v):
    x,y,z=v
    return np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])


def state(ts,coef):
    return np.tensordot(clocks(ts),coef,axes=(0,0))


class Frame:
    def __init__(self,s,u,t,Y,po,no,reference,cfg):
        self.t=float(t);self.j=Y;self.po=po;self.no=no
        self.s=s;self.u=u;self.K=reference
        self.C=tr(np.linalg.inv(np.linalg.cholesky(reference)))
        self.cfg=cfg
        self.update()

    def update(self):
        self.side,self.arm,self.basis=support(self.s,self.u,self.j,self.po,
                    self.cfg['pole'],self.cfg['scale'],self.cfg['extent'])
        self.P=engine.cap.tangent(self.j)
        self.eps=engine.fast_metric(self.j,self.K).max()

    def evaluate(self,coef,linear=False,count=6):
        values=state(self.t,coef)
        if not np.any(values):
            return self.j[:count],self.po,self.no
        delta=np.zeros_like(self.j[:count]);p=self.po.copy();n=self.no.copy()
        for h in (0,1):
            selected=np.flatnonzero(self.side==h)
            A=self.arm[:count,selected];g=self.basis[:count,selected]
            for k,(d,w) in enumerate(zip(values[h,:,:3],values[h,:,3:])):
                if not(np.any(d) or np.any(w)):continue
                R=skew(w) if (k or linear) else Rotation.from_rotvec(w).as_matrix()-np.eye(3)
                v=A@R.T;v[0]+=d
                for i,terms in enumerate(PRODUCT[:count]):
                    delta[i,selected]+=sum(c*g[a,:,k,None]*v[b] for a,b,c in terms)
                if k==0:
                    p[h]+=d;n[h]+=R@self.no[h]
        return self.j[:count]+delta,p,n

    def derivative_rows(self,ids,L):
        """Contract arbitrary physical two-jet covectors with all real pose and sleeve directions at the origin."""
        cols=np.zeros((len(ids),2,NF,6))
        for h in (0,1):
            keep=np.flatnonzero(self.side[ids]==h);v=ids[keep]
            if not len(v):continue
            for i,terms in enumerate(PRODUCT[:L.shape[0]]):
                for a,b,c in terms:
                    g=c*self.basis[a,v,:,None];force=L[i,keep,None,:]
                    if b==0:cols[keep,h,:,:3]+=g*force
                    cols[keep,h,:,3:]+=g*np.cross(self.arm[b,v,None,:],force)
        return (clocks(self.t)[None,:,None,None,None]*cols[:,None]).reshape(len(ids),-1)

    def metric_rows(self,coef,eps,keep,threshold):
        trial,_,_=self.evaluate(coef,True,3)
        dP=engine.cap.tangent(trial)-self.P
        IA=tr(self.P)@self.P+tr(self.P)@dP+tr(dP)@self.P
        rows=[];right=[];highest=-np.inf
        for sign in (-1,1):
            H=sign*IA-(sign+eps)*self.K
            if sign>0:H+=tr(dP)@dP
            e,axis=np.linalg.eigh(tr(self.C)@H@self.C)
            score=e[:,-1];highest=max(highest,float(score.max()))
            idx=np.argsort(score)[-keep:];idx=idx[score[idx]>threshold]
            if not len(idx):continue
            v=(self.C[idx]@axis[idx,:,-1,None])[:,:,0]
            y=2*((sign*self.P[idx]+max(sign,0)*dP[idx])@v[:,:,None])[:,:,0]
            L=np.zeros((3,len(idx),3))
            L[1]=y*v[:,0,None];L[2]=y*v[:,1,None]
            a=self.derivative_rows(idx,L);rows.append(a);right.append(a@coef.ravel()-score[idx])
        return rows,right,highest

    def curvature_rows(self,rbound,nrows):
        values,vec,P,g,N=engine.prev.shape.principal(self.j)
        rows=[];right=[]
        for col,sign in [(0,-1),(1,1)]:
            k=values[:,col];ids=np.argsort(sign*k)[-nrows:]
            v=vec[ids,:,col];p=P[ids];V=(p@v[:,:,None])[:,:,0]
            Xvv=self.j[3,ids]*v[:,0,None]**2+2*self.j[4,ids]*np.prod(v,axis=1)[:,None]+self.j[5,ids]*v[:,1,None]**2
            gamma=np.linalg.solve(g[ids],tr(p)@Xvv[:,:,None])[:,:,0]
            L=np.zeros((6,len(ids),3));normal=N[ids]
            L[1]=-normal*gamma[:,0,None]-2*k[ids,None]*V*v[:,0,None]
            L[2]=-normal*gamma[:,1,None]-2*k[ids,None]*V*v[:,1,None]
            L[3]=normal*v[:,0,None]**2;L[4]=2*normal*np.prod(v,axis=1)[:,None];L[5]=normal*v[:,1,None]**2
            rows.append(sign*self.derivative_rows(ids,L));right.append(rbound-sign*k[ids])
        return rows,right

    def opposed_rows(self,r,keep):
        _,X,N=engine.prev.prev.elastic.balls.frame(self.j,self.po,self.no)
        n=len(self.s)
        if len(X)!=n+2 or np.max(np.abs(X[:n]-self.j[0]))>1e-12 or np.max(np.abs(X[n:]-self.po))>1e-12:
            raise ValueError('unexpected pole order in physical normal array')
        d,j=cKDTree(X-r*N).query(X+r*N,k=2)
        i=np.arange(len(d));take=(j[:,0]==i).astype(int);j=j[i,take];d=d[i,take]
        best=np.argsort(d)[:keep];target=j[best];length=d[best]
        if np.any(length<=1e-13):raise ValueError('coincident opposed ball centres')
        direct=(X[best]+r*N[best]-X[target]+r*N[target])/length[:,None]
        out=np.zeros((len(best),np.prod(SHAPE)))
        for idx,sgn in ((best,1),(target,-1)):
            regular=np.flatnonzero(idx<n)
            if len(regular):
                a=idx[regular];P=self.P[a];V=direct[regular]
                projection=np.linalg.solve(tr(P)@P,tr(P)@V[:,:,None])[:,:,0]
                L=np.stack((-sgn*V,r*N[a]*projection[:,0,None],r*N[a]*projection[:,1,None]))
                out[regular]+=self.derivative_rows(a,L)
            for j0 in np.flatnonzero(idx>=n):
                h=idx[j0]-n
                rel=np.zeros((2,NF,6))
                rel[h,0,:3]=-sgn*direct[j0]
                rel[h,0,3:]=-r*np.cross(N[idx[j0]],direct[j0])
                out[j0]+=(clocks(self.t)[:,None,None,None]*rel).ravel()
        return out,length-2*r

class Layout:
    def __init__(self,z,cfg):
        self.s=z['s'];self.u=z['u'];self.t=z['times'];self.M=z['mapped_material'];self.J=z['label_jac'];self.G=z['fixed_anchor_at_mapped_point']
        K=tr(self.J)@self.G@self.J
        self.frames=[Frame(self.s,self.u,t,j,p,n,k,cfg) for t,j,p,n,k in zip(self.t,z['physical_world'],z['poles'],z['pole_normals'],K)]

    def save(self,path):
        np.savez_compressed(path,s=self.s,u=self.u,times=self.t,physical_world=np.stack([f.j for f in self.frames]),
            mapped_material=self.M,label_jac=self.J,fixed_anchor_at_mapped_point=self.G,
            poles=np.stack([f.po for f in self.frames]),pole_normals=np.stack([f.no for f in self.frames]))


def verify_trial(L,coef,r,with_geometry=True):
    eps=0.;bend=0.;gap=-np.inf
    for f in L.frames:
        j,p,n=f.evaluate(coef,count=6 if with_geometry else 3)
        eps=max(eps,float(engine.fast_metric(j,f.K).max()))
        if with_geometry:
            bend=max(bend,float(np.abs(engine.prev.shape.principal(j)[0]).max()))
            gap=max(gap,float(engine.prev.prev.pair_gap(j,p,n,r)))
    return dict(metric=eps,curvature=bend,opposed=gap)


def apply(L,coef):
    for f in L.frames:
        f.j,f.po,f.no=f.evaluate(coef)
        f.update()


def ninth(model,cfg):
    import r939_move_a_true_cartesian_spindle_field_and_two_forward_labels_against_the_frozen_induced_metric_of_the_six_layout_middle_surface as move
    z=move.seventh(model,{'held':cfg['held']})
    s,u=z['s'],z['u']
    q=np.column_stack((s,u))
    with np.load('old/accepted-field-and-forward-labels.npz') as file:c0=file['controls']
    with np.load('world/accepted-integrable-fields.npz') as file:c1=file['controls']
    fs=[move.field_values(engine.five.outer_basis(model.base,s,u,plan),c) for c,plan in zip((c0,c1),cfg['plans'])]
    Y=[];M=[];J=[];G=[]
    for i,t in enumerate(z['times']):
        Q=q.copy();j=np.broadcast_to(np.eye(2),(len(s),2,2)).copy();y=z['world'][i].copy()
        for f in fs:
            dq,mat=move.labels(f,t)
            Q+=dq;j+=mat-np.eye(2);y+=move.cartesian_deformation(f,t)
        Y.append(y);M.append(Q);J.append(j);G.append(move.spherical_reference(model,Q[:,0],Q[:,1]))
    return Layout(dict(s=s,u=u,times=z['times'],physical_world=Y,mapped_material=np.stack(M),label_jac=np.stack(J),
                fixed_anchor_at_mapped_point=np.stack(G),poles=z['poles'],pole_normals=z['pole_normals']),cfg)


def run(cfg,out):
    model=portable.Spindle('spindle');cfg['pole']=model.pole;cfg['scale']=model.S
    layouts=[Layout(portable.arrays(f'world/complete-seven-field-update-{i}.npz'),cfg) for i in range(8)]
    allframes=[f for L in layouts for f in L.frames]
    report=dict(source=cfg['source_run'],initial=[max(f.eps for f in L.frames) for L in layouts],repairs=[],steps=[],final=[])
    zero=np.zeros(SHAPE);n=zero.size;history=[];best=max(report['initial'])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2)+'\n')
    save();print('POSE_SOURCE_AND_FIXED_REFERENCE',json.dumps(report['initial']),flush=True)
    patches=focal.repair(layouts,engine,cfg,out,report,save)
    np.savez_compressed(out/'accepted-physical-focal-corrections.npz',rows=patches)
    best=max(f.eps for L in layouts for f in L.frames)
    report['after_repair']=[verify_trial(L,zero,cfg['radius']) for L in layouts];save()
    for k in range(cfg['steps']):
        e=best-cfg['improvement_target'];rows=[];right=[]
        for f in allframes:
            if f.t in (0.,.5):continue
            cr,br=f.curvature_rows(cfg['k_design'],cfg['bend_rows'])
            ar,ab=f.opposed_rows(cfg['radius'],cfg['ball_rows'])
            for a,b in [*zip(cr,br),(ar,ab)]:
                rows.append(np.column_stack((a,np.zeros(len(b)))));right.append(b)
        width=np.full(SHAPE,cfg['sleeve_bound']);width[:,:,:1,:]=cfg['pose_bound']
        width[:,:,:,3:]*=cfg['rotation_factor']
        bounds=np.r_[np.stack((-width.ravel(),width.ravel()),axis=1),[[-.12,1.]]]
        candidate=zero;objective=None;best_model=np.inf;chosen=None
        rec=dict(index=k,cuts=[],trials=[]);report['steps'].append(rec)
        for it in range(cfg['exchanges']+1):
            threshold=-np.inf if objective is None else objective+cfg['cut_error']
            peak=-np.inf;new=0
            for f in allframes:
                a,b,val=f.metric_rows(candidate,e,cfg['rays'],threshold)
                peak=max(peak,val)
                for mat,v in zip(a,b):
                    rows.append(np.column_stack((mat,-np.ones(len(v)))));right.append(v);new+=len(v)
            if objective is not None and peak<best_model:
                chosen=candidate.copy();best_model=peak
            rr=dict(iteration=it,worst=peak,added=new,objective=objective)
            rec['cuts'].append(rr);save()
            if it==cfg['exchanges'] or not new:break
            A=np.vstack(rows);b=np.concatenate(right)
            lp=linprog(np.r_[np.zeros(n),1.],A_ub=A,b_ub=b,bounds=bounds,method='highs',options={'time_limit':cfg['seconds']})
            rr.update(status=lp.status,rows=len(b));save()
            if not lp.success:break
            candidate=lp.x[:-1].reshape(SHAPE);objective=float(lp.fun)
            np.savez_compressed(out/'last-model.npz',A=A,b=b,bounds=bounds,candidate=candidate,objective=objective)
        if chosen is None:break
        np.savez_compressed(out/f'new-physical-direction-{k}.npz',coeff=chosen,model=best_model)
        accepted=False
        for alpha in cfg['amplitudes']:
            step=alpha*chosen
            errors=[verify_trial(L,step,cfg['radius'],False)['metric'] for L in layouts]
            rr=dict(amplitude=alpha,errors=errors);rec['trials'].append(rr);save()
            if max(errors)>=best-1e-6:continue
            reads=[];rr['physical']=reads
            for i in (7,5,6,4,3,0,1,2):
                record=verify_trial(layouts[i],step,cfg['radius']);reads.append([i,record]);save()
                if record['curvature']>=cfg['k_accept'] or record['opposed']>0:break
            if len(reads)<8 or any(a['curvature']>=cfg['k_accept'] or a['opposed']>0 for _,a in reads):continue
            for L in layouts:apply(L,step)
            history.append(step);best=max(errors);accepted=True;rr['accepted']=True
            np.savez_compressed(out/'accepted-rigid-cap-and-sleeve-steps.npz',coefficients=np.array(history))
            break
        rec['best']=best;save();print('FINITE_CAP_MOTIONS',json.dumps(rec),flush=True)
        if not accepted:break
    held=ninth(model,cfg);report['held_baseline']=verify_trial(held,zero,cfg['radius'])
    for f in held.frames:
        delta=focal.change(f,patches)
        if np.any(delta):f.j=f.j+delta;f.update()
    for step in history:apply(held,step)
    layouts.append(held)
    for i,L in enumerate(layouts):
        v=verify_trial(L,zero,cfg['radius']);v.update(index=i,times=len(L.t));report['final'].append(v)
        L.save(out/f'complete-physical-cap-update-{i}.npz')
        save();print('TRUE_CAP_LAYOUT',i,json.dumps(v),flush=True)
    from flint import arb,ctx
    ctx.prec=144
    norm=lambda a:sum(arb(float(x))**2 for x in a).sqrt().upper()
    D=arb(cfg['extent_upper']);endpoint_shift=arb(0);pole_shift=arb(0)
    for co in history:
        shifts=[];pole=[]
        for h in (0,1):
            v=co[0,h]
            shifts.append(sum(norm(row[:3])+D*norm(row[3:]) for row in v))
            pole.append(norm(v[0,:3]))
        endpoint_shift+=max(q.upper() for q in shifts)
        pole_shift+=max(q.upper() for q in pole)
    initial_correction=focal.endpoint_bound(patches,0);terminal_correction=focal.endpoint_bound(patches,1)
    d1=arb(cfg['terminal_lower'])-2*(endpoint_shift+terminal_correction)
    d0=arb('7.151795023')+2*initial_correction
    report['directed']=dict(initial_upper=str(d0),terminal_move=str(endpoint_shift+terminal_correction),pole_move=str(pole_shift),initial_focal_move=str(initial_correction),terminal_focal_move=str(terminal_correction),
        terminal_lower=str(d1),image_motion_lower=str((d1-d0)/2),material_lower=str(arb('2.288903162')-pole_shift))
    np.savez_compressed(out/'accepted-rigid-cap-and-sleeve-steps.npz',coefficients=np.array(history).reshape(-1,*SHAPE))
    save();print('PHYSICAL_CAP_ENDPOINTS',json.dumps(report['directed']),flush=True)


if __name__=='__main__':run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
