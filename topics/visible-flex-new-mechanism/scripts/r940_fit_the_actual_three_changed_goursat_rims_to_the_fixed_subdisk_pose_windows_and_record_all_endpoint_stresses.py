"""Read actual changed upper fields and move their real middle pose within hard-point constraints.

The rigid-pose search is numerical. Its objective uses the previously certified finite intrinsic
upper prices and fixed lower sphere data. It does not infer an isometry from a feasible point.
"""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
import develop

R=.397
K=1.000002
KEPT=np.array([*range(49),*(49+j for j in (3,9,15,21))])
FREE=np.array([j for j in range(73) if j not in KEPT])
SIGNS=[(0,0,1), (0,0,-1),(-1,1,-1),(1,-1,-1),(-1,0,-1),(1,0,-1),(0,-1,-1),(0,1,-1)]
POSES=[([[1215,-866,-438],[-30,-735,1370],[-970,-1062,-591]],1555,[-.442368,-.294912,1.345398]),
       ([[-775,-1282,226],[-1150,551,-818],[610,-590,-1255]],1515,[.221184,-.368640,1.411815]),
       ([[183,866,-1662],[-542,1623,786],[1794,402,407]],1883,[.082944,-.405504,1.564507])]
def upper(data,c,root,index):
    name=root/f'wide-{index}-640'
    ch=develop.PhysicalChart(name,640)
    # Material u+j*pi/12 is evaluated at static direction u+pi/4, exactly three steps on this grid.
    # The true cap at stage t is rotated back about z by t. Its pole is the origin of pose variables.
    read=develop.world(ch,c,256,24)
    rot=Rotation.from_rotvec([0,0,-np.pi/4]).as_matrix()
    rimpos=(np.roll(read['six'][-1,0],-3,axis=0)-[0,0,c['height']])@rot.T
    rimnorm=np.roll(read['normals'][-1],-3,axis=0)@rot.T
    X=data['upper'].astype(float)*1e-6;N=data['normal'].astype(float)*1e-6
    fixed_err=[np.max(np.abs(rimpos[[3,9,15,21]]-X[49+np.array([3,9,15,21])])),
               np.max(np.abs(rimnorm[[3,9,15,21]]-N[49+np.array([3,9,15,21])]))]
    assert max(fixed_err)<1e-6,fixed_err
    xdelta=rimpos-X[49:];ndelta=rimnorm-N[49:]
    X[49:]=rimpos;N[49:]=rimnorm
    return X,N/np.linalg.norm(N,axis=1)[:,None],xdelta,ndelta,read['six'][-1],fixed_err
def normal_loss(s):
    t=np.minimum(1.,abs(s))
    return R*(np.arcsin(t)-t)
class Model:
    def __init__(self,X,N,data):
        self.X=X;self.N=N
        self.Y=data['lower']*1e-6
        n=data['lower_normal']*1e-6
        self.M=n/np.linalg.norm(n,axis=1)[:,None]
        self.prices=data['distance']*1e-6*K
        self.lower_loss=normal_loss(self.M[:,2])
    def values(self,A,b):
        U=self.X@A.T;n=self.N@A.T
        obs=[]
        for row,(s,t,sign) in enumerate(SIGNS):
            d=(U+s*R*n+b)[:,None,:]-(self.Y+t*R*self.M)[None,:,:]
            length=np.linalg.norm(d,axis=2)
            if row==0:obs.append(length-self.prices)
            else:obs.append((2*R if row<4 else R)-length)
        z=U[:,None,2]+b[2]-self.Y[None,:,2]
        loss=normal_loss(n[:,2])[:,None]+self.lower_loss[None,:]
        obs.append(z+loss-self.prices);obs.append(-z+loss-self.prices)
        return np.stack(obs)
    def gradients(self,A,b,rows):
        gate,src,dst=rows.T;U=self.X[src]@A.T;n=self.N[src]@A.T
        gx=np.zeros_like(U);gn=np.zeros_like(U)
        for row,(s,t,sign) in enumerate(SIGNS):
            use=gate==row
            if np.any(use):
                d=U[use]+s*R*n[use]+b-self.Y[dst[use]]-t*R*self.M[dst[use]]
                gx[use]=sign*d/np.maximum(1e-20,np.linalg.norm(d,axis=1)[:,None])
                gn[use]=s*R*gx[use]
        use=gate>=8
        if np.any(use):
            gx[use,2]=np.where(gate[use]==8,1.,-1.)
            z=n[use,2];length=np.linalg.norm(n[use,:2],axis=1)
            gn[use,2]=R*np.sign(z)*(1/np.maximum(1e-12,length)-1)
        gn-=np.sum(gn*n,axis=1)[:,None]*n
        J=np.column_stack((np.cross(U,gx)+np.cross(n,gn),gx))
        return J,gx,gn
def active(g,N=320):
    groups=[]
    for i,arr in enumerate(g):
        ids=np.argpartition(arr.ravel(),-N)[-N:]
        s,t=np.unravel_index(ids,arr.shape)
        groups.append(np.column_stack((np.full(N,i),s,t)))
    return np.vstack(groups)
def fit(model,A,b,case,base):
    history=[];best=None;tr=.09
    for step in range(16):
        g=model.values(A,b);mx=float(np.max(g));rows=active(g)
        # Keep every fixed-row gate nonpositive if it already passes, to preserve the geometric
        # meaning of the Goursat release. Price-free soft penalties on all 73 rows are kept separate.
        hard=np.where(np.isin(rows[:,1],KEPT))[0]
        fixed=g[:,KEPT,:];hx=float(np.max(fixed))
        rr=rows.T
        J,_,_=model.gradients(A,b,rows)
        obj=np.r_[np.zeros(6),1.]
        Jcap=np.vstack((np.column_stack((J,-np.ones(len(J)))),np.column_stack((J[hard],np.zeros(len(hard))))))
        rhs=np.r_[-g[tuple(rr)],max(0,hx)-g[tuple(rr[:,hard])]]
        res=linprog(obj,A_ub=Jcap,b_ub=rhs,bounds=[(-tr,tr)]*6+[(None,None)],method='highs')
        feas=res.success;entry=dict(step=step,max=mx,fixed=hx,trust=tr,LP=bool(feas))
        if not feas:history.append(entry);break
        cost=-res.ineqlin.marginals[:len(rows)]
        J,gx,gn=model.gradients(A,b,rows)
        gx*=cost[:,None];gn*=cost[:,None]
        sx=np.zeros((73,3));sn=sx.copy()
        np.add.at(sx,rows[:,1],gx@A);np.add.at(sn,rows[:,1],gn@A)
        best=(rows,cost,sx,sn,J)
        dx=res.x[:6]
        accepted=False
        for scale in (1.,.5,.25,.125,.0625,.03125,.015625):
            Q=Rotation.from_rotvec(scale*dx[:3]).as_matrix()@A
            B=b+scale*dx[3:]
            h=model.values(Q,B);val=float(h.max());fixedh=float(h[:,KEPT,:].max())
            if val<mx-1e-9 and fixedh<=max(5e-9,hx+1e-9):
                A,b=Q,B;entry.update(scale=scale,new=val,new_fixed=fixedh)
                tr=min(.13,tr*1.35) if scale>=.5 else max(.00008,tr*.65)
                accepted=True;break
        history.append(entry)
        if not accepted:
            tr*=.23
            if tr<2e-5:break
    g=model.values(A,b);rows=active(g)
    J,gx,gn=model.gradients(A,b,rows)
    order=np.argsort(-g[tuple(rows.T)])
    lines=[]
    for j in order[:20]:
        gate,src,dst=map(int,rows[j]);lines.append(dict(residual=float(g[gate,src,dst]),gate=gate,cap=src,lid=dst,
               upper_position_gradient=(gx[j]@A).tolist(),upper_normal_gradient=(gn[j]@A).tolist()))
    # Covectors at the final pose, including the multiplier for the protecting square constraints.
    hard=np.where(np.isin(rows[:,1],KEPT))[0]
    cap=np.vstack((np.column_stack((J,-np.ones(len(J)))),np.column_stack((J[hard],np.zeros(len(hard))))))
    mx=float(g.max());hx=float(g[:,KEPT,:].max())
    rhs=np.r_[-g[tuple(rows.T)],max(0,hx)-g[tuple(rows.T[:,hard])]]
    dual=linprog(np.r_[np.zeros(6),1.],A_ub=cap,b_ub=rhs,bounds=[(-.001,.001)]*6+[(None,None)],method='highs')
    cost=np.zeros(len(rows))
    if dual.success:
        cost=-dual.ineqlin.marginals[:len(rows)].copy()
        cost[hard]-=dual.ineqlin.marginals[len(rows):]
    sx=np.zeros((73,3));sn=sx.copy()
    np.add.at(sx,rows[:,1],(gx@A)*cost[:,None]);np.add.at(sn,rows[:,1],(gn@A)*cost[:,None])
    # Positive residuals expose necessary displacement prices at this fixed pose. Position/normal gradients
    # are in coordinates of the midpoint member before the arbitrary pose A.
    np.savez_compressed(base/f'pose-{case}.npz',A=A,pole=b,residual=g,rows=rows,weight=cost,sx=sx,sn=sn,
                        position_gradient=gx@A,normal_gradient=gn@A)
    rec=dict(case=case,peak=mx,fixed_peak=hx,free_peak=float(g[:,FREE].max()),gate_peaks=g.max(axis=(1,2)).tolist(),
             rotation=A.tolist(),pole=b.tolist(),active=lines,history=history)
    (base/f'pose-{case}.json').write_text(json.dumps(rec))
    print('ACTUAL_CHANGED_UPPER_POSE',case,mx,hx,lines[0],len(history),flush=True)
    return rec
def main(src,root,out,index,extras):
    out.mkdir(exist_ok=True,parents=True)
    c=json.loads((root/'input.json').read_text());develop.prior.Q=c['square'];develop.prior.WIDTH=c['outer']-c['square']
    with np.load(src) as data:
        X,N,dx,dn,six,fixed=upper(data,c,root/'wide-fields',index);m=Model(X,N,data)
    extra=[p for path in extras for p in json.loads(path.read_text())['admitted_finite_relaxation']]
    poses=POSES+[(p['rotation_numerator'],p['denominator'],np.array(p['translation'])*1e-6) for p in extra]
    np.savez_compressed(out/'actual-midpoint.npz',X=X,N=N,rim_difference=dx,normal_difference=dn,static_rim_six=six,
                        source_labels=np.arange(73),fixed=KEPT,free=FREE,lower=m.Y,lower_normals=m.M,prices=m.prices)
    print('ACTUAL_MIDDLE_RIM',index,c['strengths'][index],fixed,
          np.linalg.norm(dx,axis=1).max(),np.linalg.norm(dn,axis=1).max(),flush=True)
    result=[]
    for i,(num,den,b) in enumerate(poses):
        A=np.asarray(num)/den;b=np.asarray(b)
        g=m.values(A,b)
        print('UNCHANGED_POSE_GOURSAT',i,g.max(),g[:,KEPT,:].max(),flush=True)
        result.append(fit(m,A,b,i,out))
    (out/'summary.json').write_text(json.dumps(result))
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]),int(sys.argv[4]),[Path(x) for x in sys.argv[5:]])
