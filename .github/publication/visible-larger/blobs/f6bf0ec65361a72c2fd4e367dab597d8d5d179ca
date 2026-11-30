"""Sparse physical Gauss-Newton steps on the full Cartesian map, including the actual normal inequalities."""
import numpy as np
from scipy.sparse import eye, hstack, vstack
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree
from r1034_closed_field_space import gram, normframe, shape, add_field, LEVELS

REACH=.895
COST_K=.075
COST_B=.16


def assemble(mats,terms):
    # Each term lists one field jet and the Cartesian derivative of a scalar.
    return hstack([sum(mats[k].multiply(a[:,j,None]) for k,a in terms)
              for j in range(3)],format='csr')


def catch_pairs(p,n,edges):
    # All boxes within the actual necessary 2r search radius. Select a worst
    # ordered source for each indexed vertex, including its material neighbor.
    tree=cKDTree(p)
    result=[]
    for st in range(0,len(p),64):
        groups=tree.query_ball_point(p[st:st+64],2*REACH+2.e-12)
        for j,group in enumerate(groups,st):
            inds=np.asarray(group,dtype=int)
            inds=inds[inds!=j]
            if not len(inds):
                continue
            d=p[inds]-p[j]
            q=np.maximum(np.einsum('ij,ij->i',d,d),1.e-24)
            v=2*REACH*np.abs(d@n[j])/q-1
            k=int(v.argmax())
            if v[k]>-.018:
                result.append((j,int(inds[k]),float(v[k])))
    result.sort(key=lambda a:-a[2])
    return np.array([(j,k) for j,k,_ in result[:512]],dtype=int).reshape(-1,2)


class Objective:
    def __init__(self,grid,basis):
        self.grid=grid
        self.B=basis
        self.ref=gram(grid.field0)
        self.S=normframe(self.ref)

    def evaluate(self,base,coef,pairs,jac):
        j=add_field(base,self.B,coef)
        g,inv,n,ii,eig=shape(j)
        p,T=j[:,0],j[:,1:3]
        R=self.S.transpose(0,2,1)@(g-self.ref)@self.S
        measures=[R[:,0,0],np.sqrt(2)*R[:,0,1],R[:,1,1]]
        A=[]
        if jac:
            B1=self.B
            orth=self.S.transpose(0,2,1)@T
            for a,b,f in ((0,0,1),(0,1,np.sqrt(2)),(1,1,1)):
                terms=[(k+1,f*(self.S[:,k,a,None]*orth[:,b]
                              +self.S[:,k,b,None]*orth[:,a])) for k in range(2)]
                A.append(assemble(B1,terms))
        # Supremum-oriented IRLS uses one frozen scale at each accepted step.
        # An individual chart retains every collocated actual three-row value.
        if pairs is None:
            pairs=catch_pairs(p,n,self.grid.edges)
        dual=inv@T
        curv_score=0.
        ort=normframe(g)
        vals,vecs=np.linalg.eigh(ort.transpose(0,2,1)@ii@ort)
        dirs=ort@vecs
        for a in range(2):
            kk=vals[:,a]
            hit=np.abs(kk)*REACH>1.
            ids=np.flatnonzero(hit)
            if not len(ids):
                continue
            val=np.abs(kk[ids])*REACH-1
            curv_score=max(curv_score,float(val.max()))
            measures.append(COST_K*val)
            if jac:
                uv=dirs[ids,:,a]
                u,v=uv[:,0],uv[:,1]
                w=np.stack([u*u,2*u*v,v*v],axis=1)
                Z=np.einsum('ni,nij->nj',w,j[ids,3:])
                tang=np.einsum('ni,nij->nj',uv,T[ids])
                fac=(COST_K*REACH*np.sign(kk[ids]))[:,None]
                terms=[(k+3,fac*w[:,k,None]*n[ids]) for k in range(3)]
                for k in range(2):
                    dg=2*kk[ids,None]*uv[:,k,None]*tang
                    dn=np.sum(dual[ids,k]*Z,axis=1)[:,None]*n[ids]
                    terms.append((k+1,-fac*(dn+dg)))
                A.append(assemble([b[ids] for b in self.B],terms))
        ball_score=0.
        if len(pairs):
            i,l=pairs.T
            e=p[l]-p[i]
            sq=np.maximum(np.sum(e*e,axis=1),1.e-24)
            ne=np.sum(n[i]*e,axis=1)
            val=2*REACH*np.abs(ne)/sq-1
            act=val>0
            if np.any(act):
                i,l,e,sq,ne,val=(v[act] for v in (i,l,e,sq,ne,val))
                measures.append(COST_B*val)
                ball_score=float(val.max())
                if jac:
                    fac=(COST_B*2*REACH*np.sign(ne)/sq)[:,None]
                    ed=fac*(n[i]-2*(ne/sq)[:,None]*e)
                    dn=-np.einsum('nkj,nj->nk',dual[i],e)
                    terms=[(0,-ed)]+[(k+1,fac*dn[:,k,None]*n[i]) for k in range(2)]
                    A.append(assemble([b[i] for b in self.B],terms)+
                                       assemble([b[l] for b in self.B],[(0,ed)]))
        val=np.concatenate(measures)
        info=dict(gram=float(np.linalg.norm(R,axis=(1,2)).max()),
                  curvature_excess=curv_score,ball_excess=ball_score,
                  objective=float(val@val),candidate_pairs=len(pairs))
        return val,(vstack(A,format='csr') if jac else None),pairs,info


def fit(obj,base,initial,level,phase,enriched):
    coeff=initial.copy()
    count,limit=LEVELS[level][-2:]
    history=[]
    if phase==0:
        return np.zeros_like(initial),[{'initial_material_map':True,'step':0}]
    for iteration in range(count+2*enriched):
        val,mat,pairs,info=obj.evaluate(base,coeff,None,True)
        den=max(1.e-12,float(np.abs(val).max()))
        weight=np.sqrt(1+12*(np.abs(val)/den)**2)
        lam=.00002+.0002/(1+iteration)
        weighted=mat.multiply(weight[:,None]).tocsr()
        scale=np.sqrt(np.asarray(weighted.power(2).sum(axis=0)).ravel()+lam*lam)
        scaled=weighted.multiply(1/scale).tocsr()
        system=vstack((scaled,eye(len(scale),format='csr').multiply(lam/scale)),format='csr')
        rhs=np.r_[-weight*val,-lam*coeff.T.ravel()]
        sol=lsmr(system,rhs,atol=1.e-9,btol=1.e-9,maxiter=limit+20*enriched)
        move=(sol[0]/scale).reshape(3,-1).T
        info.update(iteration=iteration,lsmr_status=int(sol[1]),lsmr_steps=int(sol[2]))
        accepted=False
        for fac in (1.,.5,.25,.125,.0625,.03125,.015625,.0078125):
            test=coeff+fac*move
            try:
                _,_,_,trial=obj.evaluate(base,test,pairs,False)
            except (ArithmeticError,np.linalg.LinAlgError):
                continue
            if trial['objective']<info['objective']:
                info.update(step=fac,trial_objective=trial['objective'])
                coeff=test
                accepted=True
                break
        if not accepted:
            info.update(step=0.,trial_objective=info['objective'])
        history.append(info)
        if not accepted:
            break
    return coeff,history
