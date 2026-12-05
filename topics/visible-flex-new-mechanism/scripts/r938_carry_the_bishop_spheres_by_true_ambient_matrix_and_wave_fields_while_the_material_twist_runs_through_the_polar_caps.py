"""Move each true Bishop sphere by ambient matrices and smooth modes while releasing a globally positive angular chart."""
import json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
import r938_distribute_the_true_bishop_bend_through_both_arms_and_move_nonround_sections_on_the_entire_sphere_movie as b

P=b.Phase(4.67,np.pi)
ORIGIN=np.array([b.R,0.,0.])
MATRICES=np.zeros((6,3,3))
for k,(i,j) in enumerate([(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]):
    MATRICES[k,i,j]=1;MATRICES[k,j,i]=1
FREQ=np.array([[.62,.19,0],[.13,.52,.23],[-.43,.15,.42],[.25,.21,-.49]])
BIAS=np.array([.35,-.41,.74,-.13])
NGEOM=6+3*len(FREQ)


def control(z,t):
    w=np.array([(1-t)**2,2*t*(1-t),t*t]);rows=z[:-7].reshape(3,NGEOM)
    p=w@rows
    return np.eye(3)+np.einsum('k,kij->ij',p[:6],MATRICES),p[6:].reshape(-1,3)


def geometry_budget(z):
    m,M,h,baseM,finalm=[],[],[],None,None
    fre=np.linalg.norm(FREQ,axis=1)
    for t,p in enumerate(z[:-7].reshape(3,NGEOM)):
        A=np.eye(3)+np.einsum('k,kij->ij',p[:6],MATRICES)
        v=np.linalg.norm(p[6:].reshape(-1,3),axis=1);eig=np.linalg.eigvalsh(A);n1=v@fre;n2=v@(fre**2)
        m.append(eig[0]-n1);M.append(eig[-1]+n1);h.append(n2)
    D0=7.03*M[0];mat=(8.22482*m[-1]-2.951*M[0])/2;haus=(8.22482*m[-1]-D0)/2
    reach=min(m)**2/(max(M)+max(h))
    return dict(reach=float(reach),D0=float(D0),macro=float(mat),hausdorff=float(haus),margin=float(reach-.1*D0),
        displacement_margin=float(mat-.3*D0),min_singular=float(min(m)))


def wave_jets(j,A,V):
    X,S,U,SS,SU,UU=j;Q=(X-ORIGIN)@FREQ.T+BIAS
    sin=np.sin(Q);cos=np.cos(Q);s=S@FREQ.T;u=U@FREQ.T
    apply=lambda a,aa,bb:a@A.T+(np.cos(Q)*(a@FREQ.T)-sin*aa*bb)@V
    return np.stack([(X-ORIGIN)@A.T+ORIGIN+sin@V,S@A.T+(cos*s)@V,U@A.T+(cos*u)@V,
                    apply(SS,s,s),apply(SU,s,u),apply(UU,u,u)])


def smooth_patch(s,c,w):
    x=(s-c)/w;y=np.maximum(0,1-x*x)
    return y**3,-6*x*y*y/w,np.where(y>0,(-6*y*y+24*x*x*y)/w**2,0)


def registry(s,u,t,z):
    # r(s) is identically zero on open neighborhoods of every narrow curvature front.
    tau=t-.5;par=z[-7:];rad=np.zeros((3,len(s)))
    for i,c in enumerate([-2.65,2.65]):
        rad+=par[5+i]*tau*np.array(smooth_patch(s,c,1.6))
    q=s+rad[0];qs=1+rad[1];qss=rad[2]
    v,vs,vss=P.jets(q).T;v-=np.pi/2
    # These modes are constant rotations on both true round caps.
    vals=np.stack([v,np.sin(2*v),np.sin(4*v)])
    vq=np.stack([vs,2*np.cos(2*v)*vs,4*np.cos(4*v)*vs])
    vqq=np.stack([vss,2*np.cos(2*v)*vss-4*np.sin(2*v)*vs**2,
                  4*np.cos(4*v)*vss-16*np.sin(4*v)*vs**2])
    a=u-tau*(par[:3]@vals);aq=-tau*(par[:3]@vq);aqq=-tau*(par[:3]@vqq)
    au=np.ones_like(s);auu=0*s;aqu=0*s
    for c,i in [(-2.,3),(2.,4)]:
        f,d,dd=smooth_patch(q,c,1.65);v0=tau*par[i];sn=np.sin(u);co=np.cos(u)
        a+=v0*f*sn;aq+=v0*d*sn;aqq+=v0*dd*sn;au+=v0*f*co;auu-=v0*f*sn;aqu+=v0*d*co
    return q,qs,qss,a,aq*qs,au,aqq*qs*qs+aq*qss,aqu*qs,auu


class Family:
    def __init__(self,ts):
        self.ts=ts;self.curves=[b.Curve(P,t) for t in ts]
    def read(self,z,s,u,report=False):
        jets=[];mj=1.
        for t,C in zip(self.ts,self.curves):
            q,qs,qss,a,ass,au,asss,asu,auu=registry(s,u,t,z)
            j=C.geometry(q,a)[0];X,S,U,SS,SU,UU=wave_jets(j,*control(z,t))
            m=lambda v,B:v[:,None]*B
            jj=np.stack([X,m(qs,S)+m(ass,U),m(au,U),
                m(qs*qs,SS)+m(2*qs*ass,SU)+m(ass*ass,UU)+m(qss,S)+m(asss,U),
                m(qs*au,SU)+m(ass*au,UU)+m(asu,U),m(au*au,UU)+m(auu,U)])
            mj=min(mj,float(np.min(qs*au)));jets.append(jj if report else b.matrix(jj))
        return np.stack(jets),mj


def observe(W,z,lay,shift):
    s,u=b.layout(*lay,shift,P);J,mj=W.read(z,s,u,True);I=np.stack([b.matrix(x) for x in J])
    G,_,_=b.comparison(I);budget=geometry_budget(z);r=budget['D0']/10
    vals=[b.report(j,G,r) for j in J]
    return dict(error=max(v['error'] for v in vals),curv=max(v['curv'] for v in vals),balls=np.max([v['balls'] for v in vals],axis=0).tolist(),
           budget=budget,chart_min=mj,frames=vals)


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2])
    old=json.load(open('previous/summary.json'))
    assert old['certificate']['n']==12288 and np.max(np.abs(old['controls']))==0
    ts=np.linspace(0.,1.,9);work=Family(ts[::2]);held=Family(ts)
    z=np.zeros(3*NGEOM+7);z[-7]=.30
    result=dict(recovered=old['certificate'],stages=[])
    def save():
        (out/'summary.json').write_text(json.dumps(result,indent=2,default=lambda v:v.item())+'\n')
    prev=observe(held,z,cfg['guard'],.141)
    result['starting_chart_and_world']=prev;save()
    print('AMBIENT_BISHOP_START',json.dumps({k:v for k,v in prev.items() if k!='frames'}),flush=True)
    for it in range(cfg['stages']):
        s,u=b.layout(*cfg['work'],.139+it*.097,P)
        I,_=work.read(z,s,u);G,ev,V=b.comparison(I);err=abs(ev-1).ravel()
        # Include all endpoint directions near the top along both arms and the middle, plus interior times.
        order=np.argsort(err);idx=np.unique(np.r_[order[-700:],order[::max(1,len(order)//760)]])
        tt,ii,side=np.unravel_index(idx,ev.shape);v=V[tt,ii,:,side];value=ev[tt,ii,side];sg=np.sign(value-1)
        deriv=[]
        for j in range(len(z)):
            zz=z.copy();zz[j]+=1e-5;I1,_=work.read(zz,s,u);dI=I1[tt,ii]-I[tt,ii]
            dg=(I1[0,ii]+I1[-1,ii])/2-G[ii]
            deriv.append(sg*np.einsum('ni,nij,nj->n',v,dI-value[:,None,None]*dg,v)/1e-5)
        # L1 step penalty removes unconstrained opposite ambient actions across both ends.
        n=len(z);D=np.stack(deriv,axis=1);m=len(idx)
        A=np.block([[D,np.zeros((m,n)),-np.ones((m,1))],
                [np.eye(n),-np.eye(n),np.zeros((n,1))],[-np.eye(n),-np.eye(n),np.zeros((n,1))]])
        bounds=[]
        for j in range(n):
            size=.009 if j<3*NGEOM else .055 if j<n-2 else .018
            bounds.append((-size,size))
        opt=linprog(np.r_[np.zeros(n),np.full(n,.003),1.],A_ub=A,b_ub=np.r_[-err[idx],np.zeros(2*n)],
              bounds=bounds+[(0,None)]*n+[(0,None)],method='highs')
        if not opt.success:raise ValueError(opt.message)
        step=opt.x[:n];best=prev['error'];pick=None;rows=[]
        for amp in [1.,.55,.26,.11,.04]:
            zz=z+amp*step;val=observe(held,zz,cfg['guard'],.141);g=val['budget']
            # The material lift is triangular with strictly positive derivatives
            # in both true coordinate circles; the displayed analytic bound covers all times.
            jac=(1-2*max(abs(zz[-2:]))) * (1-.5*(abs(zz[-4])+abs(zz[-3])))
            ok=(jac>.4 and g['margin']>.002 and g['displacement_margin']>.002 and g['hausdorff']>.003 and
                max(val['balls'])<3e-7 and .1*g['D0']*val['curv']<.995)
            rows.append([amp,val['error'],val['curv'],g['margin'],g['displacement_margin'],bool(ok)])
            if ok and val['error']<best-1e-8:best=val['error'];pick=(zz,val)
        if pick is not None:z,prev=pick
        rec=dict(it=it,old_work=float(err.max()),linear=float(opt.x[-1]),rows=rows,accepted=pick is not None,
           error=prev['error'],step=step.tolist(),z=z.tolist())
        result['stages'].append(rec);save();print('AMBIENT_BISHOP_STEP',json.dumps({k:v for k,v in rec.items() if k not in ['step','z']},default=lambda v:v.item()),flush=True)
    result['held']=[observe(held,z,g,sh) for g,sh in zip(cfg['held'],[.191,.357])]
    result['controls']=z.tolist()
    result['max_physical_coeff']=float(np.max(abs(z[:-7])))
    print('AMBIENT_BISHOP_HELD',json.dumps([{k:v for k,v in q.items() if k!='frames'} for q in result['held']]),flush=True);save()
    np.savez_compressed(out/'recover.npz',controls=z,frequencies=FREQ,phase=BIAS,origin=ORIGIN,times=ts)

if __name__=='__main__':main()
