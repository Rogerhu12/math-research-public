"""Curvature response of several existing physical graphs at fixed ambient one-jets."""
import numpy as np
from scipy.linalg import null_space
from scipy.optimize import linprog
import r940_invert_the_actual_three_generations_of_compact_spindle_graphs_on_registered_cartesian_two_jets_and_recover_their_upstream_surface as inverse
import r940_change_the_actual_spindle_contact_tapers_against_every_recovered_shell_and_both_complete_current_material_layouts as fit


def six_bases(B,z,v):
    bz=[np.nan_to_num(B.bases[0](z,nu=i)) for i in range(3)]
    bv=[np.nan_to_num(B.bases[1](v,nu=i)) for i in range(3)]
    return [np.einsum('ni,nj->nij',bz[i],bv[j]).reshape(len(z),-1)
            for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]


def signed_form(W,hint):
    k,n=fit.shells.curvature(W,hint)
    T=W[1:3].transpose(1,0,2)
    A=-np.einsum('ani,ni->na',W[3:],n)
    II=np.stack((A[:,0],A[:,1],A[:,1],A[:,2]),axis=1).reshape(-1,2,2)
    return k,n,T@T.transpose(0,2,1),II


class LockedGraphs:
    def __init__(self,W,hint,stages,outer,apply_height,mask=None):
        self.stages=stages;self.outer=outer;self.apply_height=apply_height
        self.before=W.copy();self.hint=hint.copy();self.dimensions=[];self.blocks=[];self.controls=[];self.suffix_audits=[]
        moves=[(k,i,f,c,h) for k,stage in enumerate(stages) for i,(f,c,h) in enumerate(stage)]
        intermediate=W.copy()
        locations=[]
        for k,i,f,c,h in moves:
            current=intermediate
            intermediate=inverse.graph(current,f,c,False)
            locations.append((current,intermediate.copy()))
            intermediate=apply_height(intermediate,h)
        self.final=fit.replay(intermediate,outer)
        self.K,self.N,self.G,self.II=signed_form(self.final,hint)
        for index,(k,i,f,c,h) in enumerate(moves):
            if not np.any(c) or (mask is not None and (k,i) not in mask):continue
            old,Y=locations[index]
            B,z,y,s,axes=inverse.frame(f,old[0])
            (z0,z1),(y0,y1)=B.domains
            active=(abs(s)<f.depth)&(z>z0)&(z<z1)&(y>y0)&(y<y1)
            if not np.any(active):continue
            basis=six_bases(B,z,y)
            E=np.concatenate([b[active] for b in basis[:3]])
            sizes=np.linalg.norm(E,axis=1)
            E=E[sizes>1.e-13]/sizes[sizes>1.e-13,None]
            Z=null_space(E,rcond=3e-12)
            if Z.shape[1]==0:continue
            # Use the actual suffix. A single nonzero synthetic tangent is sufficient for D(Psi)e.
            def suffix(W):
                W=apply_height(W,h)
                for _,_,g,co,dz in moves[index+1:]:
                    W=inverse.graph(W,g,co,False)
                    W=apply_height(W,dz)
                return fit.replay(W,outer)
            tracer=np.zeros_like(Y);tracer[0]=Y[0];tracer[1]=axes[2]
            tracer=suffix(tracer)
            q=np.flatnonzero(active)[:3]
            world,DV,DD=inverse.cartesian_derivatives(suffix,Y[0,q])
            err=float(np.max(abs(DV@axes[2]-tracer[1,q])))
            if err>2e-9:raise ArithmeticError('The three parameter planes did not reproduce the suffix transverse derivative')
            self.suffix_audits.append(dict(group=[k,i],points=q.tolist(),directional_error=err,
                                           maximum_spatial_hessian_component=float(abs(DD).max())))
            if np.max(abs(tracer[0]-self.final[0]))>2e-10:raise ArithmeticError('The frozen suffix did not retain every true position')
            normal_factor=-np.einsum('ni,ni->n',self.N,tracer[1])
            depth=inverse.depth_values(s,f.depth,bool(getattr(f,'odd',False)))[0]
            multiplier=normal_factor*depth
            A=old[1:3]@axes[:2].T
            hz,hy,hv=[v@Z for v in basis[3:]]
            II=[]
            for a,b in ((0,0),(0,1),(1,1)):
                delta=hz*(A[a,:,0]*A[b,:,0])[:,None]+hy*(A[a,:,0]*A[b,:,1]+A[a,:,1]*A[b,:,0])[:,None]+hv*(A[a,:,1]*A[b,:,1])[:,None]
                II.append(multiplier[:,None]*delta)
            self.dimensions.append((k,i));self.controls.append(np.asarray(c));self.blocks.append((E,Z,np.stack(II,axis=1)))
        self.count=sum(z.shape[1] for _,z,_ in self.blocks)

    def actual(self,direction):
        offset=0;changes={}
        for key,(_,Z,_) in zip(self.dimensions,self.blocks):
            changes[key]=Z@direction[offset:offset+Z.shape[1]];offset+=Z.shape[1]
        if offset!=len(direction):raise ValueError('Incorrect number of nullspace coordinates')
        def update(k,i,f,c):return c+changes[(k,i)] if (k,i) in changes else c
        W=fit.replay(inverse.forward(self.before,self.stages,self.apply_height,update),self.outer)
        return W,changes

    def proposal(self,radius,trust=.15,extra_constraints=None):
        if not self.count:return None
        L=np.linalg.cholesky(self.G)
        inv=np.linalg.inv(L);Q=inv@self.II@inv.transpose(0,2,1)
        D=np.concatenate([a for _,_,a in self.blocks],axis=2)
        d=np.stack((D[:,0],D[:,1],D[:,1],D[:,2]),axis=-1).reshape(len(D),self.count,2,2)
        d=inv[:,None]@d@inv.transpose(0,2,1)[:,None]
        R=np.linalg.eigh(Q)[1].transpose(0,2,1)
        capacity=[];limits=[];at=0
        for c,(_,Z,_) in zip(self.controls,self.blocks):
            block=np.zeros((len(c),self.count));block[:,at:at+Z.shape[1]]=Z;at+=Z.shape[1]
            maxc=float(abs(c).max());capacity.extend((block,-block))
            limits.extend((np.minimum(trust*maxc,maxc-c),np.minimum(trust*maxc,maxc+c)))
        cap=np.vstack(capacity)
        bounds_cap=np.concatenate(limits)
        if extra_constraints is not None:
            A,b=extra_constraints
            A=np.asarray(A,float);b=np.asarray(b,float)
            if A.shape!=(len(b),self.count):raise ValueError("Supplemental material and area columns have the wrong shape")
            cap=np.vstack((cap,A));bounds_cap=np.r_[bounds_cap,b]
        for _ in range(12):
            vals=np.einsum('nri,nij,nrj->nr',R,Q,R)
            scores=np.einsum('nri,nkij,nrj->nrk',R,d,R)
            scores=scores.reshape(-1,self.count);vals=vals.ravel()
            matrix=np.vstack([np.c_[cap,np.zeros(len(cap))],np.c_[scores,-np.ones(len(vals))],np.c_[-scores,-np.ones(len(vals))]])
            bounds=np.r_[bounds_cap,-vals,vals]
            objective=np.r_[np.zeros(self.count),1.]
            ans=linprog(objective,A_ub=matrix,b_ub=bounds,bounds=[(None,None)]*self.count+[(0.,None)],method='highs')
            if not ans.success:return None
            T=Q+np.einsum('nkij,k->nij',d,ans.x[:-1]);e,V=np.linalg.eigh(T)
            violation=float(abs(e).max()-ans.x[-1])
            if violation<=1e-8:break
            R=np.concatenate([R,V.transpose(0,2,1)],axis=1)
        W,changes=self.actual(ans.x[:-1]);K,n,G,II=signed_form(W,self.hint)
        IIpred=L@T@L.transpose(0,2,1)
        residual=dict(position=float(abs(W[0]-self.final[0]).max()),tangent=float(abs(W[1:3]-self.final[1:3]).max()),
                      signed_II=float(abs(II-IIpred).max()),curvature=float(abs(K-e).max()),
                      output_metric=float(abs(G-self.G).max()),normal=float(abs(n-self.N).max()),
                      affine_constraints=max(float(abs(E@changes[k]).max(initial=0.)) for k,(E,_,_) in zip(self.dimensions,self.blocks)))
        return changes,dict(peak_before=float(abs(self.K).max()),peak_measured=float(abs(K).max()),affine_peak=float(abs(e).max()),
                            target_curvature=1./radius,working_rows=len(matrix),variables=self.count,directional_epigraph_gap=violation,
                            attained_tolerance=bool(violation<=1.e-8),residual=residual)
