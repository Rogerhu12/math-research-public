"""Reuse R894/R890 variational forms on retained actual annular triangle fields.

No geometry is sampled here. The caller supplies actual pointwise Gram matrices
on the saved triangle rule. Numerical quadrature is never a directed enclosure.
"""
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import splu
from scipy.linalg import eigh

def sym(a):return (a+a.T)*.5

class Forms:
    def __init__(self,triangles,gradients,area,angular_count,boundary,gram,
                 barycentric=None,rule_weights=None):
        self.tri=np.asarray(triangles,dtype=np.int64)
        self.grad=np.asarray(gradients,float)
        self.area=np.asarray(area,float)
        self.na=int(angular_count)
        self.n=int(self.tri.max())+1
        self.nt=len(self.tri)
        if barycentric is None:
            barycentric=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
        self.bary=np.asarray(barycentric,float)
        self.nq=len(self.bary)
        if rule_weights is None:rule_weights=np.full(self.nq,1/self.nq)
        self.rule=np.asarray(rule_weights,float)
        if (self.tri.shape!=(self.nt,3) or self.grad.shape!=(self.nt,3,2)
            or self.bary.shape!=(self.nq,3) or self.rule.shape!=(self.nq,)
            or self.area.shape!=(self.nt,) or self.na<3
            or self.n%self.na or np.min(self.area)<=0 or np.min(self.rule)<=0
            or abs(self.rule.sum()-1)>5e-14 or np.max(abs(self.bary.sum(axis=1)-1))>5e-14
            or np.min(self.bary)<0):
            raise ValueError('Invalid complete periodic annular mesh or positive rule')
        self.boundary=np.r_[np.arange(self.na),self.n-self.na+np.arange(self.na)]
        self.free=np.arange(self.na,self.n-self.na)
        self.P=np.asarray(boundary,float)
        if self.P.ndim!=2 or self.P.shape[0]!=2*self.na:
            raise ValueError('Both actual periodic rim traces are required')
        self.weights=self.area[:,None]*self.rule[None,:]
        self.rows=np.repeat(self.tri,3,axis=1).ravel()
        self.cols=np.tile(self.tri,(1,3)).ravel()
        self.G=np.asarray(gram,float).reshape(self.nt,self.nq,2,2)
        if not np.isfinite(self.G).all() or np.max(abs(self.G-self.G.swapaxes(-1,-2)))>5e-11:
            raise ValueError('Actual metric must be finite and symmetric')
        eigen=np.linalg.eigvalsh(self.G)
        if eigen.min()<=0:raise ArithmeticError('Actual metric loses positivity')
        self.inv=np.linalg.inv(self.G)
        self.d=np.sqrt(np.linalg.det(self.G))
        self.A=self.d[:,:,None,None]*self.inv
        self.K=self.matrix(np.einsum('tq,tip,tqpr,tjr->tij',self.weights,self.grad,self.A,self.grad))
        self.M=self.matrix(np.einsum('tq,qi,qj->tij',self.weights*self.d,self.bary,self.bary))
        self.loads=np.zeros((2*self.n,self.P.shape[1]))
        hu=2*np.pi/self.na
        for j,sg in ((0,-1.),(1,1.)):
            f=self.P[j*self.na:(j+1)*self.na]
            edge=sg*hu*(4*f+np.roll(f,1,axis=0)+np.roll(f,-1,axis=0))/6
            nodes=np.arange(self.na) if j==0 else self.n-self.na+np.arange(self.na)
            self.loads[nodes]=edge

    def matrix(self,local):
        return sparse.coo_matrix((local.ravel(),(self.rows,self.cols)),shape=(self.n,self.n)).tocsc()

    def values(self,nodal):
        return np.einsum('qi,ti...->tq...',self.bary,np.asarray(nodal)[self.tri])

    def gradients(self,nodal):
        return np.einsum('tip,ti...->tp...',self.grad,np.asarray(nodal)[self.tri])

    def primal(self,mu):
        if mu<0:raise ValueError('Nonnegative screening is required')
        B=self.K+mu*self.M
        fac=splu(B[self.free][:,self.free])
        C=np.zeros((self.n,self.P.shape[1]));C[self.boundary]=self.P
        C[self.free]=fac.solve(-(B[self.free][:,self.boundary]@self.P))
        U=sym(C.T@(B@C))
        return dict(mu=float(mu),upper=U,potential=C,
                    primal_residual=float(np.max(abs((B@C)[self.free]))))

    def screened(self,mu):
        if mu<=0:raise ValueError('Positive mass required for the independent flux')
        state=self.primal(mu)
        divweight=np.sum(self.weights/(mu*self.d),axis=1)
        blocks=[]
        for a,b in ((0,0),(0,1),(1,1)):
            local=np.einsum('tq,qi,qj->tij',self.weights*self.G[:,:,a,b]/self.d,self.bary,self.bary)
            local+=divweight[:,None,None]*self.grad[:,:,a,None]*self.grad[:,None,:,b]
            blocks.append(self.matrix(local))
        H=sparse.bmat([[blocks[0],blocks[1]],[blocks[1].T,blocks[2]]],format='csc')
        F=splu(H).solve(self.loads)
        linear=self.loads.T@F
        lower=sym(linear+linear.T-F.T@(H@F))
        state.update(lower=lower,flux=F.reshape(2,self.n,-1),
                     flux_residual=float(np.max(abs(H@F-self.loads))),
                     bracket_gap_eigenvalues=np.linalg.eigvalsh(state['upper']-lower))
        return state

    def products(self,retained_potential):
        """Reuse the already solved unscreened potentials; only the Poisson adjoints are new."""
        C=np.asarray(retained_potential,float)
        if C.shape!=(self.n,self.P.shape[1]):
            raise ValueError('Need every retained unscreened load, including the exact common constant')
        if np.max(abs(C[self.boundary]-self.P))>5e-12:
            raise ValueError('Retained potentials have different hard traces')
        residual=float(np.max(abs((self.K@C)[self.free])))
        Z=np.zeros_like(C)
        Z[self.free]=splu(self.K[self.free][:,self.free]).solve((self.M@C)[self.free])
        return dict(potential=C,poisson=Z,mass_response=sym(C.T@(self.M@C)),
                    retained_harmonic_residual=residual,
                    poisson_residual=float(np.max(abs((self.K@Z-self.M@C)[self.free]))))

    def stress(self,state,vector,kind):
        """Weighted metric covector Q: d(value)=sum Q_ij dG_ij at the original points."""
        v=np.asarray(vector,float)
        if kind=='primal':
            u=state['potential']@v
            gu=self.gradients(u)[:,None,:]
            aff=np.einsum('tqij,tqj->tqi',self.inv,np.broadcast_to(gu,(self.nt,self.nq,2)))
            density=np.sum(gu*aff,axis=2)+state['mu']*self.values(u)**2
            Q=.5*density[:,:,None,None]*self.inv-aff[:,:,:,None]*aff[:,:,None,:]
            return self.weights[:,:,None,None]*self.d[:,:,None,None]*Q
        if kind=='dual':
            qnode=np.einsum('ank,k->an',state['flux'],v)
            q=np.stack((self.values(qnode[0]),self.values(qnode[1])),axis=2)
            div=self.gradients(qnode[0])[:,0]+self.gradients(qnode[1])[:,1]
            cost=np.einsum('tqi,tqij,tqj->tq',q,self.G,q)+div[:,None]**2/state['mu']
            Q=.5*cost[:,:,None,None]*self.inv-q[:,:,:,None]*q[:,:,None,:]
            return (self.weights/self.d)[:,:,None,None]*Q
        if kind=='mass':
            u=state['potential']@v;z=state['poisson']@v
            gu=self.gradients(u)[:,None,:];gz=self.gradients(z)[:,None,:]
            au=np.einsum('tqij,tqj->tqi',self.inv,np.broadcast_to(gu,(self.nt,self.nq,2)))
            az=np.einsum('tqij,tqj->tqi',self.inv,np.broadcast_to(gz,(self.nt,self.nq,2)))
            scale=self.values(u)**2-2*np.sum(gu*az,axis=2)
            Q=.5*scale[:,:,None,None]*self.inv+au[:,:,:,None]*az[:,:,None,:]+az[:,:,:,None]*au[:,:,None,:]
            return (self.weights*self.d)[:,:,None,None]*Q
        raise ValueError('Use primal, dual or mass')

    @staticmethod
    def tangent_stress(metric_covector,tangents):
        T=np.asarray(tangents).reshape(*metric_covector.shape[:2],2,3)
        return 2*metric_covector@T

def compare(current,initial):
    f=eigh(current['lower'],initial['upper'],eigvals_only=True)
    r=eigh(initial['lower'],current['upper'],eigvals_only=True)
    return dict(forward_dual_over_primal=f.tolist(),reverse_dual_over_primal=r.tolist(),
                maximum_lower_ratio=float(max(f[-1],r[-1])),
                numerical_quadrature_only=True,continuous_exclusion=False)

def test_mesh(radial,angular):
    nr=int(radial);na=int(angular)
    x=np.linspace(0,1,nr+1)
    rr,aa=np.meshgrid(np.arange(nr),np.arange(na),indexing='ij')
    rr=rr.ravel();aa=aa.ravel()
    v00=rr*na+aa;v01=rr*na+(aa+1)%na
    v10=(rr+1)*na+aa;v11=(rr+1)*na+(aa+1)%na
    tri=np.r_[np.c_[v00,v10,v11],np.c_[v00,v11,v01]]
    n=len(rr);hx=1/nr;hu=2*np.pi/na
    grad=np.zeros((2*n,3,2))
    grad[:n,0,0]=-1/hx;grad[:n,1,0]=1/hx;grad[:n,1,1]=-1/hu;grad[:n,2,1]=1/hu
    grad[n:,0,1]=-1/hu;grad[n:,1,0]=1/hx;grad[n:,2,0]=-1/hx;grad[n:,2,1]=1/hu
    X=np.r_[np.c_[x[rr],x[rr+1],x[rr+1]],np.c_[x[rr],x[rr+1],x[rr]]]
    U=np.r_[np.c_[aa*hu,aa*hu,(aa+1)*hu],np.c_[aa*hu,(aa+1)*hu,(aa+1)*hu]]
    bary=np.array([[2/3,1/6,1/6],[1/6,2/3,1/6],[1/6,1/6,2/3]])
    qx=X@bary.T;qu=U@bary.T
    u=hu*np.arange(na)
    P=np.stack((np.ones(2*na),np.r_[np.ones(na),-np.ones(na)],
                np.r_[np.cos(u),np.zeros(na)],np.r_[np.sin(u),np.zeros(na)],
                np.r_[np.zeros(na),np.cos(u)],np.r_[np.zeros(na),np.sin(u)]),axis=1)
    return tri,grad,np.full(2*n,hx*hu/2),P,qx,qu

def verify(out):
    """Nonconstant analytic coefficient tests of conformity, conformal response and all three stresses."""
    import json,hashlib,time
    from pathlib import Path
    out=Path(out);out.mkdir(exist_ok=True);started=time.perf_counter_ns();book={'rows':[]}
    def emit(kind,row):
        book['rows'].append(dict(kind=kind,**row))
        (out/'summary.json').write_text(json.dumps(book,indent=2)+'\n')
        print('SCREENED_RETAINED',kind,json.dumps(row),flush=True)
    allstates=[]
    for nr,na in ((6,24),(12,48)):
        tri,grad,area,P,x,u=test_mesh(nr,na)
        B=np.empty((*x.shape,2,2));B[:,:,0,0]=1.4+.13*np.sin(np.pi*x)*np.cos(u)
        B[:,:,1,1]=.85+.06*np.cos(2*u)*np.sin(np.pi*x)
        B[:,:,0,1]=.12*np.sin(2*np.pi*x)*np.sin(u);B[:,:,1,0]=0
        G=B@B.swapaxes(-1,-2)
        form=Forms(tri,grad,area,na,P,G)
        zero=form.primal(0);product=form.products(zero['potential'])
        states=[form.screened(mu) for mu in (.25,1.,4.)]
        v=np.array([.4,-.3,.2,-.7,.1,.6]);v/=np.linalg.norm(v)
        DG=np.zeros_like(G)
        DG[:,:,0,0]=.23*np.cos(u)*np.sin(np.pi*x)
        DG[:,:,1,1]=-.18*np.sin(2*u)*np.sin(np.pi*x)
        DG[:,:,0,1]=DG[:,:,1,0]=.11*np.sin(u)*np.sin(2*np.pi*x)
        drows=[]
        for kind,state in [('primal',states[1]),('dual',states[1]),('mass',product)]:
            analytic=float(np.sum(form.stress(state,v,kind)*DG))
            rows=[]
            for h in (2e-4,5e-5,1.25e-5):
                val=[]
                for sign in (1,-1):
                    f=Forms(tri,grad,area,na,P,G+sign*h*DG)
                    if kind=='mass':
                        z=f.primal(0);r=f.products(z['potential']);a=r['mass_response']
                    else:
                        r=f.screened(1.);a=r['upper'] if kind=='primal' else r['lower']
                    val.append(float(v@a@v))
                num=(val[0]-val[1])/(2*h)
                rows.append(dict(h=h,analytic=analytic,finite=num,
                                 relative=abs(analytic-num)/max(abs(analytic),abs(num),1e-10)))
            if min(r['relative'] for r in rows)>2e-5:
                raise ArithmeticError('Metric stress derivative is inconsistent: '+str((kind,rows)))
            drows.append(dict(kind=kind,values=rows))
        omega=.12*np.sin(np.pi*x)**2*(1+.3*np.cos(2*u))
        scaled=Forms(tri,grad,area,na,P,np.exp(2*omega)[:,:,None,None]*G)
        z1=scaled.primal(0)
        p1=scaled.products(z1['potential'])
        s1=scaled.screened(1.)
        const=np.zeros(P.shape[1]);const[0]=1
        area0=float(const@product['mass_response']@const)
        area1=float(const@p1['mass_response']@const)
        if np.max(abs(scaled.A-form.A))>2e-13 or np.max(abs(zero['upper']-z1['upper']))>2e-11:
            raise ArithmeticError('Unscreened conformal invariance is lost')
        if area1<=area0 or const@s1['lower']@const<=0:
            raise ArithmeticError('Mass or constant-boundary response is missing')
        gaps=[float(np.min(a['bracket_gap_eigenvalues'])) for a in states]
        if min(gaps)<-2e-9:raise ArithmeticError('Discrete positive quadrature bracket is reversed')
        for i,state in enumerate(states):
            np.savez_compressed(out/f'state-{nr}-{i}.npz',**state,triangles=tri,gradients=grad,
               area=area,boundary=P,gram=G,barycentric=form.bary,rule_weights=form.rule)
        np.savez_compressed(out/f'products-{nr}.npz',**product,gram=G,boundary=P)
        emit('verified',dict(radial=nr,angular=na,nodes=form.n,points=int(x.size),
             stress_checks=drows,minimum_discrete_bracket_gaps=gaps,
             unscreened_conformal_change=float(np.max(abs(zero['upper']-z1['upper']))),
             common_constant_mass_before=area0,common_constant_mass_after=area1,
             screened_positive_mass_comparison=compare(s1,states[1]),
             actual_surface_evaluations=0,analytic_test_coefficients=True))
    emit('complete',dict(wall_ns=time.perf_counter_ns()-started,
         proof_reused='R894 positive mass / R890 harmonic products; this is a triangle-rule implementation',
         actual_physical_body_result=False,
         files=[dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
                for p in sorted(out.glob('*.npz'))]))
if __name__=='__main__':
    import sys
    verify(sys.argv[1])
