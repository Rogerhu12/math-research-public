"""Independent triangular material shears and shared physical endpoint tangents at the attained two-grid Gram extrema."""
import numpy as np
from scipy.optimize import linprog
from r938_a_transverse_reference_chart_and_the_full_turned_back_bending_sphere import prod
from r938_the_rounded_material_strip_and_its_whole_cartesian_reference import SCALE,radial
from r938_two_dimensional_registered_material_charts_and_both_tangent_jets_of_the_actual_strong_sphere import (
    Recharted,reciprocal,positive_bump,radial_cut,map_material)
from r938_registered_coherent_spatial_jets_and_curvature_and_ordered_contacts import rows as shape_rows


def face_coords(M,axis,side):
    js=[i for i in range(3) if i!=axis]
    inv=reciprocal(side*M[:,:,axis]/SCALE[axis])
    return np.stack([prod(M[:,:,i]/SCALE[i],inv) for i in js],axis=-1),js


def matrix_chart(M,desc,weight):
    if weight==0.:return M,np.zeros(len(M),dtype=bool)
    axis,side,u,v=desc['label'];A=np.asarray(desc['basis']);Ai=np.linalg.inv(A)
    matrix=np.asarray(desc['matrix'])*weight
    budget=np.abs(np.diag(matrix))+8.*np.abs(matrix[[0,1],[1,0]])
    if np.max(budget)>=.9:raise ArithmeticError('finite triangular material step loses its positive inner slope')
    viable=np.flatnonzero(side*M[:,0,axis]/SCALE[axis]>.05)
    used=np.zeros(len(M),dtype=bool)
    if not len(viable):return M,used
    center=np.array((u,v));z=M[viable];uv,js=face_coords(z,axis,side)
    ids=viable[np.max(np.abs((uv[:,0]-center)@Ai.T),axis=1)<1.]
    if not len(ids):return M,used
    z=M[ids];uv,js=face_coords(z,axis,side)
    d=np.zeros_like(z);d[:,0,axis]=side*SCALE[axis]
    for k,i in enumerate(js):d[:,:,i]=SCALE[i]*uv[:,:,k]
    root=radial(d.transpose(2,0,1))
    gamma=prod(z[:,:,axis],reciprocal(root[:,:,axis]));cut=radial_cut(gamma)
    ids2=np.flatnonzero(np.any(cut!=0.,axis=1))
    if not len(ids2):return M,used
    uv[:,0]-=center
    w=uv@Ai.T
    for r in range(2):
        bump=prod(positive_bump(w[:,:,0]),positive_bump(w[:,:,1]))
        w[:,:,r]+=prod(cut,prod(bump,w@matrix[r]))
    uv=w@A.T;uv[:,0]+=center
    for k,i in enumerate(js):d[:,:,i]=SCALE[i]*uv[:,:,k]
    root=radial(d.transpose(2,0,1))
    out=M.copy();out[ids[ids2]]=np.stack([prod(gamma,root[:,:,i]) for i in range(3)],axis=-1)[ids2]
    used[ids[ids2]]=True
    return out,used


class CoupledCharts(Recharted):
    def rechart(self,M,t):
        seen=np.zeros(len(M),dtype=bool);weight=self.weights(t)
        for desc in self.changes:
            a=float(weight[desc['node']])
            if 'matrix' in desc:M,hit=matrix_chart(M,desc,a)
            else:M,hit=map_material(M,desc,float(desc['fraction'])*a)
            seen|=hit
        return M,seen


def coordinate_columns(material,desc):
    axis,side,u,v=desc['label'];M=material[None]
    if side*M[0,0,axis]/SCALE[axis]<=.05:return None
    A=np.asarray(desc['basis']);Ai=np.linalg.inv(A);uv,_=face_coords(M,axis,side)
    w=Ai@(uv[0,0]-[u,v])
    if np.max(np.abs(w))>=1.:return None
    # These rows are on the actual material level gamma=1. Its radial extension has
    # zero material derivatives there. W below converts the observer chart to face coordinates.
    D=uv[0,1:3].T;H=uv[0,[3,4,4,5]].reshape(2,2,2).transpose(2,0,1)
    b=(1.-w*w)**4;bp=-8*w*(1.-w*w)**3
    bump=b[0]*b[1];db=np.array((bp[0]*b[1],b[0]*bp[1]))
    V=[];DV=[]
    for i in range(2):
        for k in range(2):
            displacement=A[:,i]*(w[k]*bump)
            derivative=np.outer(A[:,i],bump*np.eye(2)[k]+w[k]*db)@Ai
            velocity=np.linalg.solve(D,displacement)
            dvelocity=np.linalg.solve(D,derivative@D-np.einsum('aij,j->ai',H,velocity))
            V.append(velocity);DV.append(dvelocity)
    return np.array(V),np.array(DV)


def cuts(net,t,plans,node,layout,number):
    _,packet,tangent=net.observe(t,True)
    Y=packet['Y'];W=packet['W'];B=tangent[1]
    Z=W@Y[:,1:3];eig,U=np.linalg.eigh(Z@Z.swapaxes(1,2))
    weight=net.motion.weights(t)[node];result=[]
    for j,order,sg in ((0,np.argsort(eig[:,0]),-1.),(1,np.argsort(-eig[:,1]),1.)):
        for i in order[:number]:
            a=U[i,:,j]@W[i];d=a@Y[i,1:3];T=Y[i,1:3];H=Y[i,[3,4,4,5]].reshape(2,2,3)
            chart=np.zeros((len(plans),4))
            for s,desc in enumerate(plans):
                basis=coordinate_columns(net.raw[i],desc)
                if basis is None:continue
                V,DV=basis
                dT=np.einsum('ijx,kj->kix',H,V)+np.einsum('kji,jx->kix',DV,T)
                chart[s]=2*sg*np.einsum('i,kix,x->k',a,dT,d)
            physical=2*sg*np.outer(a@B[i,1:3][:,layout],d)
            result.append((0,sg*(eig[i,j]-1.),weight*chart.ravel(),weight*physical.ravel()))
    # Pure material motion preserves all image extrema. The actual new registered finite
    # observations can discover other curvature or ball witnesses, so trials recompute them both.
    for k,value,_,_,J in shape_rows(net,t,packet,tangent,number):
        if k:
            result.append((k,value,np.zeros(4*len(plans)),weight*J[layout].ravel()))
    return result


def solve(cuts,peaks,chart_limit,shape_limit):
    chart_n=len(cuts[0][2]);shape_n=len(cuts[0][3])
    mat=[];rhs=[]
    for k,v,a,b in cuts:
        row=np.r_[a,b]/peaks[k];tail=np.eye(3)[k]
        mat.append(np.r_[row,-row,-tail]);rhs.append(-v/peaks[k])
    # A signed diagonal/8x off-diagonal l1 bound per row gives a global strict positive
    # triangular map for every time and every accepted fraction. Multiple fixes compose in order.
    n=chart_n+shape_n
    for k in range(0,chart_n,4):
        for r in range(2):
            a=np.zeros(2*n+3)
            for j in range(2):
                pos=k+2*r+j;w=1. if j==r else 8.
                a[pos]=a[n+pos]=w
            mat.append(a);rhs.append(.75)
    bounds=([(0.,chart_limit)]*chart_n+[(0.,shape_limit)]*shape_n)*2+[(0.,1.08)]*3
    sol=linprog(np.r_[np.full(2*n,2.e-4),1.,.10,.10],A_ub=mat,b_ub=rhs,bounds=bounds,method='highs')
    report=dict(status=int(sol.status),message=sol.message,rows=len(rhs),chart_parameters=chart_n,physical_parameters=shape_n)
    if not sol.success:return None,report
    d=sol.x[:n]-sol.x[n:2*n]
    return (d[:chart_n].reshape(-1,2,2),d[chart_n:].reshape(-1,3)),dict(report,predicted=(sol.x[-3:]*peaks).tolist())
