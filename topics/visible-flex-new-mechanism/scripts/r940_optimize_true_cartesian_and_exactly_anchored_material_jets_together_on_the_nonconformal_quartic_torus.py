"""Fit two positive full material shears and genuine world coefficients together."""
from pathlib import Path
import json
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
def interp(t,knots,coeff):
    j=int(np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2))
    fraction=(t-knots[j])/(knots[j+1]-knots[j])
    return (1-fraction)*coeff[j]+fraction*coeff[j+1]
from harmonic_world import grid
from density_mob import data
from normal_density import transform
import geometry as E
import nonconformal_quartic_world_loads as op
import anchored_positive_quartic_material_shears as mat
import bend_the_quartic_torus_nonconformally_in_disjoint_world_balls as prior
from before_the_joint_quartic_world_and_material_step import ID,ZIP

OUT='joint_nonconformal_world_and_two_exactly_anchored_material_shears_on_the_quartic_torus.json'
PAR='actual_joint_physical_and_material_dyadic_coefficients_for_the_quartic_torus.npz'


def recover(root):
    i,z=prior.ID,prior.ZIP
    try:
        prior.ID,prior.ZIP=ID,ZIP
        T,C,ix,old,controls,fam=prior.setup(root)
    finally:prior.ID,prior.ZIP=i,z
    rec=json.loads((root/prior.OUT).read_text())
    if not rec['finished'] or rec['parent']!=i or rec['parent_idx']!=ix:raise ArithmeticError('wrong physical parents')
    with np.load(root/prior.PAR,allow_pickle=False) as f:
        nodes=f['knots'];bank=f['directions'];ci=f['centers']
        if int(f['denominator'])!=op.DEN or not np.array_equal(f['parent_clock'],C):raise ArithmeticError('different physical coordinates')
    chosen=rec['choice']
    if chosen is None:
        # Begin with a genuinely changed world if the saved bank contains one.
        cand=[j for j in range(1,len(bank)) if np.any(bank[j]) and rec['endpoint_bounds'][j]['valid']]
        def score(j):
            r=rec['maxima'][j]
            return (max(r[2:5])>=1,max(r[:2]),max(rec['end_differences'][j][2:]))
        chosen=min(cand,key=score) if cand else 0
    return T,C,ix,old,controls,fam,nodes,bank[chosen],ci,int(chosen),rec


def raw_at(s,b,extra,q):
    W=E.Basis(q+s.material_shift,81,89,2).jets(s.original_spline)
    return transform(transform(W@s.return_matrix.T,s.old_pole)*s.old_scale,b)*extra


def eval_at(s,b,extra,ci,c,q):
    W=raw_at(s,b,extra,q);B=op.local_basis(W,ci,prior.R)
    A=np.einsum('i,ijk->jk',c[-5:],op.SHAPE_DIR)
    return W@(np.eye(3)+A).T+B@c[:-5].reshape(-1,3)


def contacts(w,c,rad,count):
    W=w.changed(c);T=W[:,1:3];J,N,G,cur,_=data(W);scale=np.sqrt(w.ref[1]/J.mean())
    inv=np.linalg.inv(G);dlogs=-.5*w.pull(((J/J.sum())[:,None,None]*(inv@T))[None])[0]
    active=op.extrema(W[:,0],N,cur);rows=[];costs=[];X=W[:,0];ind=np.arange(len(X))
    for k,sign in [(0,1.),(1,-1.)]:
        ii=np.argsort(active[:,k])[-count:];ch=X[None]-X[ii,None]
        d2=np.sum(ch*ch,axis=2);d2[ind[:len(ii)],ii]=np.inf
        v=2*sign*np.einsum('ijd,id->ij',ch,N[ii])/d2
        jj=np.argmax(v,axis=1);ix=np.arange(len(ii));d=ch[ix,jj];ds=d2[ix,jj]
        D=w.dirs(ii);dT=D[:,1:3];dn=-np.einsum('pkac,pc,pkj,pjd->pad',dT,N[ii],inv[ii],T[ii])
        dx=w.dirs(jj)[:,0]-D[:,0]
        price=rad*v[ix,jj]/scale
        grad=2*rad*sign*(np.einsum('pad,pd->pa',dn,d)+np.einsum('pd,pad->pa',N[ii],dx))/(scale*ds[:,None])
        grad-=price[:,None]*(2*np.einsum('pd,pad->pa',d,dx)/ds[:,None]+dlogs)
        rows.extend(grad);costs.extend(price)
    return np.array(rows),np.array(costs)


def train_state(s,b,A,*,Q,K,ci,rad,chart,fs):
    root=op.World(s,b,ci,prior.R,s.ref[2],fs,rad)
    out,H,world,local=root.state(A,True,False)
    W=root.changed(A);G=W[:,1:3]@W[:,1:3].swapaxes(1,2)
    area=np.linalg.norm(np.cross(W[:,1],W[:,2]),axis=1).mean();scale=np.sqrt(s.ref[1]/area)
    V=root.whit@W[:,1:3];v,L=np.linalg.eigh(V@V.swapaxes(1,2));v*=scale**2
    err=np.column_stack((1-v[:,0],v[:,1]-1));ids=np.argsort(err,axis=0)[-14:];joined=[]
    for k,sg in [(0,-1.),(1,1.)]:
        i=ids[:,k];a=sg*mat.left_material_rows(W,root.whit,i,k,L,K,scale)
        joined.append((np.column_stack((world[k][0],a)),world[k][1]))
    gr,gg=contacts(root,A,rad,9)
    geometry=(np.vstack((local[0],gr)),np.r_[local[1],gg])
    # Random perturbation checks a true active material quadratic form while holding its material direction fixed.
    check=None
    if Q is not None:
        i=ids[-1,1];v0=L[i,:,1]@root.whit[i]
        rng=np.random.default_rng(42731);dc=rng.normal(size=(2,chart.n));dc/=np.linalg.norm(dc)
        eps=2**-17;a0=[]
        for h in (-eps,eps):
            x,J=chart.warp(Q[i:i+1],h*dc)
            Y=eval_at(s,b,s.at(b)['scale'],ci,A,x)
            u=v0@J[0]@Y[0,1:3];a0.append(float(u@u*scale**2))
        fd=(a0[1]-a0[0])/(2*eps);pred=joined[1][0][-1,root.n:]@dc.ravel()
        if abs(fd-pred)>2e-6*(1+abs(fd)):raise ArithmeticError(('true folded material jet',fd,pred))
        check=(float(s.t),float(fd),float(pred))
    return (out,H,joined,geometry),check


def optimize(states,work,nodes,mk,n,trust,weights,physical):
    m=mk.n;d=n+2*m;N=len(nodes)*d;slots=8
    rr=[];cc=[];vv=[];rhs=[];er=[];ec=[];ev=[];neq=0
    def row(t,vec,z,val):
        i=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2));x=(t-nodes[i])/(nodes[i+1]-nodes[i])
        ix=len(rhs);ids=np.flatnonzero(vec)
        for j,a in [(i,1.-x),(i+1,x)]:
            if a:
                rr.extend([ix]*len(ids));cc.extend(j*d+ids);vv.extend(a*vec[ids])
        if z is not None:rr.append(ix);cc.append(N+z);vv.append(-1.)
        rhs.append(float(val))
    costs=np.array([v[0] for v in states]);init=costs[0,5:];sp=np.maximum(np.ptp(costs[:,5:],axis=0),[.002,.001,.0005,.002,.002])
    for j,(out,J,rows,g) in enumerate(states):
        t=work[j]
        for A,b in rows:
            for line,e in zip(A,b):row(t,line,0,-e)
        for line,e in zip(*g):row(t,line,7,.9992-e)
        for k in range(5):
            gap=(out[k+5]-init[k])/sp[k]
            for sg in (-1,1):
                line=sg*J[k]/sp[k];row(t,line,k+1,-sg*gap)
                if k>=2 and j+1==len(work):row(t,line,6,-sg*gap)
    for j,t in enumerate(nodes):
        for ax in (0,1):
            # Solve each anchor condition before dyadic rounding. The compact exact cardinal correction removes its rounding error.
            for v in mk.at:
                ids=np.flatnonzero(v);er.extend([neq]*len(ids));ec.extend(j*d+n+ax*m+ids);ev.extend(v[ids]);neq+=1
            I=np.arange(m).reshape(mk.shape);old=np.roll(I,1,axis=ax).ravel()
            for i,a in enumerate(old):
                ix=len(rhs);rr.extend([ix,ix]);cc.extend([j*d+n+ax*m+i,j*d+n+ax*m+a]);vv.extend([-mk.shape[ax],mk.shape[ax]]);rhs.append(.84)
    Au=coo_matrix((vv,(rr,cc)),shape=(len(rhs),N+slots)).tocsr();Ae=coo_matrix((ev,(er,ec)),shape=(neq,N+slots)).tocsr()
    bd=[(0.,0.) if j==0 else (-physical,physical) if k<n else (-trust,trust) for j in range(len(nodes)) for k in range(d)]
    bd.extend([(0,None)]*7+[(0,.012)])
    objective=np.r_[np.zeros(N),1.,weights,weights,.3*weights,.3*weights,.3*weights,weights*1.5,10.]
    sol=linprog(objective,A_ub=Au,b_ub=rhs,A_eq=Ae,b_eq=np.zeros(neq),bounds=bd,method='highs')
    report=dict(status=int(sol.status),message=sol.message,trust=trust,physical=physical,rows=len(rhs),anchors=neq)
    if sol.success:report['predicted']=sol.x[N:].tolist()
    return (sol.x[:N].reshape(len(nodes),d) if sol.success else None),report


def main():
    root=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    T,C,ix,priorrec,controls,fam,nodes,base,ci,chosen,rec=recover(root)
    rad=np.nextafter(priorrec['D_upper']/10,np.inf);bud=prior.budgets(root,prior.first.bounds_for_old_parent(),C,priorrec)
    mark=prior.MarkedEndpoints(root);ids=sorted(mark.st[0].keys())
    labels=np.load(root/'retained-canonical-witness-labels.npz')['labels'][ids];mk=mat.FixedMarks(labels)
    fs=(37,43);q=grid(*fs).reshape(-1,2);B=mk.table(q)
    fine=np.unique(np.r_[nodes,(nodes[:-1]+nodes[1:])/2,T[::7],T[-1]])
    recovered=root/'saved_joint_quartic_world_and_exact_two_shear_trials.npz'
    if recovered.exists():
        # These actual dyadic candidates were exported before the first independent price.
        # Read their exact tensors rather than resolve their four linear programs.
        with np.load(recovered,allow_pickle=False) as saved:
            if (int(saved['world_den'])!=op.DEN or int(saved['material_den'])!=mat.DEN
                or not np.array_equal(saved['clock'],nodes) or not np.array_equal(saved['centers'],ci)
                or not np.array_equal(saved['labels'],labels) or not np.array_equal(saved['initial_pole_clock'],C)
                or int(saved['parent_physical'])!=chosen):raise ArithmeticError('different saved physical and material directions')
            Wa=saved['world'].copy();Ma=saved['material'].copy()
        if not np.array_equal(Wa[0],base) or np.any(Ma[0]):raise ArithmeticError('wrong original phase at row zero')
        cases=list(zip(Wa,Ma));des=['original']+[('saved',j) for j in range(1,len(cases))]
        checks=[];reports=[];end=[bud(w) for w in Wa];jac=[mk.certify(m) for m in Ma]
        (o/PAR).write_bytes(recovered.read_bytes())
    else:
        states=[];checks=[];n=base.shape[1];m=mk.n
        for j,((s,p),t) in enumerate(zip(prior.frames(fam,controls,T,C,fine,fs),fine)):
            current=interp(t,nodes,base/op.DEN)
            z,ck=train_state(s,p,current,Q=q if j in (2,len(fine)//2,len(fine)-1) else None,K=B,ci=ci,rad=rad,chart=mk,fs=fs)
            states.append(z)
            if ck is not None:checks.append(ck)
        cases=[(base,np.zeros((len(nodes),2,m),np.int64))];des=['base'];reports=[];end=[bud(base)];jac=[mk.certify(cases[0][1])]
        for trust,physical,weight in [(.016,.0018,.023),(.035,.004,.06),(.063,.006,.15),(.045,0.,.026)]:
            sol,out=optimize(states,fine,nodes,mk,n,trust,weight,physical);reports.append(out)
            if sol is None:continue
            for alpha in (1.,.5,.25):
                wr=base+np.rint(alpha*op.DEN*sol[:,:n]).astype(np.int64)
                mr=np.rint(alpha*mat.DEN*sol[:,n:]).astype(np.int64).reshape(len(nodes),2,m)
                if any(np.array_equal(wr,a) and np.array_equal(mr,b) for a,b in cases):continue
                jj=mk.certify(mr);ep=bud(wr)
                if min(jj)<=0 or ep is None:continue
                cases.append((wr,mr));des.append([len(reports)-1,alpha]);end.append(ep);jac.append(jj)
        Wa,Ma=zip(*cases);np.savez_compressed(o/PAR,world=Wa,material=Ma,world_den=op.DEN,material_den=mat.DEN,clock=nodes,centers=ci,labels=labels,
            basis_shape=mk.shape,anchor_radius=mk.h,parent_physical=np.array(chosen),initial_pole_clock=C)
    sh=(49,55);specq=np.vstack((grid(61,67,.413).reshape(-1,2),labels,grid(37,39,.833).reshape(-1,2)))
    # Include complete true neighborhoods of each fixed material mark in the spectral grid.
    ax=2*np.pi*(np.arange(9)+.217)/9;v=np.column_stack((np.cos(ax),np.sin(ax)))
    specq=np.vstack((specq,*( (u+h*mk.h*v)%1. for u in labels for h in (.29,.53,.83) )))
    time=np.unique(np.r_[T,nodes,(nodes[:-1]+nodes[1:])/2,(np.arange(56)+.291)/56,(np.arange(39)+.637)/39])
    mx=np.zeros((len(cases),10));start=None;finish=None;Wref=None
    S=dict(finished=False,reference=rec['reference'],source=ID,zip=ZIP,parent_physical=chosen,parent_quartic_clock=ix,
           material_shape=mk.shape,chart_radius=mk.h,mark_count=len(labels),derivatives=checks,labels=des,lps=reports,endpoint=end,positive=jac,
           sites=[len(time),len(specq),*sh],maxima=None)
    for j,(s,p) in enumerate(prior.frames(fam,controls,T,C,time,sh)):
        w=op.World(s,p,ci,prior.R,s.ref[2],sh,rad);scale0=s.at(p)['scale']
        if Wref is None:
            xx=E.Basis(specq+s.material_shift,81,89,2).jets(s.original_spline)
            W0=transform(xx@s.return_matrix.T,s.old_pole)*s.old_scale;T0=W0[:,1:3]
            Wref=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
        measures={};vals=[]
        for wr,mr in cases:
            cp=interp(s.t,nodes,wr/op.DEN);cm=interp(s.t,nodes,mr/mat.DEN)
            ky=cp.tobytes()
            if ky not in measures:
                raw=w.changed(cp);J=np.linalg.norm(np.cross(raw[:,1],raw[:,2]),axis=1)
                scale=np.sqrt(s.ref[1]/J.mean());cost=w.state(cp)
                measures[ky]=(scale,cost)
            sc,cst=measures[ky];pts,JJ=mk.warp(specq,cm)
            jet=eval_at(s,p,scale0,ci,cp,pts)
            U=Wref@(sc*(JJ@jet[:,1:3]));ee=np.linalg.eigvalsh(U@U.swapaxes(1,2))
            vals.append(np.r_[1-ee[:,0].min(),ee[:,1].max()-1,cst[2:]])
        now=np.array(vals)
        if start is None:start=now[:,5:].copy()
        mx[:,:5]=np.maximum(mx[:,:5],now[:,:5]);mx[:,5:]=np.maximum(mx[:,5:],abs(now[:,5:]-start))
        if j+1==len(time):finish=abs(now[:,5:]-start)
        if (j+1)%12==0:S.update(priced=j+1,maxima=mx.tolist());(o/OUT).write_text(json.dumps(S))
    valid=[k for k in range(1,len(cases)) if end[k]['valid'] and max(mx[k,2:5])<1 and max(mx[k,:2])<max(mx[0,:2])-1.e-9]
    # Keep the best feasible fixed-tensor shape and also report the all-intrinsic-row comparison on the same bank.
    joint=[k for k in valid if max(mx[k,5:7])<=max(.0004,max(mx[0,5:7])) and max(finish[k,2:]/np.maximum(finish[0,2:],1.e-7))<=1.00001]
    k=min(joint or valid,key=lambda i:max(mx[i,:2]),default=None)
    best=min(range(1,len(cases)),key=lambda i:max(mx[i,:2]),default=0)
    S.update(finished=True,choice=k,geometry_metric=valid,all_intrinsic=joint,maxima=mx.tolist(),end_differences=finish.tolist());(o/OUT).write_text(json.dumps(S))
    def detail(i):return (i,mx[i].tolist(),finish[i].tolist(),end[i],jac[i])
    print('joined positive anchor-fixed material and nonconformal Cartesian torus',S['sites'],len(cases),checks,'base',detail(0),
          'selected',detail(k) if k is not None else None,'best tensor',detail(best),'all intrinsic',joint,flush=True)


if __name__=='__main__':main()
