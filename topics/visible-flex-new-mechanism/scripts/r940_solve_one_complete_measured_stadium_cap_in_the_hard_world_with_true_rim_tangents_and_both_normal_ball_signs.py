"""Use one physical spatial pose and rim frames while restoring every measured cap edge.

The full polygonal reference stays fixed in this solve. Short-arc and
receiver tests use the original smooth material arclength and oriented hard
geodesic feet. The directors are not assumed to interpolate over a face.
"""
from pathlib import Path
import argparse,json
import numpy as np
import scipy.linalg as la
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
from r940_couple_the_complete_upper_material_metric_to_both_opposite_balls_positive_stars_and_four_marked_positions import rows,R,unit
from r940_continue_four_complete_registered_cap_meshes_in_their_edge_length_kernel_and_restore_every_material_subface import Cap,lengths
from r940_restore_every_upper_material_rim_subedge_and_fit_one_rigid_placement_to_the_full_hard_receiver import interp
from r940_match_the_true_material_stadium_rim_and_continue_a_whole_cap_from_equal_arcs_to_its_measured_initial_edges import geometry

def dots(a,b):return np.sum(a*b,axis=-1)
def load_state(folder,reflection):
    stage=np.load(next(folder.rglob('measured-material-stage-16.npz')))
    jm=np.load(next(folder.rglob('bent-auxiliary-n16-case35-post-w3-world-material-and-directors.npz')))
    hist=json.loads(next(folder.rglob('complete-rim-and-reference-prices.json')).read_text())
    best=next(z for z in hist[-1]['one_pose_per_orientation'] if z['reflection']==reflection)
    pose=np.array(best['pose']);A=Rotation.from_rotvec(pose[:3]).as_matrix();f=np.array([reflection,1.,1.])
    x=(stage['x']*f)@A.T+pose[3:];n=(jm['n']*f)@A.T
    cap=Cap.__new__(Cap);cap.nv=len(x);cap.faces=stage['faces'];cap.edges=stage['subedges'];cap.wh=stage['gram_whitener']
    cap.ll=stage['lengths'];cap.letters=stage['marks'];cap.x0=x.copy()
    idx=stage['rim_indices'];s=stage['s'];ds=s[1]-s[0];L=ds*len(s)
    feet=np.load(next(folder.rglob('*entire-initial-cap-normal-foot-map-and-terminal-rays.npz')))
    h={k:interp(feet[k],s,L) for k in ('terminal_hard_position','terminal_hard_forward','terminal_hard_normal','hard_hinge_angle','cap_hinge_angle','U')}
    h['terminal_hard_forward']=unit(h['terminal_hard_forward']);h['terminal_hard_normal']=unit(h['terminal_hard_normal'])
    u=np.zeros_like(n)
    chord=unit(np.roll(x[idx],-1,axis=0)-np.roll(x[idx],1,axis=0))
    u[idx]=unit(np.cross(chord,n[idx]))
    if np.median(dots(u[idx],h['terminal_hard_forward']))<0:
        # The reverse spatial orientation changes the co-normal/cross convention.
        handed=-1;u[idx]*=-1
    else:handed=1
    return cap,x,n,u,idx,s,h,set(jm['positive']),handed

def full(cap,x,n,u,idx,b,h,pos,handed,jac):
    G,V,g,old,score=rows(cap,x,n,pos,(1.,1.))
    X=[G];W=[np.cross(n[None,:,:],V).reshape(len(g),-1)];v=[g];stats=dict(old)
    ids=np.arange(len(idx));T=handed*np.cross(n[idx],u[idx])
    def add(name,value,changes):
        value=np.asarray(value);stats[name]=float(value.max());v.append(value)
        if not jac:return
        xx=np.zeros((len(value),len(x),3));ww=np.zeros_like(xx)
        for tags,gx,gr in changes:
            if gx is not None:xx[ids,tags]+=gx
            if gr is not None:ww[ids,tags]+=gr
        X.append(xx.reshape(len(value),-1));W.append(ww.reshape(len(value),-1))
    xi=np.sqrt((1-1.e-6)/(1+1.e-6));p=h['terminal_hard_position'];f=h['terminal_hard_forward']
    nh=h['terminal_hard_normal'];U=h['U'];a=h['hard_hinge_angle'];ap=h['cap_hinge_angle'];z=x[idx]-p
    add('path',lengths(z)-U/xi,[(idx,unit(z),None)])
    add('outward_normal',R*(np.cos(U/(R*xi))-dots(n[idx],nh)),[(idx,None,-R*np.cross(n[idx],nh))])
    add('arrival_turn',R*(np.cos(np.minimum(np.pi,U/(R*xi)+a+ap))-dots(u[idx],f)),[(idx,None,-R*np.cross(u[idx],f))])
    for t,err,moving,label in [(f,a,False,'hard'),(u[idx],ap,True,'cap')]:
        para=dots(t,z);per=z-para[:,None]*t;perunit=unit(per)
        low=R*(np.sin(err+xi*U/R)-np.sin(err));side=R*(np.cos(err)-np.cos(err+U/(R*xi)))
        budget=4*R*(1-np.cos(U/(2*R*xi)))+2*U/xi*np.sin(err/2)+U/xi-U
        d=z-U[:,None]*t
        add(label+'_forward',low-para,[(idx,-t,-np.cross(t,z) if moving else None)])
        add(label+'_side',lengths(per)-side,[(idx,perunit,-para[:,None]*np.cross(t,perunit) if moving else None)])
        add(label+'_shoot',lengths(d)-budget,[(idx,unit(d),-U[:,None]*np.cross(t,unit(d)) if moving else None)])
    for k in (1,2):
        j=np.roll(idx,-k);d=x[j]-x[idx];a=n[idx];m=n[j];dm=m-a
        cs=np.clip(dots(a,m),-1,1);th=np.arccos(cs);sn=np.maximum(np.sqrt(1-cs*cs),1.e-10)
        c=R*np.cos(k*b/(2*R));fw=-2*c*th/sn
        add('flux'+str(k),c*th**2-dots(dm,d),[(idx,dm,np.cross(a,d+fw[:,None]*m)),(j,-dm,np.cross(m,-d+fw[:,None]*a))])
        if k==2:continue
        add('convex_forward',dots(a,d),[(idx,-a,np.cross(a,d)),(j,a,None)])
        add('convex_back',-dots(m,d),[(idx,m,None),(j,-m,-np.cross(m,d))])
        frac=lengths(d);e=unit(d)
        for tangent,tag,side in [(T,idx,'outgoing'),(np.roll(T,-1,axis=0),j,'incoming')]:
            ce=np.clip(dots(tangent,e),-1.,1.);ang=np.arccos(ce);sn=np.maximum(np.sqrt(np.maximum(0,1-ce*ce)),1e-9)
            ed=(tangent-ce[:,None]*e)/frac[:,None];tw=np.cross(tangent,e)
            factor=-R*(1-ce)/sn
            dd=e+factor[:,None]*ed
            add(side+'_length',R*(ang-sn)-b+frac,[(idx,-dd,None),(j,dd,None),(tag,None,factor[:,None]*tw)])
            add(side+'_cone',R*(np.cos(b/(2*R))-ce),[(idx,R*ed,None),(j,-R*ed,None),(tag,None,-R*tw)])
    return (np.vstack(X),np.vstack(W)) if jac else (None,None),np.concatenate(v),stats

def solve(folder,out,sgn,mode):
    cap,x,n,u,idx,s,h,pos,handed=load_state(folder,sgn);b=s[1]-s[0];history=[]
    label='proper' if sgn==1 else 'reflected';best=(np.inf,x.copy(),n.copy(),u.copy())
    for iteration in range(101):
        (gx,gn),g,stats=full(cap,x,n,u,idx,b,h,pos,handed,True)
        worst=max(stats.values())
        if worst<best[0]:best=(worst,x.copy(),n.copy(),u.copy())
        if iteration==100:break
        jmat,_=cap.matrix(x);_,ss,vt=la.svd(jmat,full_matrices=True);rank=np.sum(ss>2.e-9*ss[0]);Z=vt[rank:].T
        J=np.column_stack((gx@Z,gn));active=g>max(-.18,worst-1.0);a=J[active];gg=g[active]
        # The secondary bounded slack cost distinguishes directions with the
        # same worst linear price, without changing the spatial source metric.
        if mode=='maximum':
            aeq=np.column_stack((a,-np.ones(len(a))));obj=np.r_[np.zeros(a.shape[1]),1.]
            bounds=[(-.18,.18)]*Z.shape[1]+[(-.12,.12)]*(3*len(x))+[(None,None)]
            lp=linprog(obj,A_ub=aeq,b_ub=-gg,bounds=bounds,method='highs')
            if not lp.success:raise ValueError(lp.message)
            w=lp.x[:-1]
        else:
            dv=la.lstsq(np.vstack((a,np.eye(a.shape[1])*.34)),np.r_[-np.maximum(gg+.04,0),np.zeros(a.shape[1])],cond=1e-9)[0]
            w=dv/max(1.,np.max(np.abs(dv))/.2)
        dx=(Z@w[:Z.shape[1]]).reshape(-1,3);spin=w[Z.shape[1]:].reshape(-1,3)
        old=worst if mode=='maximum' else np.sum(np.maximum(g+.025,0)**2)
        candidates=[]
        for step in (1.,.5,.22,.09,.035,.012,.004):
            y=cap.correct(x+step*dx)
            gm=cap.report(y)['max_gram']
            if gm>5.e-7:continue
            rot=Rotation.from_rotvec(step*spin);nn=rot.apply(n);uu=rot.apply(u)
            _,gg2,st=full(cap,y,nn,uu,idx,b,h,pos,handed,False)
            value=max(st.values()) if mode=='maximum' else np.sum(np.maximum(gg2+.025,0)**2)
            candidates.append((value,step,y,nn,uu))
        if not candidates:break
        where=int(np.argmin([q[0] for q in candidates]));value,step,y,nn,uu=candidates[where]
        history.append(dict(step=iteration,groups=stats,merit=old,next_merit=float(value),scale=step))
        if value>=old-1.e-9:break
        x,n,u=y,nn,uu
    _,x,n,u=best;_,_,stats=full(cap,x,n,u,idx,b,h,pos,handed,False)
    actual=cap.report(x);pr=dict(label=label,method=mode,iterations=len(history),terminal=stats,actual=actual,
             best_max=best[0],spherical_rim=geometry(x,n,cap,idx,b),history=history)
    file=label+'-'+mode
    np.savez_compressed(out/(file+'-complete-cap-in-hard-world.npz'),x=x,n=n,u=u,rim=idx,s=s,faces=cap.faces,
        marks=cap.letters,relative_whitener=cap.wh,edges=cap.edges,lengths=cap.ll,positive=sorted(pos),handed=handed,**h)
    (out/(file+'-all-measured-residuals.json')).write_text(json.dumps(pr,indent=2))
    print('MEASURED_WHOLE_CAP_WORLD',label,mode,len(history),best[0],stats,actual,flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('--input',type=Path,required=True);ap.add_argument('--out',type=Path,required=True)
    args=ap.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    for reflection in (1,-1):
        for kind in ('maximum','squared'):
            solve(args.input,args.out,reflection,kind)
