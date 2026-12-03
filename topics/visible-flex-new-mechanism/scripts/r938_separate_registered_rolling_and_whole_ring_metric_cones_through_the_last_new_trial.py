"""Exchange physical supports on two registered grids; retain the final actual cone and chord residuals."""
import numpy as np
from scipy.optimize import linprog
import r938_optimize_one_physical_bridge_against_its_two_complete_tangent_averages as old


def ave(S,a):
    return np.sum(a*S.weights,axis=1)


def inspect(S,W,r):
    d=old.inspection(W,np.ones(S.na)/S.na,r)
    g=d['g'];d['A']=ave(S,g[...,0,0]);d['G']=ave(S,g[...,1,1])
    R=np.stack((d['A']**-.5,d['G']**-.5),axis=-1)[:,None]
    vals,V=np.linalg.eigh(g*R[...,None]*R[...,None,:])
    d['ev']=vals;d['rays']=V*R[...,None]
    return d


class Local:
    def __init__(self,S,x,op,err):
        self.S,self.x,self.opt=S,x,op;self.W=S.state(x);self.old=inspect(S,self.W,op['r'])
        self.cloud=old.physical_cloud(S,self.W,x[-1])
        self.pairs,_=old.ball_read(self.cloud,op['r'],op['pair_rows'])
        self.soft=[];self.hard=[];g=self.old
        self.R=np.stack((g['A']**-.5,g['G']**-.5),axis=-1)
        R=self.R[:,None,:];self.B=g['g']*R[...,None]*R[...,None,:]
        self.mean0=S.means(g['T'],g['U'])
        self.ain=np.sqrt(max(1-err,.0001));self.bup=np.sqrt(1+err)
        old.ConvexModel.geometry_rows(self);self.add_pairs(self.W,x[-1])
        for k,sg in ((0,-1),(1,1)):
            ids=old.worst(sg*g['ev'][...,k],op['metric_rows'])
            self.rays(g,ids,g['rays'][...,k].reshape(-1,2)[ids])

    add_pairs=old.ConvexModel.add_pairs

    def rays(self,d,ids,z):
        S=self.S;g=self.old;a,b=z.T;st=ids//S.na
        T,U=[g[k].reshape(-1,3)[ids] for k in ('T','U')]
        T1,U1=[d[k].reshape(-1,3)[ids] for k in ('T','U')]
        m0=a[:,None]*T+b[:,None]*U;m1=a[:,None]*T1+b[:,None]*U1
        v0=np.sqrt(a*a*g['A'][st]+b*b*g['G'][st]);v1=np.sqrt(a*a*d['A'][st]+b*b*d['G'][st])
        at,au=self.mean0;bt,bu=S.means(d['T'],d['U'])
        A=ave(S,old.dot(g['T'],d['T']));B=ave(S,old.dot(g['U'],d['U']))
        high=S.world(1,ids,old.unit(m1)*a[:,None])+S.world(2,ids,old.unit(m1)*b[:,None])
        high-=self.bup*(a[:,None]**2*at[st]+b[:,None]**2*au[st])/v0[:,None]
        high0=old.dot(old.unit(m1),m0)-self.bup*v0
        low=self.ain*(a[:,None]**2*bt[st]+b[:,None]**2*bu[st])/v1[:,None]
        low-=S.world(1,ids,old.unit(m0)*a[:,None])+S.world(2,ids,old.unit(m0)*b[:,None])
        low0=self.ain*(a*a*A[st]+b*b*B[st])/v1-np.linalg.norm(m0,axis=1)
        self.soft.extend(((high/v0[:,None],high0/v0,'metric'),(low/v0[:,None],low0/v0,'metric')))

    def audit(self,dx,add):
        S=self.S;g=self.old;W=S.state(self.x+dx);d=inspect(S,W,self.opt['r']);R=self.R[:,None,:]
        mixed=old.dot(g['T'],d['T']);other=old.dot(g['U'],d['U'])
        A=old.diagonal(ave(S,mixed)/g['A'],ave(S,other)/g['G'])[:,None]
        V=old.diagonal(d['A']/g['A'],d['G']/g['G'])[:,None]
        M=d['g']*R[...,None]*R[...,None,:];C=g['D']@d['D'].swapaxes(-1,-2)
        C=(C+C.swapaxes(-1,-2))*.5*R[...,None]*R[...,None,:]
        I=np.eye(2);P=self.bup**2*old.quartic_product(A,A)-old.quartic_product(M,I)
        Q=old.quartic_product(C,C)-self.ain**2*old.quartic_product(V,self.B)
        report={}
        for name,coef in (('upper',P),('lower',Q)):
            z=[old.minimum_quartic(c) for c in coef.reshape(-1,5)]
            val=np.array([y[0] for y in z]);rays=np.array([y[1] for y in z]);ids=old.worst(-val,self.opt['new_cuts'])
            report[name]=float(val.min())
            if add:self.rays(d,ids,rays[ids]*self.R[ids//S.na])
        for name,B in (('physical_support',C),('mean_support',np.broadcast_to(A,C.shape))):
            v,z=old.smallest(B);report[name]=float(v.min())
            if add:
                ids=old.worst(-v,self.opt['new_cuts']);self.rays(d,ids,z.reshape(-1,2)[ids]*self.R[ids//S.na])
        cloud=old.physical_cloud(S,W,self.x[-1]+dx[-1]);new,balls=old.ball_read(cloud,self.opt['r'],self.opt['pair_rows'])
        self.pairs=np.unique(np.vstack((self.pairs,new)),axis=0)
        if add:self.add_pairs(W,self.x[-1]+dx[-1])
        if len(self.pairs):
            i,j=self.pairs.T;base=self.cloud;D0=base['X'][j]-base['X'][i];D=cloud['X'][j]-cloud['X'][i]
            T0=base['D'][i];T=cloud['D'][i];xi=(np.linalg.pinv(T0.swapaxes(1,2))@D0[...,None])[...,0]
            z=D-np.einsum('pi,pij->pj',xi,T);normal=old.dot(z,cloud['N'][i])
            sq=old.dot(D,D);good=sq>1e-18
            if np.any(good):
                raw=2*self.opt['r']*abs(normal[good])/sq[good]
                tan=2*self.opt['r']*np.linalg.norm((z-normal[:,None]*cloud['N'][i])[good],axis=1)/sq[good]
                movement=old.dot(D-D0,D-D0)[good]/sq[good];total=np.hypot(raw,tan)+movement
                j=int(np.argmax(total));report['worst_pair']=[float(a[j]) for a in (raw,tan,movement,total)]
            report['zero_pair_count']=int(np.sum(~good))
        report['true_normal_margins']=[y['margin'] for y in balls]
        report['finite_metric_cone_pass']=bool(min(report[k] for k in ('upper','lower','physical_support','mean_support'))>=-5e-10)
        return report


def direction(spaces,x,opt,weights):
    spaces=list(spaces)
    err=max(float(np.max(abs(inspect(S,S.state(x),opt['r'])['ev']-1))) for S in spaces)
    models=[Local(S,x,opt,err) for S in spaces]
    names=('metric','curvature','pair');nx=len(x);info=[];last=None
    for it in range(opt['sweeps']):
        M=[];rhs=[];cap={name:0. for name in names}
        for o in models:
            for jac,val,name in o.soft:
                if name in cap:cap[name]=max(cap[name],float(max(val)))
        for o in models:
            for jac,val,name in o.soft:
                row=np.zeros((len(val),nx+4));row[:,:nx]=jac
                if name in names:
                    j=names.index(name);s=max(cap[name],1.) if name!='metric' else .25
                    row[:,nx+j]=s
                    rhs.extend(cap[name]-val)
                else:rhs.extend(np.maximum(0.,val)-val)
                M.append(row)
            for jac,ub in o.hard:
                M.append(np.pad(jac,((0,0),(0,4))));rhs.extend(ub)
        limits=np.full(nx,opt['coefficient_trust']);limits[-1]=opt['height_step']
        H=x[-1]+spaces[0].base_pole
        iden=np.eye(nx);trust=np.zeros((nx*2,nx+4));trust[:,:nx]=np.vstack((iden,-iden))
        trust[:,-1]=-np.r_[limits,limits];M.append(trust);rhs.extend(np.zeros(nx*2))
        bounds=[(-l,l) for l in limits];bounds[-1]=(max(-limits[-1],.85-H),min(limits[-1],1.22-H))
        bounds.extend([(0.,.75)]*3+[(0.,1.)])
        result=linprog(np.r_[np.zeros(nx),-np.array(weights),opt['trust_cost']],A_ub=np.vstack(M),
            b_ub=np.array(rhs),bounds=bounds,method='highs',options={'time_limit':opt['lp_seconds']})
        row=dict(exchange=it,status=int(result.status),message=result.message,category_caps=cap,old_gram_error=err)
        info.append(row)
        if not result.success:break
        last=result.x[:nx];row.update(predicted_gains=result.x[nx:nx+3].tolist(),trust=float(result.x[-1]))
        try:row['actual_new_cones']=[o.audit(last,add=it+1<opt['sweeps']) for o in models]
        except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:
            row['actual_cone_failure']=repr(exc);break
        if all(a['finite_metric_cone_pass'] for a in row['actual_new_cones']):break
    return last,info
