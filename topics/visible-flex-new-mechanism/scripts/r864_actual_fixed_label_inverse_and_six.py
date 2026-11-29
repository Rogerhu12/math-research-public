"""Degree-guarded lifted physical inverse with all fixed-label world and variation jets."""
import numpy as np
from r859_material_two_jets_with_variations import Jet
from r859_true_material_flow_measurement import SIX,scalar
from r864_physical_harmonic_Gram_and_twist import at
from r864_fixed_conformal_clock_and_radius import eval_piece


def values(space,c,scale,k,p,i=0,j=0,side='right'):
    v,s=np.array([p[0]]),np.array([p[1]])
    z=(space.lifts(v,s,i,j,side)+scale*space.row(v,s,i,j,side)@c)[0]
    return np.array([z[0],z[1]+2*np.pi*k*z[2]])


def jac(space,c,scale,k,p):
    return np.column_stack([values(space,c,scale,k,p,1),values(space,c,scale,k,p,0,1)])


def inverse(space,c,scale,k,phi,target,initial,maxsteps=32):
    goal=np.array([target,phi],float);p=np.asarray(initial,float).copy();floor=np.inf
    for i in range(maxsteps):
        err=values(space,c,scale,k,p)-goal;norm=np.linalg.norm(err,np.inf)
        M=jac(space,c,scale,k,p);det=np.linalg.det(M);floor=min(floor,det)
        if det<=0 or not np.isfinite(det):raise ValueError('unresolved positive physical inverse')
        if norm<=4e-12*max(1.,space.B):return p,dict(residual=float(norm),iterations=i,min_det=float(floor))
        delta=np.linalg.solve(M,err);step=1.
        for j in range(26):
            trial=p-step*delta
            if -3e-15<=trial[0]<=1+3e-15:
                trial[0]=np.clip(trial[0],0,1)
                if np.linalg.norm(values(space,c,scale,k,trial)-goal,np.inf)<norm:
                    p=trial;break
            step*=.5
        else:raise ValueError('actual two-dimensional cylinder inverse could not reduce its residual')
    raise ValueError('actual cylinder inverse iteration limit')


def meridian_preimages(space,c,scale,k,t,phi):
    # Continuation uses both raw coordinates and allows either one to turn.
    ref=space.reference
    B=ref['B'];required=eval_piece(ref['t'],ref['theta_clocks'],np.asarray(t,float))
    point=np.array([0.,float(phi)])
    result=[];seen=[];previous=0.
    for target in required:
        if target<previous:raise ValueError('fixed-label reference coordinates are unordered')
        stack=[(float(target),0)];active=float(previous)
        while stack:
            goal,depth=stack.pop()
            if goal in (0.,B):
                if goal==0.:guess=np.array([0.,phi])
                else:
                    from r861_full_hard_shell_chart import cap_label
                    _,v,_=cap_label(float(phi-2*np.pi*k));guess=np.array([1.,v.value])
            else:
                M=jac(space,c,scale,k,point)
                guess=point+np.linalg.solve(M,[goal-active,0.]);guess[0]=np.clip(guess[0],0,1)
            try:
                nextpoint,status=inverse(space,c,scale,k,phi,goal,guess)
            except (ValueError,np.linalg.LinAlgError):
                if depth>=14 or goal==active:raise
                mid=(goal+active)/2;stack.extend([(goal,depth+1),(mid,depth+1)])
                continue
            point=nextpoint;active=goal;seen.append([float(goal),status])
        previous=float(target);result.append(point.copy())
    return np.asarray(result),seen


def material_jet(space,world,q,c,dc,k,scale,t,phi,p,cols,m,D,side='right'):
    v,s=np.asarray([p[0]]),np.asarray([p[1]])
    def der(i,j):
        b,d=at(space,c,dc,scale,v,s,k,i,j,side)
        return b[0],d[0]
    r=space.reference;B=r['theta_clocks'];knots=r['t'];w=len(cols)
    ht=float(eval_piece(knots,B,t,1));htt=float(eval_piece(knots,B,t,2))
    _,cc=der(0,0)
    vv,dv=der(1,0);ss,ds=der(0,1)
    J=np.column_stack([vv,ss]);Jinv=np.linalg.inv(J)
    if np.linalg.det(J)<=0:raise ValueError('fixed-label world inverse lost orientation')
    P1=Jinv@np.diag([ht,1.]);dh=np.stack([dv,ds],axis=1);dp=-Jinv@cc
    H=np.empty((2,2,2));dlH=np.empty((2,2,2,w));T=np.empty((2,2,2,2))
    for a in range(2):
        for b in range(2):
            j=a+b;H[:,a,b],dlH[:,a,b]=der(2-j,j)
            for z in range(2):
                h=j+z;T[:,a,b,z]=der(3-h,h)[0]
    dJ=dh+np.einsum('iag,gp->iap',H,dp)
    dP1=-np.einsum('ai,ibp,bj->ajp',Jinv,dJ,P1)
    P2=-np.einsum('ai,ibc,bj,ck->ajk',Jinv,H,P1,P1)
    P2[:,0,0]+=Jinv[:,0]*htt
    dH=dlH+np.einsum('iabc,cp->iabp',T,dp)
    br=(np.einsum('iabp,aj,bk->ijkp',dH,P1,P1)+np.einsum('iab,ajp,bk->ijkp',H,dP1,P1)+
        np.einsum('iab,aj,bkp->ijkp',H,P1,dP1)+np.einsum('iap,ajk->ijkp',dJ,P2))
    dP2=-np.einsum('ai,ijkp->ajkp',Jinv,br)
    inputs=[]
    for axis in (0,1):
        data={(0,0,0):p[axis],(1,0,0):P1[axis,0],(0,1,0):P1[axis,1],
              (2,0,0):P2[axis,0,0]/2,(1,1,0):P2[axis,0,1],(0,2,0):P2[axis,1,1]/2}
        if w:
            data.update({(0,0,1):dp[axis],(1,0,1):dP1[axis,0],(0,1,1):dP1[axis,1],
                         (2,0,1):dP2[axis,0,0]/2,(1,1,1):dP2[axis,0,1],(0,2,1):dP2[axis,1,1]/2})
        inputs.append(Jet(coefficients=data))
    field=world.field(*inputs,q,cols,side=side)
    six=np.array([[scalar(z.at(i,j)) for z in field] for i,j in SIX])
    dsix=np.array([[np.broadcast_to(z.at(i,j,1),(w,)) for z in field] for i,j in SIX])
    u=six[1]/m;v=six[2]/D;du=dsix[1]/m;dv=dsix[2]/D
    gram=np.array([u@u-1,u@v,v@v-1])
    return dict(six=six,six_columns=dsix,gram=gram,gram_columns=np.stack((2*u@du,u@dv+v@du,2*v@dv)),
                eta=float(np.max(abs(np.linalg.eigvalsh([[gram[0],gram[1]],[gram[1],gram[2]]])))),
                density_jacobian=float(np.linalg.det(J)),raw=p,raw_J=J,raw_map_first=P1,raw_map_second=P2)
