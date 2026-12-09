"""Apply broad and local physical fields and genuine triangular maps outside the whole exact polar component."""
from pathlib import Path
import numpy as np
from scipy.sparse import csr_matrix
from scipy.optimize import linprog
from scipy.interpolate import BSpline
from r940_reduce_the_complete_fixed_metric_by_certified_triangular_shears_outside_its_actual_full_flat_component import shear,price,rows,derivative_margin
from r940_restore_the_soft_exterior_of_the_whole_enlarged_euclidean_polar_component_and_reduce_its_frozen_tensor import seeds,field_columns,delta_field,choose_rows
from r940_continue_the_changed_elliptic_meridians_directly_from_the_true_shoulder_with_focal_support_and_full_angular_metric_cuts import surfaces
from r940_align_two_different_complete_meridian_lengths_at_both_real_arclength_ends import world_rows
from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import J,jvars

def meridian_fields(s,u,y,length):
    corners=np.linspace(.007*length,.95*length,15)
    knots=np.r_[[corners[0]]*3,corners,[corners[-1]]*3]
    eye=np.eye(len(knots)-4);cols=[]
    for i in range(3,len(eye)-3):
        idx=np.flatnonzero((y.v>=knots[i])&(y.v<knots[i+4]))
        yy=J.raw(tuple(q[idx] for q in y.q))
        v,vr,vu,vrr,vru,vuu=yy.q
        f=BSpline(knots,eye[i],3);b0,db,ddb=f(v),f(v,1),f(v,2)
        b=J.raw((b0,db*vr,db*vu,ddb*vr**2+db*vrr,ddb*vr*vu+db*vru,ddb*vu**2+db*vuu))
        _,angle=jvars(s[idx],u[idx])
        for n in range(4):
            a=(2*n+1)*angle;vertical=(2*n)*angle
            for ax,fun in ((0,a.cos()),(1,vertical.cos()),(2,a.sin())):
                cols.append((idx,ax,np.stack((b*fun).q,axis=1)))
    return cols

def collect(restore,obj,previous,L,profile):
    c,gram,v,flat,w,t=restore(obj)
    for a in previous['layers']:c=shear(c,previous['knots'],a)
    return c,w,t.s.copy(),t.u.copy(),t.y,flat

def values(w,c,profile,L,A):
    tang=w[:,1:3];gram=tang@tang.swapaxes(1,2)
    met=price(c,gram,profile,L)[0]
    plus,minus,point,support,area,*_=surfaces(w,9.50,A.A)
    if area.min()<1e-7:raise ArithmeticError('rank of the world field was lost')
    return np.c_[met,plus,minus,point,-support]

def restore_joint(restore,obj,past,L,profile,state):
    c,w,s,u,y,flat=collect(restore,obj,past,L,profile)
    if state is not None:
        cols=meridian_fields(s,u,y,L)+field_columns(s,u,y,.95*L,state['centers'])
        if len(cols)!=len(state['world']):
            raise ArithmeticError('complete saved joint columns are missing')
        w+=delta_field(w.shape,cols,state['world'])
        for layer in state['layers']:
            c=shear(c,state['knots'],layer)
    return c,w,s,u,y,flat

def solve(restore,G,bank,A,k,p,profile,L,out,cfg):
    past=np.load(Path(out).parent/cfg['shear_member'])
    moving=cfg.get('release_polar_pose',False)
    parent=np.load(Path(out).parent/cfg['joint_parent_member']) if moving else None
    banks=[G,bank(245,253,.535),bank(263,271,.459),bank(281,277,.569)]
    if moving:
        from r940_release_the_entire_flat_component_height_and_its_cylindrical_bending_angles_on_the_actual_405th_sphere import PolarMotion
        banks.append(bank(307,293,.627))
    sliding=bool(cfg.get('move_ear_starts',False))
    if sliding:
        from r940_move_the_two_starting_distances_of_the_four_true_developable_ears_on_the_actual_439th_elliptic_sphere import SlidingEarMotion,restore_last_world
        last=np.load(Path(out).parent/cfg['sliding_parent_member'])
        old=np.load(Path(out).parent/cfg['transport_member'])
        banks.append(bank(329,311,.763))
    def baseline(g):
        result=restore_joint(restore,g,past,L,profile,parent)
        return restore_last_world(result,last,k,p,old,L,cfg) if sliding else result
    grid=[baseline(g) for g in banks]
    del banks
    c,w,s,u=[np.concatenate([q[i] for q in grid]) for i in range(4)]
    y=J.raw(tuple(np.concatenate([q[4].q[i] for q in grid]) for i in range(6)))
    flat=np.concatenate([q[5] for q in grid])
    v=values(w,c,profile,L,A)
    if np.max(abs(v[-len(grid[-1][0]):].max(0)-cfg['new_parent']))>3e-9:raise ArithmeticError('the last independent parent did not reproduce')
    knots=past['knots'];nmode=4;nbase=len(knots)-10;keep=[set() for _ in range(6)]
    centers=[];cols=meridian_fields(s,u,y,L);nwide=len(cols);z=np.zeros(nwide);layers=[];hist=[]
    npose=(7 if sliding else 5) if moving else 0
    pose=np.zeros(npose)
    if moving:
        old=np.load(Path(out).parent/cfg['transport_member'])
        def make_motion(ss,uu):
            return SlidingEarMotion(ss,uu,k,p,old,L,cfg,last['polar_pose']) if sliding else PolarMotion(ss,uu,k,p,old,L,cfg)
        motion=make_motion(s,u)
        polar=motion.eval(pose)
        if np.max(abs(polar))>1e-14:
            raise ArithmeticError('zero change of the polar body was not the parent')
        saved_name='sliding-ear-starts-and-joint-exterior-after-world-439.npz' if sliding else 'released-flat-component-and-joint-exterior-after-world-405.npz'
    else:
        saved_name='joint-exterior-physical-and-registration-increments-after-28-layers.npz'
    def save():
        np.savez_compressed(out/saved_name,polar_pose=pose,centers=centers,world=z,wide_count=nwide,knots=knots,layers=np.array(layers),history=np.array(hist))
    for it in range(cfg['iterations']):
        if it in (0,9,22):
            new=seeds(s,u,y.v,v,.95*L,np.ones(len(s),dtype=bool),centers)
            centers.extend(new);nc=field_columns(s,u,y,.95*L,new);cols.extend(nc);z=np.r_[z,np.zeros(len(nc))]
        ids=choose_rows(v,s,u,keep);sel=np.unique(np.concatenate(ids))
        ker=world_rows(w[sel],s[sel],u[sel],A,k,p,A.c)[0]
        tang=w[sel,1:3];gram=tang@tang.swapaxes(1,2);_,lam,vec=price(c[sel],gram,profile,L)
        mat=rows(c[sel],profile,L,gram,knots,nmode)
        for j,i,sign in ((0,1,1),(1,0,-1)):
            e=vec[:,:,i];direction=np.sum(tang*e[:,:,None],axis=1)
            ker[:,j,:,1:3]=2*sign*direction[:,:,None]*e[:,None,:]
        if moving:
            dc=np.stack([motion.eval(pose,sel,d) for d in range(npose)],axis=-1)
            dpole=np.einsum('njai,niad->njd',ker,dc)
            if it==0:
                direction=np.array([.12,.7,-.31,-.54,.29])
                if sliding:direction=np.r_[direction,.037,.0]
                h=1e-5
                vp=values(w[sel]+motion.eval(h*direction,sel),c[sel],profile,L,A)
                vm=values(w[sel]+motion.eval(-h*direction,sel),c[sel],profile,L,A)
                # Match simple actual eigenvalues only; the polar component has an exact double eigenvalue.
                smooth=(abs(lam[:,1]-lam[:,0])>1e-5)&(abs(v[sel,2]+v[sel,3])>1e-5)
                if sliding:smooth &= motion.away_from_seams(sel,pose)
                discrepancy=np.max(abs((vp-vm)[smooth]/(2*h)-(dpole@direction)[smooth]))
                print('POLAR_ACTUAL_COMPLETE_JET_DERIVATIVE',float(discrepancy),flush=True)
                if discrepancy>3e-5:raise ArithmeticError('new physical differential disagrees with actual repricing')
        allrows=[]
        nmat=2*nbase*nmode
        for j,ii in enumerate(ids):
            loc=np.searchsorted(sel,ii);m=np.zeros((len(ii),len(cols)+npose+nmat+2))
            for col,(index,axis,b) in enumerate(cols):
                _,a0,a1=np.intersect1d(ii,index,assume_unique=True,return_indices=True)
                if len(a0):m[a0,col]=np.sum(ker[loc[a0],j,axis]*b[a1],axis=1)
            if moving:m[:,len(cols):len(cols)+npose]=dpole[loc,j]
            if j<2:m[:,len(cols)+npose:-2]=mat[j][loc];m[:,-2]=-1
            if j in (2,3):m[:,-1]=-1
            allrows.append(m)
        pose_bounds=[(-.11,.11),(-.9,.9),(-.6,.6),(-.9,.9),(-.6,.6)] if moving else []
        if sliding:
            pose_bounds += [(max(-.045,-.155-pose[5]),min(.045,.155-pose[5])),(max(-.024,-pose[6]),min(.024,.095-pose[6]))]
        pre=v.max(0);g0=max(pre[:2]);f0=max(pre[2:4])
        repairing=f0>.986
        rhs=np.concatenate([-v[a,j]+(0. if j<2 else (.974 if j<4 else (.999 if j==4 else -.040))) for j,a in enumerate(ids)])
        bounds=[(-.028,.028)]*nwide+[(-.011,.011)]*(len(cols)-nwide)+pose_bounds+[(-.009,.009)]*(nmat//2)+[(-.004,.004)]*(nmat//2)+[(0,None),(0,None if repairing else .008)]
        res=linprog(np.r_[np.zeros(len(cols)+npose+nmat),.10 if repairing else 1.,1. if repairing else 0.],A_ub=csr_matrix(np.vstack(allrows)),b_ub=rhs,bounds=bounds,method='highs-ipm',options={'time_limit':120})
        if not res.success:
            print('NO_JOINT_PROPOSAL',it,res.message,flush=True);break
        dw=res.x[:len(cols)];dh=res.x[len(cols):len(cols)+npose];ds=res.x[len(cols)+npose:-2].reshape(2,nbase,nmode)
        delta=delta_field(w.shape,cols,dw);ok=False
        for mult in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125,.00390625,.001953125,.0009765625):
            co=mult*ds
            if min(derivative_margin(knots,co))<.20:continue
            cc=shear(c,knots,co);ww=w+mult*delta
            if moving:
                proposed_polar=motion.eval(pose+mult*dh)
                ww+=proposed_polar-polar
            vv=values(ww,cc,profile,L,A);q=vv.max(0)
            for j in range(6):keep[j].update(map(int,np.argpartition(vv[:,j],-9)[-9:]))
            if q[4]>.999 or q[5]>-.040:continue
            if repairing:
                if max(q[2:4])>=f0-1e-6 or max(q[:2])>max(g0,cfg['new_parent'][1])+.008:continue
            elif max(q[2:4])>.985 or max(q[:2])>=g0-1e-7:continue
            if moving:
                pose+=mult*dh
                polar=proposed_polar
            c,w,v=cc,ww,vv;z+=mult*dw;layers.append(co);hist.append(q.tolist());save();ok=True
            print('ACTUAL_OUTER_WORLD_AND_SHEAR',len(layers),mult,q.tolist(),pose.tolist(),flush=True);break
        if not ok:
            missing=sum(len(keep[j]-set(map(int,ids[j]))) for j in range(6))
            if not missing:break
    save()
    test=bank(347,337,.693) if sliding else (bank(329,311,.763) if moving else bank(307,293,.627))
    q0,ww,ss,uu,yy,ff=baseline(test)
    cc=meridian_fields(ss,uu,yy,L)+field_columns(ss,uu,yy,.95*L,centers)
    if len(cc)!=len(z):raise ArithmeticError('a final support had no independent samples')
    ww+=delta_field(ww.shape,cc,z)
    if moving:ww+=make_motion(ss,uu).eval(pose)
    for layer in layers:q0=shear(q0,knots,layer)
    vv=values(ww,q0,profile,L,A)
    print('INDEPENDENT_JOINT_EXTERIOR',len(layers),vv.max(0).tolist(),'full_flat',float(abs(vv[ff,:2]).max()),'polar_pose',pose.tolist(),flush=True)
