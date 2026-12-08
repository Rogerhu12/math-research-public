"""Advance a genuine whole torus using the full harmonic area pressure and the true two-tensor."""
import json
import math
from pathlib import Path
import time
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import clarabel
import r940_evaluate_all_six_jets_of_genuine_local_world_area_corrections_on_the_thick_rational_torus as phys
import r940_measure_the_complete_rational_torus_gram_in_both_moving_harmonic_charts_under_the_actual_world_area_correction as atlas

def coeff_at(controls,t):
    return np.array([np.interp(t,np.linspace(0,1,len(controls)),a) for a in controls.T])


class Scene:
    def __init__(self,body,h,n,m,keep):
        self.body=body;self.phase=body.phase(h);self.shape=(n,m);self.h=h;self.W=None;self.V=None
        if keep:self.W,self.V=body.jets(self.phase,phys.grid(n,m))
    def at(self,controls,derivative=False):
        if self.W is None:w,v=self.body.jets(self.phase,phys.grid(*self.shape))
        else:w,v=self.W,self.V
        raw=w+np.einsum('pijk,k->pij',v,controls,optimize=True)
        if not derivative:
            norm,self.scale=phys.normalize(raw,v)
            return norm,None
        norm,dw,self.scale=phys.normalize(raw,v,True)
        return norm,dw
    def world(self,coords,c):
        W,V=self.body.jets(self.phase,coords)
        return (W+np.einsum('pijk,k->pij',V,c,optimize=True))*self.scale


def wvalue(scene,p,c):return scene.world(p,c)


def active(W,groups,diameter_pair=None):
    ids,i,j=groups
    T=W[ids,1:3];G=T@T.swapaxes(-2,-1);n=phys.spin(W)
    e=np.einsum('qid,qd->qi',W[ids,3:],n[ids])
    S=np.linalg.solve(G,e[:,[0,1,1,2]].reshape(-1,2,2));a=np.trace(S,axis1=-2,axis2=-1)/2
    b=np.sqrt(np.maximum(a*a-np.linalg.det(S),0))
    out=[1-phys.R*(a+b),1+phys.R*(a-b)]
    d=W[i,0]-W[j,0];ll=np.sum(d*d,axis=1);x=np.sum(d*n[i],axis=1);y=np.sum(d*n[j],axis=1)
    nn=np.sum((n[i]-n[j])**2,axis=1);r=phys.R
    out+= [1-2*r*abs(x)/ll,1-2*r*abs(y)/ll,1-(2*r*abs(x+y)+r*r*nn)/ll]
    if diameter_pair is not None:
        a,b=diameter_pair
        out.append(np.array([phys.D_MAX-np.linalg.norm(W[a,0]-W[b,0])]))
    return np.concatenate(out)


def hodge_rows(o,V):
    v=V[:,1:3];T=o.T.reshape(-1,2,3);rho=o.density.ravel();C=o.C.reshape(-1,2,2)
    inv=o.inverse.reshape(-1,2,2);D=o.D.reshape(-1,2,2)
    dG=np.einsum('pia,pjak->pijk',T,v,optimize=True);dG=dG+dG.swapaxes(1,2)
    tr=.5*np.einsum('pij,pjik->pk',inv,dG,optimize=True)
    dC=tr[:,None,None,:]*C[:,:,:,None]-rho[:,None,None,None]*np.einsum('pij,pjlk,plm->pimk',inv,dG,inv,optimize=True)
    dH=np.einsum('pia,pijk,pjb->abk',D,dC,D,optimize=True)/len(T)
    h=o.H;tr=.5*np.einsum('ij,jik->k',np.linalg.inv(h),dH)
    det=np.sqrt(np.linalg.det(h))
    return np.array([np.log(h[0,0]/det),h[0,1]/det]),np.stack([dH[0,0]/h[0,0]-tr,(dH[0,1]-tr*h[0,1])/det])


def physical(scenes,coeff,shifts=None,derivative=False,complete=False,archive=False):
    rr=[];V=[];W=[];groups=[];periods=[];states=[]
    for s in scenes:
        c=coeff_at(coeff,s.h);w,v=s.at(c,derivative=derivative)
        d,g=phys.geometry(w)
        o=phys.harmonic.Periods(w[:,1:3].reshape(*s.shape,2,3))
        W.append(w);V.append(v);rr.append(d);groups.append(g);periods.append(o);states.append(c)
    if shifts is None:
        shifts=atlas.shared_shift(periods)
        lab=atlas.lift(periods[0],phys.ANCHORS)
        init=scenes[0].world(phys.ANCHORS,states[0])[:,0]
        first=np.linalg.norm(init[1]-init[0])
        axis=np.linspace(-.035,.035,15)
        offsets=np.stack(np.meshgrid(axis,axis,indexing='ij'),axis=-1).reshape(-1,2)
        goals=(lab[None]+shifts[-1]+offsets[:,None]).reshape(-1,2)
        cp,_,_=atlas.inverse(periods[-1],goals)
        xx=scenes[-1].world(cp,states[-1])[:,0].reshape(-1,2,3)
        gap=(np.linalg.norm(xx[:,1]-xx[:,0],axis=1)-first)/2
        good=gap>.3*phys.D_MAX+.01
        j=np.argmin(np.where(good,np.sum(offsets**2,axis=1),np.inf)) if good.any() else np.argmax(gap)
        wave=np.array([s.h**2*(3-2*s.h) for s in scenes])
        shifts+=wave[:,None]*offsets[j]
    elif len(shifts)!=len(scenes):
        shifts=np.array([[np.interp(s.h,np.linspace(0,1,len(shifts)),y) for y in shifts.T] for s in scenes])
    h=sum(o.H for o in periods)/len(periods);e,u=np.linalg.eigh(h);white=(u*(e**-.5))@u.T
    ks=phys.harmonic.modes(8)
    rep,loads,_=phys.harmonic.stress(periods,ks,phys.TARGET_AREA,white,-shifts,loads=derivative)
    da,dia=phys.diameter(W[0]);dt,dat=phys.diameter(W[-1])
    marks=[s.world(phys.ANCHORS,states[j])[:,0] for j,s in enumerate(scenes) if j in (0,len(scenes)-1)]
    md=(np.linalg.norm(marks[1][0]-marks[1][1])-np.linalg.norm(marks[0][0]-marks[0][1]))/2
    summary=dict(J=rep['J'],moment_max=rep['moment_max'],Hmax=rep['period_max'],
        initial_D=da,terminal_D=dt,ordinary=min(d['ordinary'] for d in rr),
        opposite=min(d['opposite'] for d in rr),focal=min(d['focal'] for d in rr),
        original_mark_half_difference=float(md),diameter_half_change=float((dt-da)/2))
    if complete:summary['whole_gram']=atlas.complete(scenes,states,periods,shifts,wvalue)
    if archive:
        fields=np.stack([atlas.coefficients(o) for o in periods])
        summary['dyadic_closed_chart']=atlas.certify(fields)
        np.savez_compressed('actual-fixed-dyadic-harmonic-material-charts-on-all-33-stations.npz',
            coefficients=fields,unit=atlas.UNIT,shifts=shifts,phase=np.array([s.h for s in scenes]))
    if not derivative:return summary,None,shifts
    nd=len(states[0]);nt=len(scenes);hrows=[];hz=[];zr=[];gb=[];grad=[]
    for j,(s,w,v,g,o) in enumerate(zip(scenes,W,V,groups,periods)):
        v0=active(w,g,dia if j==0 else None)
        d=np.zeros((len(v0),nd))
        for k in range(nd):
            # The last basis vector has size around 1e-4, so its step is scaled separately.
            hh=1.e-5 if k!=nd-1 else 1.e-2
            d[:,k]=(active(w+hh*v[:,:,:,k],g,dia if j==0 else None)
                -active(w-hh*v[:,:,:,k],g,dia if j==0 else None))/(2*hh)
        block=np.zeros((len(v0),nt*nd));block[:,j*nd:(j+1)*nd]=d
        zr.append(block);gb.extend(v0)
        hzj,hj=hodge_rows(o,v);hz.append(hzj)
        br=np.zeros((2,nt*nd));br[:,j*nd:(j+1)*nd]=hj;hrows.append(br)
        grad.extend(np.einsum('pia,piak->k',loads[j].reshape(-1,2,3),v[:,1:3],optimize=True))
    return summary,(np.concatenate(zr),np.array(gb),np.array(hrows),np.array(hz),np.array(grad)),shifts


def step_pack(data,controls,rad,repair):
    J,g,H,h,gradient=data
    nt,nd=controls.shape;dim=nt*nd;g=np.asarray(g)
    # Use the same physical targets for the entire time range; only the initial diameter is bounded.
    m=min(g.min(),0.);buffer=.000015 if repair else .000004
    lo=np.minimum(np.maximum(-g+buffer,-.025),.04)
    active_constraints=lo>-.024
    J=J[active_constraints];lo=lo[active_constraints]
    scale=np.ones((nt,nd));scale[:,-1]=1200.;sc=scale.ravel()
    A=-J*sc;upper=-lo
    H=(H-H.mean(0)).reshape(-1,dim);h=(h-h.mean(0)).ravel()
    hbound=.00020 if repair else .000070
    A=np.vstack([A,H*sc,-H*sc])
    upper=np.r_[upper,hbound-h,hbound+h]
    R=np.eye(dim)
    s0=np.ravel_multi_index((np.arange(nt-1)[:,None],np.arange(nd)[None,:]),(nt,nd))
    for a in s0.ravel():
        b=a+nd
        R[a,a]+=.65;R[b,b]+=.65;R[a,b]-=.65;R[b,a]-=.65
    # Allow a shared slack only for an actual initial infeasibility, and report it.
    I=sparse.eye(dim,format='csc')
    mat=sparse.vstack([sparse.hstack([sparse.csc_matrix(A),-np.ones((len(A),1))]),
        sparse.hstack([I,sparse.csc_matrix((dim,1))]),sparse.hstack([-I,sparse.csc_matrix((dim,1))]),
        sparse.csr_matrix(([-1.],([0],[dim])),shape=(1,dim+1))],format='csc')
    P=sparse.block_diag([R*(2./rad),sparse.csc_matrix([[100.]])],format='csc')
    load=gradient*sc;gn=max(abs(load).max(),1e-14)
    q=np.r_[load/gn*(.02 if repair else 1.),1.e4]
    tr=np.full((nt,nd),rad);tr[:,-1]=min(rad,1.5/1200)
    upper=np.r_[upper,tr.ravel(),tr.ravel(),0.]
    settings=clarabel.DefaultSettings();settings.verbose=False;settings.max_iter=100
    sol=clarabel.DefaultSolver(P,q,mat,upper,[clarabel.NonnegativeConeT(len(upper))],settings).solve()
    if str(sol.status) not in ('Solved','AlmostSolved'):raise RuntimeError('physical cone '+str(sol.status))
    return (np.array(sol.x[:-1])*sc).reshape(nt,nd),dict(status=str(sol.status),slack=float(sol.x[-1]),gradient_norm=gn,
        min_active_before=float(g.min()),active=int(active_constraints.sum()))


def margins(x):
    registered=(x['whole_gram']['registered_half_difference']-.3*phys.D_MAX) if 'whole_gram' in x else 100
    return min(registered,x['focal']-phys.R,x['ordinary']-phys.R,x['opposite']-phys.R,
        phys.D_MAX-x['initial_D'],x['original_mark_half_difference']-.3*phys.D_MAX,
        x['diameter_half_change'])


def main():
    tic=time.monotonic();body=phys.Body()
    train=[Scene(body,h,49,27,True) for h in np.linspace(0,1,9)]
    medium=[Scene(body,h,65,33,False) for h in np.linspace(0,1,17)]
    controls=np.zeros((9,body.nd));history=[];accepted=0;shifts=None
    initial,_,shifts=physical(train,controls,complete=True)
    initial_hold,_,_=physical(medium,controls,shifts,complete=True)
    final_hold=initial_hold
    for it in range(8):
        old,pack,_=physical(train,controls,shifts,derivative=True)
        repair=min(margins(old),margins(final_hold))<-3e-5
        direction,diag=step_pack(pack,controls,.035*(1 if it<4 else .7),repair)
        entry=dict(iteration=it,repair=repair,direction=diag,lines=[])
        changed=False
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            trial=controls+alpha*direction
            a,_,_=physical(train,trial,shifts,complete=False)
            m=margins(a);om=margins(old)
            if (repair and m<=om+1.e-7) or (not repair and (m<-4e-6 or a['J']>=old['J']-1e-13)):
                entry['lines'].append([alpha,'train',a]);continue
            b,_,_=physical(medium,trial,shifts,complete=True)
            entry['lines'].append([alpha,'independent',b])
            if repair:
                good=margins(b)>margins(final_hold)+1e-7
            else:
                good=(margins(b)>=-4.e-6 and b['J']<final_hold['J']-1.e-13
                    and b['whole_gram']['max_abs_log']<=final_hold['whole_gram']['max_abs_log']+.0003)
            if good:
                controls=trial;final_hold=b;accepted+=1;changed=True
                np.savez_compressed('complete-harmonic-density-driven-world-and-area-correction-checkpoint.npz',controls=controls,shifts=shifts)
                break
        history.append(entry);print('PHYSICAL DENSITY STEP',it,changed,final_hold,flush=True)
        if not changed:break
    fine=[Scene(body,h,97,49,False) for h in np.linspace(0,1,33)]
    audit,_,_=physical(fine,controls,shifts,complete=True,archive=True)
    # Use the actual stored endpoint affine parameters for an independent exact condition product bound.
    from fractions import Fraction as F
    ed=[]
    for y in (body.parent[0],body.parent[-1]):
        v=sum((F.from_float(float(z))/10**6)**2 for z in y)
        a=math.isqrt((2*v).numerator*10**24//(2*v).denominator)+1
        ed.append(F(a,10**12))
    s=sum(ed);upper=1/(1-s) if s<1 else F(1000)
    result=dict(accepted=accepted,initial_train=initial,initial_validation=initial_hold,
        returned_validation=final_hold,independent_full=audit,directional_micro_affine_condition_product_upper=str(upper),
        directed_micro_affine_below_proven_minimum=bool(upper<F(1002094910,10**9)),
        peak_true_local_world_control=float(abs(controls[:,:-1]).max()),wall_seconds=time.monotonic()-tic)
    np.savez_compressed('complete-harmonic-density-driven-world-and-area-correction.npz',controls=controls,shifts=shifts,
        carrier_phase=np.linspace(0,1,9),previous_micro=body.parent)
    Path('complete-harmonic-density-driven-world-and-area-correction.json').write_text(json.dumps(dict(summary=result,history=history)))
    print('RESULT '+json.dumps(result,separators=(',',':')),flush=True)
if __name__=='__main__':main()
