"""Optimize the shears with the cap height eliminated by its real annular area on each physical stage."""
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
import r939_apply_two_global_triangular_horizontal_shears_to_the_actual_area_balanced_spindle_and_differentiate_its_full_principal_forms as shape
import r939_step_the_true_horizontal_sections_of_the_entire_spindle_motion_while_preserving_the_marked_caps_and_measuring_every_area_and_boundary_energy as horizontal


class Stage:
    def __init__(self,F,m,j,op):
        self.F,self.m,self.j,self.s,self.r,self.op=F,m,j,j/16,op['r'],op
        g=horizontal.fitting.shifted_reference(m,j)
        self.white=np.linalg.inv(np.linalg.cholesky(g))
        self.band=shape.schedule(self.s)

    def read(self,controls,derivatives=False,old=False):
        C=np.tensordot(self.band,controls,axes=1);F=self.F;m=self.m
        V=shape.Shear(F,C,self.op['z_grid'],self.op['horizontal_grid']);base=V.Y
        lo,hi=self.op['window']
        root=shape.balanced.Vertical(base,m.w,m.area0,lo,hi);d=root.root(self.op['bracket'])
        Y=shape.transform_vertical(base,d,lo,hi);den=np.sqrt(np.linalg.det(Y['G']))
        mu,e=np.linalg.eigh(self.white@Y['G']@self.white.transpose(0,2,1))
        vr=self.white.transpose(0,2,1)@e
        A=(den[:,None,None]*Y['inv']).reshape(-1,m.nq,2,2).mean(axis=1)
        if old and abs(d)<1e-12:
            U,L,pot,stream,flux=[F[k] for k in ('upper','lower','primal','stream','flux')]
        else:
            U,L,pot,stream,flux,_=m.solve(A,F['hard_trace'])
        pairs=[eigh(L,m.U0),eigh(m.L0,U)]
        high=np.max(abs(Y['K']),axis=1);gn=np.max(abs(np.log(mu)),axis=1)
        rec=dict(step=self.j,correction=d,area_ratio=float(m.w@den/m.area0),gram=float(abs(mu-1).max()),log_gram=float(gn.max()),
                 peak_curvature=float(high.max()),energy=[float(v[0][-1]) for v in pairs])
        rows=[]
        if derivatives:
            ww,wp,wpp=shape.balanced.window(base['X'][:,2],lo,hi)
            tz=base['T'][:,:,2];wT=wp[:,None]*tz
            wH=wp[:,None,None]*base['acc'][:,:,:,2]+wpp[:,None,None]*tz[:,:,None]*tz[:,None,:]
            S=(m.w*den)[:,None,None]*(Y['inv']@Y['T'])
            area_s=V.pull(S);area_d=root.derivative(d);height_row=-area_s/area_d
            gp=m.gradient(pot);gd=m.gradient(stream);gd[:,1]+=flux
            for side,(lam,vv) in enumerate(pairs):
                for ratio,v in zip(lam[-3:],vv[:,-3:].T):
                    g=np.repeat((gp if side else gd)@v,m.nq,axis=0)
                    p=np.einsum('nij,nj->ni',Y['inv'],g)
                    S=(m.w*den)[:,None,None]*(np.einsum('ni,ni->n',g,p)[:,None,None]*(Y['inv']@Y['T'])
                                             -2*p[:,:,None]*np.einsum('ni,nij->nj',p,Y['T'])[:,None,:])
                    value=(V.pull(S)+np.sum(S[:,:,2]*wT)*height_row)*(-ratio if side else -1)
                    rows.append((0,ratio-1,value))
            for kind,values in ((1,high),(2,gn)):
                order=np.argsort(values)[::-1];X=Y['X'];azi=np.arctan2(X[:,1],X[:,0])
                bins=np.c_[np.floor(X[:,2]*41),np.floor((azi+np.pi)*14/np.pi)]
                _,take=np.unique(bins[order],axis=0,return_index=True)
                for j in order[np.sort(take)[:self.op['sites']]]:
                    for k in (0,1):
                        if kind==1:
                            kap=Y['K'][j,k];sg=1 if kap>=0 else -1
                            slope=shape.height_bend(Y,j,k,wT,wH)
                            grad=self.r*sg*(V.bend(Y,j,k)+slope*height_row)
                            rows.append((1,self.r*abs(kap)-1,grad))
                        else:
                            val=mu[j,k];v=vr[j,:,k];sg=1 if val>=1 else -1
                            slope=2*(v@Y['T'][j,:,2])*(v@wT[j])
                            rows.append((2,sg*np.log(val),sg*(V.metric(Y,j,v)+slope*height_row)/val))
            # Protect terminal pole separation directly in the finite physical evaluation.
            rec['area_height_derivative']=float(area_d)
        return rec,rows,Y,(U,L,pot,stream,flux)


def components(records,r):
    return np.array([[max(v['energy'])-1,max(0.,r*v['peak_curvature']-1),v['log_gram']] for v in records])


def direction(data,stages,C,weights,trust):
    n=C.size;nf=len(data);total=n+3*(nf+1);rows=[];rhs=[]
    for j,(stage,entry) in enumerate(zip(stages,data)):
        for kind,v,local in entry[1]:
            g=np.zeros(total);g[:n]=(stage.band[:,None]*local.ravel()[None,:]).ravel()
            g[n+3*j+kind]=-1;rows.append(g);rhs.append(-v)
        for k in range(3):
            g=np.zeros(total);g[n+3*j+k]=1;g[n+3*nf+k]=-1;rows.append(g);rhs.append(0.)
    E=np.eye(n);Z=np.zeros((n,total-n))
    matrix=np.r_[np.pad(np.array(rows),((0,0),(0,n))),np.c_[E,Z,-E],np.c_[-E,Z,-E]]
    cost=np.r_[np.zeros(n),np.tile(weights/nf,nf),weights,np.full(n,.004/n)]
    res=linprog(cost,A_ub=matrix,b_ub=np.r_[rhs,np.zeros(2*n)],bounds=[(-trust,trust)]*n+[(0,None)]*(total),
                method='highs')
    if not res.success:raise ArithmeticError(res.message)
    return res.x[:n].reshape(C.shape),float(res.fun)
