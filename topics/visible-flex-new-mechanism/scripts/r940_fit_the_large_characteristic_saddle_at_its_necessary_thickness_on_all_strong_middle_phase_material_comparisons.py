"""Reprice new characteristic deformations at the stronger closed-body radius."""
import concurrent.futures
import json,pathlib,subprocess,sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
import strong as s

WALL=.7
def reports(clouds,Y,A,b):
    out=[c.scores(Y[0],Y[1],A,b) for c in clouds]
    measures=[max(v[3]) for v in out]
    h=float(np.max(abs(Y[2])-s.HLIM));return max(max(measures),WALL*h),out,[*measures,h]

def jac(x,Y,n,nr,name,out):
    total=s.flat(Y);eps=2.0e-4
    def col(j):
        y=x.copy();y[j]+=eps
        return (s.flat(s.field(y,n,nr))-total)/eps
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:
        D=np.column_stack(list(pool.map(col,range(s.MC))))
    direction=np.cos(np.arange(s.MC)+.79);direction/=np.linalg.norm(direction)
    a=s.flat(s.field(x+eps*direction,n,nr))
    b=s.flat(s.field(x-eps*direction,n,nr))
    actual=(a-b)/(2*eps);pred=D@direction
    err=float(np.linalg.norm(actual-pred)/max(1e-14,np.linalg.norm(actual)))
    print('FINITE_SOURCE_JACOBIAN',name,n,err,flush=True)
    np.savez_compressed(out/(name+'-responses.npz'),x=x,D=D,check_actual=actual,check_pred=pred)
    if err>.008:raise ArithmeticError(('large finite-source derivative mismatch',err))
    return D

def main(old,prices,dst):
    dst=pathlib.Path(dst);dst.mkdir(exist_ok=True,parents=True)
    original=np.load(pathlib.Path(old)/'held-560.npz')
    data=[np.load(pathlib.Path(prices)/f) for f in ('original-labels-middle.npz','new-material-middle.npz')]
    clouds=[s.Cloud(data[0],0),s.Cloud(data[1],73)]
    x=np.r_[original['x'],np.zeros(s.MC-32)]
    A=original['A'];b=original['pole']
    n,nr=176,90
    Y=s.field(x,n,nr)
    # Compare both independently saved sets at exactly their original material coordinates.
    recovered=[float(np.max(np.linalg.norm(Y[j]-np.vstack([v['P' if j==0 else 'N'] for v in data]),axis=1))) for j in (0,1)]
    if max(recovered)>.00042:raise ArithmeticError(('saved source re-evaluation',recovered))
    val,rp,metrics=reports(clouds,Y,A,b)
    print('STRONG_START',val,metrics,recovered,[r[3] for r in rp],flush=True)
    cert=[];accept=0;trust=.205;tp=.095;before=val
    D=jac(x,Y,n,nr,'initial',dst)
    fresh_at=0
    for k in range(23):
        dshape=[c.gradient(Y,A,b,report,D) for c,report in zip(clouds,rp)]
        _,_,hd=s.unflat(D)
        hrows=np.c_[WALL*hd,np.zeros((len(hd),6))]
        X=np.vstack([*dshape,hrows,-hrows])
        zz=np.r_[rp[0][1],rp[1][1],WALL*(Y[2]-s.HLIM),WALL*(-Y[2]-s.HLIM)]
        lim=[(max(-trust,-1.30-z),min(trust,1.30-z)) for z in x]+[(-tp,tp)]*6
        lp=linprog(np.r_[np.zeros(s.MC+6),1.],A_ub=np.c_[X,-np.ones(len(X))],b_ub=-zz,
                   bounds=lim+[(None,None)],method='highs')
        if not lp.success:raise ArithmeticError(lp.message)
        direction=lp.x[:-1];taken=False
        for a in (1.,.5,.25,.125,.0625,.03125):
            dx=a*direction[:s.MC];Q=Rotation.from_rotvec(a*direction[s.MC:s.MC+3]).as_matrix()@A;bb=b+a*direction[-3:]
            try:
                Y1=s.field(x+dx,n,nr)
            except (ValueError,ArithmeticError,RuntimeError,IndexError,subprocess.CalledProcessError) as e:
                cert.append([k,a,'not regular',str(e)[:190]]);continue
            val1,rt,m1=reports(clouds,Y1,Q,bb)
            cert.append([k,a,lp.fun,val1,m1])
            if val1<val-4e-6:
                delta=s.flat(Y1)-s.flat(Y)
                if dx@dx>1e-15:D+=np.outer(delta-D@dx,dx)/(dx@dx)
                x=x+dx;A=Q;b=bb;Y=Y1;rp=rt;val=val1;taken=True;accept+=1
                trust=min(.32,trust*(1.23 if a>=.5 else .82));tp=min(.15,tp*(1.23 if a>=.5 else .82))
                rec=dict(merit=val,per_data=m1,all_group_max=[r[3] for r in rp])
                np.savez_compressed(dst/f'accepted-{accept}.npz',x=x,A=A,pole=b,X=Y[0],N=Y[1],mean=Y[2],
                                    active0=rp[0][0],active1=rp[1][0],ray0=rp[0][2],ray1=rp[1][2],
                                    val0=rp[0][1],val1=rp[1][1])
                print('STRONG_ACCEPT',accept,k,a,json.dumps(rec),flush=True)
                break
        if val<-.0005:break
        if not taken:trust*=.49;tp*=.49
        if (accept-fresh_at>=4 or (not taken and accept>fresh_at and trust<.09)) and accept<13:
            D=jac(x,Y,n,nr,'refresh-'+str(accept),dst);fresh_at=accept
        if trust<.0012 or accept>=15:break
    independent=[]
    if accept:
        for n1,nr1 in [(330,150),(620,290)]:
            Y1=s.field(x,n1,nr1,out=dst,save=n1==620)
            v,r,m=reports(clouds,Y1,A,b)
            row=dict(resolution=n1,objective=v,all_data=m,groups=[t[3] for t in r],
                     max_curvature=max(2.,float(np.max(abs(Y1[2])+np.hypot(s.K0,Y1[2])))))
            independent.append(row)
            print('NEW_STRONG_HELD',json.dumps(row),flush=True)
            np.savez_compressed(dst/f'held-{n1}.npz',x=x,A=A,pole=b,X=Y1[0],N=Y1[1],mean=Y1[2],
                                rows0=r[0][0],rows1=r[1][0],ray0=r[0][2],ray1=r[1][2],
                                val0=r[0][1],val1=r[1][1],p=s.P,ui=s.IX)
    (dst/'summary.json').write_text(json.dumps(dict(old=before,accepted=accept,history=cert,independent=independent),allow_nan=False))
    print('FINISHED_STRONGER',accept,val,flush=True)
if __name__=='__main__':main(*sys.argv[1:])
