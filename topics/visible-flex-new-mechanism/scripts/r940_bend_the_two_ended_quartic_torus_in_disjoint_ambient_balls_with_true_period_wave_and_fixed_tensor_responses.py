"""Apply disjoint Cartesian world deformations to the retained two-pole equal-area torus."""
from fractions import Fraction as F
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
from class_reserve import interp
from density_mob import Family
from common_scale_signs_on_the_actual_quartic_torus import MarkedEndpoints
import quartic_endpoint_world_and_witnesses as marks
import physically_correct_the_obstructing_complex_mode_on_the_equal_period_quartic_torus as first
import release_both_endpoint_worlds_of_the_isoperiodic_quartic_movie as previous
import nonconformal_quartic_world_loads as op
from classified_raw_quartic_phase_and_its_original_material_metric import Phase
from both_changed_poles_before_actual_nonconformal_jets import ID,ZIP

OUT='actual_nonconformal_physical_jets_against_the_two_periods_and_harmonic_area_laws.json'
PAR='saved_period_and_spectrum_steps_in_disjoint_world_balls_on_the_quartic_torus.npz'
R=5/16


def select_row(rec,C):
    idx=rec['choice']
    if idx is not None:return idx
    rows=rec['measurements'];ids=[i for i,c in enumerate(C) if np.any(c[0]) and np.any(c[-1])]
    def score(i):
        g=rows[i];cert=g['endpoint_certificate']
        viable=max(g['sampled_required_contacts'])<1 and min(k[1] for k in cert['signed'])>.3 and cert['hausdorff']>0
        ratio=max(np.asarray(g['intrinsic_end'])/np.maximum(rec['original']['intrinsic_end'],1e-8))
        return (not viable,ratio)
    return min(ids,key=score) if ids else 0


def setup(root):
    bound=json.loads((root/'bound_complete_physical_parent.json').read_text())
    if (bound['run'],bound['sha256'])!=(ID,ZIP):raise ArithmeticError('wrong actual physical endpoint movie')
    rec=json.loads((root/previous.OUT).read_text())
    with np.load(root/previous.PAR,allow_pickle=False) as z:
        T=z['times'];C=z['coefficients'];den=int(z['denominator'])
    if den!=first.DEN or not rec['finished'] or len(C)!=len(rec['measurements']):raise ArithmeticError('incomplete physical clocks')
    idx=select_row(rec,C)
    return T,C[idx].copy(),idx,rec['measurements'][idx],np.load(root/'geometry-reserved-canonical-conformal-controls.npz'),Family(root)


def frames(fam,controls,T,C,times,shape):
    ref=None
    for t in times:
        p=interp(t,controls['times'],controls['coeff'])
        s=Phase(fam,float(t),p,shape,ref,keep_raw=True)
        if ref is None:
            if t!=0:raise ArithmeticError('the target is the original first induced metric')
            ref=s.ref
        b=interp(t,T,C/first.DEN)
        yield s,b


def solve(train,times,nodes,base,n,size,trust,mix):
    r=[];cols=[];v=[];rhs=[];nv=n*len(nodes);nr=8
    def add(t,row,extra,cap):
        i=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2))
        w=(t-nodes[i])/(nodes[i+1]-nodes[i]);ix=len(rhs)
        for j,scale in [(i,1-w),(i+1,w)]:
            xx=np.flatnonzero(row!=0);r.extend([ix]*len(xx));cols.extend(j*n+xx);v.extend(scale*row[xx])
        for k,y in extra:r.append(ix);cols.append(nv+k);v.append(y)
        rhs.append(float(cap))
    target=base[0,5:];scaled=np.maximum(np.ptp(base[:,5:],axis=0),[.003,.001,.0004,.002,.002])
    # Slots: spectral maximum, all-time H0/H1, all-time three distribution rows, terminal joint maximum, contact restoration.
    for j,(out,J,sides,geom) in enumerate(train):
        t=times[j]
        for dd,yy in sides:
            for a,b in zip(dd,yy):add(t,a,[(0,-1)],-b)
        for a,b in zip(*geom):add(t,a,[(7,-1)],.998-b)
        for k in range(5):
            gap=(out[5+k]-target[k])/scaled[k]
            a=J[k]/scaled[k]
            for sign in (1,-1):
                add(t,sign*a,[(1+k,-1)],-sign*gap)
                if j==len(train)-1 and k>=2:add(t,sign*a,[(6,-1)],-sign*gap)
    bounds=[(0,0) if j==0 else (-trust if k<size else -trust*.4,trust if k<size else trust*.4)
            for j in range(len(nodes)) for k in range(n)]
    bounds.extend([(0,None)]*7+[(0,.015)])
    obj=np.r_[np.zeros(nv),1.,mix*.75,mix*.75,mix*.25,mix*.25,mix*.25,mix*1.5,8.]
    lp=linprog(obj,A_ub=coo_matrix((v,(r,cols)),shape=(len(rhs),nv+nr)).tocsr(),b_ub=rhs,bounds=bounds,method='highs')
    verdict=dict(status=int(lp.status),message=lp.message,rows=len(rhs),trust=trust,weight=mix)
    if not lp.success:return None,verdict
    verdict['predicted']=lp.x[nv:].tolist()
    return lp.x[:nv].reshape(len(nodes),n),verdict


def budgets(root,whole,C,oldrow):
    M=MarkedEndpoints(root)
    p=[[F(int(v),first.DEN) for v in c] for c in C[[0,-1]]]
    x=[marks.mob(v,p[0]) for v in M.st[0].values()]
    low=max(marks.lower_sqrt(sum((a-b)**2 for a,b in zip(y,z))) for j,y in enumerate(x) for z in x[j+1:])
    low*=F(oldrow['scale_bounds'][0])
    if low<=0:raise ArithmeticError('missing initial diameter lower bound')
    oldS=whole[-1][-1];b=marks.upper_sqrt(sum(y*y for y in p[-1]))
    if oldS*b>=1:raise ArithmeticError('terminal pole intersects raw body')
    maxX=F(oldrow['scale_bounds'][3])*oldS/(1-oldS*b)
    def sizes(c):
        a=[F(int(v),op.DEN) for v in c]
        local=np.array(a[:-5],dtype=object).reshape(-1,3)
        local=max(marks.upper_sqrt(sum(v*v for v in row)) for row in local)
        # Form the exact symmetric matrix from its dyadic coefficients for the directed Frobenius bound.
        m=[[sum(int(op.SHAPE_DIR[k,i,j])*a[-5+k] for k in range(5)) for j in range(3)] for i in range(3)]
        aff=marks.upper_sqrt(sum(v*v for row in m for v in row))
        return local,aff
    def bound(A):
        if np.any(A[0]):raise ArithmeticError('changed initial physical surface')
        local,aff=sizes(A[-1]);h=F(5,16);lip=aff+2*local/h
        sup=[sizes(c) for c in A];a=max(z+2*w/h for w,z in sup);bb=max(8*w/h**2 for w,z in sup)
        if a>=1:return None
        reach=F(oldrow['guaranteed_reach']);reach=reach*(1-a)**2/((1+a)*(1+a+bb*reach))
        move=(local+(aff+lip)*maxX)/(1-lip)
        norm=F(oldrow['D_upper'])
        lowfloat=lambda a:float(np.nextafter(float(a),-np.inf))
        signs=[[int(sg),lowfloat(F(v)-move/low)] for sg,v in oldrow['endpoint_certificate']['signed']]
        image=lowfloat(F(oldrow['endpoint_certificate']['hausdorff'])-move)
        return dict(signed=signs,image=image,guaranteed_reach=lowfloat(reach),D_upper=float(norm),D_lower=lowfloat(low),terminal_motion_upper=float(np.nextafter(float(move),np.inf)),
                    valid=min(v for _,v in signs)>.3 and image>0)
    return bound


def main():
    root=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    T,C,idx,oldrow,controls,fam=setup(root);rho=np.nextafter(oldrow['D_upper']/10,np.inf)
    allbound=budgets(root,first.bounds_for_old_parent(),C,oldrow)
    nodes=np.unique(np.r_[0.,T[::6],1.]);work=np.unique(np.r_[nodes,(nodes[1:]+nodes[:-1])/2,T[::5],T[-1]])
    shape=(35,41);fs=list(frames(fam,controls,T,C,work,shape))
    a,b=fs[0];a1,b1=fs[-1]
    ci=op.choose_centers(op.actual_jets(a,b)[:,0],op.actual_jets(a1,b1)[:,0])
    n=3*len(ci)+len(op.SHAPE_DIR);zero=np.zeros(n);train=[];fd=[]
    for j,(s,pole) in enumerate(fs):
        w=op.World(s,pole,ci,R,s.ref[2],shape,rho);res=w.state(zero,True,False);train.append(res)
        if j in (3,len(fs)//2,len(fs)-1):
            delta=np.cos(.281+np.arange(n)*.713);delta/=np.linalg.norm(delta)
            predicted=res[1]@delta;d=2.**-15
            vr=(w.state(d*delta,False,False)[5:]-w.state(-d*delta,False,False)[5:])/(2*d)
            error=float(max(abs(vr-predicted)));fd.append([s.t,error,predicted.tolist(),vr.tolist()])
            if error>5.e-6*(1+abs(predicted).max()):raise ArithmeticError(('physical finite difference of the five intrinsic rows',fd[-1]))
    del fs
    base=np.array([v[0] for v in train]);plans=[np.zeros((len(nodes),n),np.int64)];ids=['base'];ends=[allbound(plans[0])];lps=[]
    for tr,mu in ((.0015,.02),(.004,.03),(.008,.12),(.009,.006)):
        a,verdict=solve(train,work,nodes,base,n,3*len(ci),tr,mu);lps.append(verdict)
        if a is None:continue
        for gain in (1.,.5,.25,.125):
            v=np.rint(a*gain*op.DEN).astype(np.int64)
            if any(np.array_equal(v,c) for c in plans):continue
            proof=allbound(v)
            if proof is None:continue
            plans.append(v);ids.append([len(lps)-1,gain]);ends.append(proof)
    np.savez_compressed(out/PAR,knots=nodes,directions=plans,centers=ci,denominator=op.DEN,parent_clock=C,parent_idx=idx)
    fine=np.unique(np.r_[T,nodes,(nodes[:-1]+nodes[1:])/2,(np.arange(59)+.617)/59])
    fine_shape=(53,61);ntrain=len(plans);mx=np.zeros((ntrain,10));end0=end1=None
    S=dict(finished=False,parent=ID,reference='fixed first material metric of the original quartic family',parent_idx=idx,centers=ci.tolist(),labels=ids,
           bank=PAR,source_zip=ZIP,endpoint_bounds=ends,derivative_checks=fd,programs=lps,shape=fine_shape,times=len(fine))
    for j,(s,pole) in enumerate(frames(fam,controls,T,C,fine,fine_shape)):
        w=op.World(s,pole,ci,R,s.ref[2],fine_shape,rho)
        y=np.array([w.state(interp(s.t,nodes,v/op.DEN)) for v in plans])
        if j==0:end0=y[:,5:].copy()
        mx[:,:5]=np.maximum(mx[:,:5],y[:,:5]);mx[:,5:]=np.maximum(mx[:,5:],abs(y[:,5:]-end0))
        if j+1==len(fine):end1=abs(y[:,5:]-end0)
        if (j+1)%10==0:
            S.update(progress=j+1,maxima=mx.tolist());(out/OUT).write_text(json.dumps(S))
    valid=[i for i in range(1,ntrain) if ends[i]['valid'] and max(mx[i,2:5])<1 and max(mx[i,:2])<max(mx[0,:2])-1e-9]
    eligible=[i for i in valid if np.max(mx[i,5:7])<5e-4 and np.all(end1[i,2:]<=end1[0,2:]+1e-9)]
    chosen=min(eligible,key=lambda i:max(mx[i,:2]),default=None)
    S.update(finished=True,choice=chosen,geometry_and_metric=valid,end_differences=end1.tolist(),maxima=mx.tolist());(out/OUT).write_text(json.dumps(S))
    best=min(range(1,ntrain),key=lambda i:max(mx[i,:2]),default=0)
    print('nonconformal period-and-wave physical steps on the two-ended quartic',len(plans),idx,len(ci),fine_shape,len(fine),fd,chosen,valid,
          'baseline',mx[0].tolist(),end1[0].tolist(),'best tensor',best,mx[best].tolist(),end1[best].tolist(),ends[best],flush=True)


if __name__=='__main__':main()
