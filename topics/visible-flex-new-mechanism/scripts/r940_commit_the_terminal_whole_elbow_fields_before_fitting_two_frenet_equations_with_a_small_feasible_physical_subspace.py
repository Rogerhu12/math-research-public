"""Save the new whole terminal geometry before fitting its two Frenet boundary equations."""
import faulthandler
import json
import sys
import time
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import entire
import solve


def log(label,**data):
    print(label,json.dumps(data),flush=True)


def native_layout(o,q,angles,degree,offset):
    edges=np.r_[q.left,q.right,o.edges,np.unique(o.knots),[o.edges[j]+f*o.lengths[j] for j in [1,3,5] for f in [.024,.976]]]
    # Preserve the true tail clock breakpoints on these two layouts. Intervals smaller than
    # the retained native truncation are already represented by its original zero limit.
    for j in range(o.cfg['layout_tail_depth']):
        ell=.125/2**j
        edges=np.r_[edges,-o.kt*o.body.r0*np.expm1(-ell*(1+np.array([0,.375,.5,.875,1])))]
    e=np.unique(np.round(edges,13));e[0]=0.;e[-1]=o.edges[-1]
    e=e[np.r_[True,np.diff(e)>1.e-12]]
    ga=np.polynomial.legendre.leggauss(degree)[0]
    x=(e[:-1,None]+np.diff(e)[:,None]*(1+ga)/2).ravel();u=(np.arange(angles)+offset)*2*np.pi/angles
    return x,u


def projection(J,b,a,E,scale,per_group):
    n=J.shape[1]-5;h=J.shape[0];owner=np.argmax(-J[:,-5:].toarray(),axis=1)
    E=E.toarray();W=np.linalg.pinv(E@E.T)@E
    v=[];width=n//3
    for j in range(5):
        at=np.flatnonzero(owner==j)
        order=at[np.argsort(b[at])]
        idx=np.unique(np.r_[order[:per_group],order[:min(4*per_group,len(order)):3]])
        rows=J[idx,:n].toarray()
        norms=np.linalg.norm(rows,axis=1)
        rows=rows[norms>1.e-12]/norms[norms>1.e-12,None]
        if not len(rows):continue
        for row in np.vstack([rows,rows[:min(per_group,len(rows))].mean(axis=0)]):
            raw=row.reshape(3,width)
            clamped=raw-(raw@E.T)@W
            m=np.max(abs(clamped))
            if m>1.e-11:v.append(clamped.ravel()/m)
    if not v:return None
    # A small, well-conditioned subspace with finite trust in the original XYZ coefficients.
    _,s,V=np.linalg.svd(np.array(v),full_matrices=False);P=V[s>s[0]*1.e-7][:70].T
    P/=np.maximum(1.e-11,abs(P).max(axis=0))
    return P


def one_direction(W,H,c,E,r,cfg,baseline):
    av,J,b,Y=W.measure(c,r,cfg['active'],True)
    hv,_=H.measure(c,r);P=projection(J,b,av,E,baseline,6)
    if P is None:return None,'empty constrained spatial subspace'
    cols=J[:,:c.size]@P;npv=len(P.T);upper=np.maximum(av,hv)+.04*baseline
    L=np.column_stack([cols,-cols,J[:,-5:].toarray()])
    L=np.vstack([L,np.r_[np.ones(2*npv),np.zeros(5)]])
    obj=np.r_[np.zeros(2*npv),np.asarray(cfg['weights'])/baseline]
    ans=linprog(obj,A_ub=L,b_ub=np.r_[b,cfg['trust']],bounds=[(0,None)]*(2*npv)+[(0,v) for v in upper],
                method='highs',options={'time_limit':20.,'primal_feasibility_tolerance':2.e-8})
    if not ans.success:return None,ans.message
    d=(P@(ans.x[:npv]-ans.x[npv:2*npv])).reshape(3,-1).T
    return d,dict(dimension=npv,hard_direction=float(np.max(abs(E@d))))


def main(cfg,old,prior,out):
    out.mkdir(parents=True,exist_ok=True)
    faulthandler.dump_traceback_later(180,repeat=True)
    log("READING_ORIGINAL_DONORS",t=1.)
    o=entire.Body(old['joint']['old']);base=old['joint']
    opt=entire.Body(dict(base['old'],modes=base['modes'],radial_knots=base['radial_knots']))
    r=o.cfg['ball_radius'];t=1.
    f=np.load(next(prior.rglob('rectified-original-bend-sleeves-1.00000000.npz')))
    try:
        q=solve.Shape(o,opt,f,cfg)
    except ValueError as exc:
        if 'extended true strip coordinate' not in str(exc):raise
        # Use the same actual central curve and its published finite tube. Only shorten
        # the extrapolation widths that the extended coordinate guard has rejected.
        n=cfg['quadrature'];u=2*np.pi*np.arange(n)/n;cc=f['b']
        stripe=solve.rect.Strip(solve.rect.trig(cc,u),o.a,n,len(cc)-1)
        pmax=max(float(stripe.Qp.max()),1.e-14);pmin=max(float(-stripe.Qp.min()),1.e-14)
        lo=min(cfg['lower_fraction'],.74/(pmax*o.edges[4]))
        hi=min(cfg['nose_fraction'],(.74/pmin-o.lengths[4])/o.lengths[5])
        if min(lo,hi)<=0:raise ValueError(('no regular positive collar extensions',lo,hi))
        cfg=dict(cfg,lower_fraction=lo,nose_fraction=hi);q=solve.Shape(o,opt,f,cfg)
        log('ADJUSTED_ONLY_THE_EXTRAPOLATION_WIDTHS',left=lo,right=hi)
    (out/'actual-terminal-spatial-basis.json').write_text(json.dumps(cfg))
    log('CENTRAL_REAL_SLEEVE_READY',guard=q.guard,left=q.l,right=q.r)
    models=[];metrics=[];c=None
    hard=o.hard();E=sparse.vstack([q.basis(h.x,h.u)[0] for h in hard],format='csr')
    for key,angle,degree,offset in [('work',17,1,.219),('held',25,2,.617)]:
        x,u=native_layout(o,q,angle,degree,offset)
        log('NEW_WHOLE_SOURCE_START',name=key,radii=len(x),angles=len(u),seconds=time.process_time())
        M=solve.Layout(o,x,u,q)
        np.savez_compressed(out/f'true-new-terminal-source-{key}.npz',initial=M.raw,seed=M.base,x=x,u=u)
        log('ACTUAL_SIX_JETS_STORED',name=key,points=len(x)*len(u),seconds=time.process_time())
        if c is None:c=np.zeros((M.B[0].shape[1],3))
        val,actual=M.measure(c,r);metrics.append(val);models.append(M)
        log('COMPLETE_BASE_READ',name=key,values=val.tolist(),seconds=time.process_time())
    W,H=models;fd=W.fd(c);log('TRUE_DIFFERENTIAL',fd=fd,seconds=time.process_time())
    baseline=np.maximum.reduce([*metrics,[.004,.015,.005,.005,.005]]);steps=[]
    def save(it,score):
        np.savez_compressed(out/'whole-binormal-controls-1.000000.npz',c=c,left=q.left,right=q.right,marker_correction=E@c)
        (out/'terminal-constrained-iterations.json').write_text(json.dumps(dict(iteration=it,values=score,steps=steps,fd=fd))+'\n')
    save(0,[z.tolist() for z in metrics])
    for it in range(3):
        d,info=one_direction(W,H,c,E,r,cfg,baseline);weights=np.array(cfg['weights'])
        start=float(weights@(np.maximum(*metrics)/baseline));best=None
        if d is not None:
            for amp in [1.,.5,.25,.125,.0625]:
                trial=c+amp*d;values=[M.measure(trial,r)[0] for M in models]
                merit=float(weights@(np.maximum(*values)/baseline))
                if merit<start-1.e-7 and (best is None or merit<best[0]):best=merit,amp,trial,values
        if best is None:
            steps.append(dict(rejected=info));save(it,[z.tolist() for z in metrics]);break
        merit,amp,c,metrics=best
        steps.append(dict(amplitude=amp,merit=merit,subspace=info));save(it+1,[z.tolist() for z in metrics])
        log('ACCEPTED_TERMINAL',iteration=it+1,values=[z.tolist() for z in metrics],seconds=time.process_time())
    x,u=native_layout(o,q,33,3,.381);V=solve.Layout(o,x,u,q)
    final=[]
    for name,M in [('work',W),('held',H),('final',V)]:
        val,Y=M.measure(c,r);val0,_=M.measure(c*0,r)
        np.savez_compressed(out/f'whole-binormal-elbow-1.000000-{name}.npz',actual=Y,base=M.base,x=M.x,u=M.u)
        final.append(dict(name=name,initial=val0.tolist(),actual=val.tolist(),points=len(Y)))
    log('WHOLE_TERMINAL_PHYSICAL_RETURN',final=final,steps=steps,fd=fd,hard=float(np.max(abs(E@c))))
    (out/'whole-terminal-three-layouts.json').write_text(json.dumps(final)+'\n')


if __name__=='__main__':main(json.loads(Path(sys.argv[1]).read_text()),json.loads(Path(sys.argv[2]).read_text()),Path(sys.argv[3]),Path(sys.argv[4]))
