"""Repair the independent latitude peaks of the archived physical radius while preserving both endpoint moments."""
import hashlib,json,sys,time,traceback
import r938_solve_the_two_polar_radius_moments_in_exact_arithmetic_and_bound_both_entire_meridian_second_forms as rigorous
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r938_construct_and_test_one_signed_meridian_radius_for_both_new_larger_waist_mirrors_and_their_quarter_frames as base
import r938_fit_both_mirror_headings_and_the_full_polar_disk_scale_under_world_normal_ball_constraints as axes

def regrid(C,x):
    C.x=x;C.H=base.hats(C.knots,x);L=C.L;C.turn=-C.heading(x,1).T/L;C.theta=C.heading(x).T
    t=x[:-1,None]+np.diff(x)[:,None]*(1+base.G)/2;dx=np.diff(x)[:,None]*base.W/2
    raw=base.hats(C.knots,t)*np.prod(C.heading(t,1)/L,axis=2)[:,:,None]
    def full(y):return np.vstack((np.zeros(len(C.knots)),np.cumsum(np.einsum('ng,ngb->nb',y,raw),axis=0)))
    I=full(dx);J=full(dx*t);C.dV=-L*I;C.dP=-L**2*(x[:,None]*I-J)
    C.world=np.zeros((2,len(x),3));C.tan=C.world.copy();C.norm=C.world.copy()
    frames=[]
    for i in range(2):
        U=C.s['hard_left'][i,:2]+L*np.vstack((np.zeros(2),np.cumsum(np.einsum('ng,ngj->nj',dx,axes.tangent(C.heading(t)[:,:,i])),axis=0)))
        for a,v in ((C.world,U),(C.tan,axes.tangent(C.theta[i])),(C.norm,axes.normal(C.theta[i]))):
            a[i,:,i]=v[:,0];a[i,:,2]=v[:,1]
        ab=i*base.Q;e=np.broadcast_to([-np.sin(ab),np.cos(ab),0.],(len(x),3))
        frames.append(np.stack((e,C.tan[i],C.norm[i]),axis=-1))
    C.F0,C.F1=frames;C.DX=C.world[1]-C.world[0];C.DT=C.tan[1]-C.tan[0];C.DN=C.norm[1]-C.norm[0]
def points(C,w,n,extra):
    k=C.knots;d=w[:-1]*w[1:]<0;z=k[:-1][d]-w[:-1][d]*np.diff(k)[d]/np.diff(w)[d]
    a=np.unique(np.r_[k,z]);off=np.array([-1e-4,-3e-6,-1e-8,0.,1e-8,3e-6,1e-4])
    return np.unique(np.clip(np.r_[np.linspace(0,1,n),extra,(a[:,None]+off).ravel()],0.,1.))
def stats(C,w):
    p,v,K,ell=C.data(w);g=C.gates(p,v,K);g0=abs(ell)-C.B
    return np.vstack((g0,g))
def best(C,w):
    a=stats(C,w);ids=a.argmax(axis=1)
    return dict(peaks=a.max(axis=1).tolist(),sites=C.x[ids].tolist(),P_end=float(C.data(w)[0][-1]),v_end=float(C.data(w)[1][-1]),Pmin=float(C.data(w)[0].min()))
def run(input,w0,o):
    C=base.Target(input,o,33);w=w0.copy();hist=[];trust=1.3
    extra=np.asarray(o['active']);regrid(C,points(C,w,o['check'],extra));initial=best(C,w)
    for i in range(o['new_steps']):
        # Add extrema from the last independent mesh plus both sides of every current sign change.
        regrid(C,points(C,w,o['check'],extra));cur=stats(C,w);value=float(cur.max())
        if value< -o['margin']:break
        extra=np.unique(np.r_[extra,C.x[np.concatenate([np.argsort(v)[-10:] for v in cur])]])
        regrid(C,points(C,w,o['work'],extra))
        a,c,E,t=C.affine();Y=stats(C,w);p,v,K,ell=C.data(w);m=len(w);pick=[]
        for j,q in enumerate(Y):
            # Split the interval so that the optimization sees competitors in every radial band.
            for ids in np.array_split(np.arange(len(q)),8):pick.extend((j,int(k)) for k in ids[np.argsort(q[ids])[-4:]])
        pick=np.unique(pick,axis=0);row,col=pick.T;f=Y[row,col];D=[]
        for j in range(m):
            dp=C.dP[:,j];dv=C.dV[:,j];dk=(C.H[:,j]*np.prod(C.turn,axis=0)-K*dp)/p;e=2e-6
            ka=K+e*dk;kb=K-e*dk
            ka=np.where((ka>1e-10)==(K>1e-10),ka,K);kb=np.where((kb>1e-10)==(K>1e-10),kb,K)
            g=(C.gates(p+e*dp,v+e*dv,ka)-C.gates(p-e*dp,v-e*dv,kb))/(2*e)
            d_ell=(C.H[:,j]*C.turn[::-1]-ell*dp)/p
            D.append(np.vstack((np.sign(ell)*d_ell,g))[row,col])
        J=np.asarray(D).T
        A=np.vstack((np.column_stack((J,-np.ones(len(f)))),np.column_stack((a,np.zeros(len(c))))))
        rhs=np.r_[-f,-a@w-c+o['physical_relaxation']]
        bd=list(zip(np.maximum(C.lb-w,-trust),np.minimum(C.ub-w,trust)))
        ret=linprog(np.r_[np.zeros(m),1.],A_ub=A,b_ub=rhs,A_eq=np.column_stack((E,[0.,0.])),b_eq=t-E@w,
                    bounds=bd+[(-.12,None)],method='highs')
        if not ret.success:
            hist.append(dict(step=i,status=ret.message,trust=trust));break
        trials=[]
        for amp in (1.,.70,.40,.20,.09):
            z=w+amp*ret.x[:m];regrid(C,points(C,z,o['check'],extra));r=best(C,z)
            trials.append((max(r['peaks']),amp,z,r))
        val,amp,nw,r=min(trials,key=lambda q:q[0])
        hist.append(dict(step=i,before=value,returned=val,amplitude=amp,trust=trust,delta=float(abs(ret.x[:m]).max()),probe=r))
        if val<value-2e-8:w=nw;trust=min(2.,1.2*trust)
        else:
            trust*=.4
            if trust<.009:break
    regrid(C,points(C,w,o['held'],extra));return C,w,initial,best(C,w),hist
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);o=cfg['operator']
    start=time.perf_counter_ns();doc=dict(status='entered')
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;q=out/'pending.json';q.write_text(json.dumps(doc,allow_nan=False)+'\n');q.replace(out/'summary.json')
    def get(rec):
        f=src/rec['name'];assert hashlib.sha256(f.read_bytes()).hexdigest()==rec['sha256']
        with np.load(f) as data:return {k:data[k] for k in data.files}
    try:
        save();input=get(o['objects'][0]);previous=get(o['radius_object'])
        assert np.array_equal(input['parameters'],previous['heading_parameters']) and np.array_equal(input['controls'],previous['heading_controls'])
        C,w,old,new,hist=run(input,previous['weights'],o)
        P,v,K,ell=C.data(w);f=out/'refined-common-signed-radius-of-the-first-new-polar-meridian-pair.npz'
        np.savez_compressed(f,parameters=input['parameters'],heading_knots=input['knots'],heading_controls=input['controls'],hard_left=input['hard_left'],
             hard_right=input['hard_right'],radius_knots=C.knots,weights=w,x=C.x,P=P,v=v,K=K,ell=ell,n=C.turn,quarter=C.gates(P,v,K),X=C.world,T=C.tan,N=C.norm)
        proof=rigorous.certify(input,C,w,o)
        doc.update(status='complete',directed=proof,old=old,final=new,history=hist,object=dict(name=f.name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest()));save()
        print('REFINED_TRUE_POLAR_RADIUS',json.dumps(dict(old=old,final=new,directed=proof,accepted=sum(q.get('returned',1)<q.get('before',0) for q in hist),object=doc['object'])),flush=True)
    except BaseException as exc:doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
