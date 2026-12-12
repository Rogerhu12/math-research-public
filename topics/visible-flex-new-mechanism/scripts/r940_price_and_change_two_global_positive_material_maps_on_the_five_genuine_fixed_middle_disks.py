"""Optimize two C2 material diffeomorphisms of the 9.6 ppm objects with the middle surface held fixed."""
import json,sys,hashlib
from pathlib import Path
import numpy as np
from numba import njit
from scipy import sparse as sp
from scipy.interpolate import BSpline
from scipy.optimize import linprog
import r940_the_three_independent_nine_ppm_caps_as_paired_material_two_jets_for_geodesic_shooting as near


@njit(cache=True)
def jets(tab,knots,q):
    J=np.empty((len(q),6,3))
    for i in range(len(q)):J[i]=near.material_jet(tab,knots,q[i,0],q[i,1])
    return J


def one_basis(x,n,odd,radial):
    length=1. if radial else np.pi/2
    source=np.arange(-3,n+4)*length/n
    m=n+3;P=BSpline(source,np.eye(m),3)
    fixed={};rows=[];cols=[];values=[]
    for j in range(-1,n+2):
        if radial and j>=n-1:continue
        if odd and (j==0 or j==n):continue
        i=-j if j<0 else 2*n-j if j>n else j
        sign=-1 if (j<0 or j>n) and odd else 1
        rows.append(j+1);cols.append(fixed.setdefault(i,len(fixed)));values.append(sign)
    B=sp.csr_matrix((values,(rows,cols)),shape=(m,len(fixed)))
    return [(sp.csr_matrix(P(x,k))@B).tocsr() for k in (0,1)]


def point_rows(A,B):
    # Form tensor products at paired samples without materializing a square of the test mesh.
    result_rows=[];result_cols=[];result_vals=[]
    for i in range(A.shape[0]):
        ar=A.indices[A.indptr[i]:A.indptr[i+1]];av=A.data[A.indptr[i]:A.indptr[i+1]]
        br=B.indices[B.indptr[i]:B.indptr[i+1]];bv=B.data[B.indptr[i]:B.indptr[i+1]]
        result_rows.extend([i]*(len(ar)*len(br)))
        result_cols.extend((ar[:,None]*B.shape[1]+br).ravel());result_vals.extend((av[:,None]*bv).ravel())
    return sp.csr_matrix((result_vals,(result_rows,result_cols)),shape=(A.shape[0],A.shape[1]*B.shape[1]))


def maps(q,n,m):
    output=[]
    for axis in (0,1):
        R=one_basis(q[:,0],n,axis==0,True);A=one_basis(q[:,1],m,axis==1,False)
        output.append([point_rows(R[i],A[j]) for i,j in ((0,0),(1,0),(0,1))])
    return output


def sites(n,m,shift):
    a=np.unique(np.r_[0.,(np.arange(n)+shift)/n,.99,.995,.998,.9994])
    b=np.unique(np.r_[0.,(np.arange(m)+shift)*np.pi/(2*m),np.pi/2])
    return np.stack(np.meshgrid(a,b,indexing='ij'),axis=-1).reshape(-1,2)


def polar_jets(tab,k,material,log_scales):
    # The degree-one sphere map n -> diag(exp(-x),exp(-y),1)n / |...| cancels the polar distortion.
    if log_scales is None:return jets(tab,k,material)
    ax,ay=np.exp(-np.asarray(log_scales[:2]))
    v,phi=material.T
    theta=(np.pi/2)*(1-v);sn=np.sin(theta);cs=np.cos(theta)
    u=np.cos(phi);w=np.sin(phi);delta=ay*ay-ax*ax
    a=np.hypot(ax*u,ay*w);ap=delta*u*w/a;app=(delta*(u*u-w*w)-ap*ap)/a
    den=cs*cs+(a*sn)**2
    hat=np.column_stack((1-(2/np.pi)*np.arctan2(a*sn,cs),np.arctan2(ay*w,ax*u)))
    J=jets(tab,k,hat);F,Fv,Fp,Fvv,Fvp,Fpp=np.moveaxis(J,1,0)
    qv=a/den;qp=-(2/np.pi)*sn*cs*ap/den;pp=ax*ay/a**2
    qvv=np.pi*a*(a*a-1)*sn*cs/den**2
    qvp=ap/den-2*a*a*sn**2*ap/den**2
    qpp=-(2/np.pi)*sn*cs*(app/den-2*a*sn**2*ap**2/den**2)
    ppp=-2*pp*ap/a
    def m(z,V):return z[:,None]*V
    return np.stack((F,m(qv,Fv),m(qp,Fv)+m(pp,Fp),
          m(qv*qv,Fvv)+m(qvv,Fv),m(qv*qp,Fvv)+m(qv*pp,Fvp)+m(qvp,Fv),
          m(qp*qp,Fvv)+m(2*qp*pp,Fvp)+m(pp*pp,Fpp)+m(qpp,Fv)+m(ppp,Fp)),axis=1)


def geometry(tab,k,q,c,B,log_scales=None):
    lengths=[g[0].shape[1] for g in B];U=np.column_stack([B[a][0]@v for a,v in enumerate(np.split(c,np.cumsum(lengths)[:-1]))])
    DW=np.broadcast_to(np.eye(2),(len(q),2,2)).copy()
    for a,v in enumerate(np.split(c,np.cumsum(lengths)[:-1])):
        for b in (0,1):DW[:,a,b]+=1e-6*(B[a][1+b]@v)
    raw=polar_jets(tab,k,q+1e-6*U,log_scales);X=raw[:,1:3];g=X@np.swapaxes(X,-1,-2)
    G=np.swapaxes(DW,-1,-2)@g@DW;d=[]
    for a in (0,1):
        v=raw[:,[3+a,4+a]]@np.swapaxes(X,-1,-2);d.append(v+np.swapaxes(v,-1,-2))
    return G,np.stack(d,axis=1),g,DW


def spectrum(G,target,inv):
    # Work directly on the small difference, preserving sub-ppm scales.
    z=inv@(G-target)@np.swapaxes(inv,-1,-2)
    v,Q=np.linalg.eigh(z);return 1e6*v,np.swapaxes(inv,-1,-2)@Q


def minimal_step(base,tab,k,q,c,B,cfg,bank,log_scales):
    target,I=base;G,d,g,DW=geometry(tab,k,q,c,B,log_scales);ev,vec=spectrum(G,target,I)
    old=np.array([-ev[:,0].min(),ev[:,1].max()]);pairs=[]
    for j,sign in enumerate((-1,1)):
        h=np.argsort(-sign*ev[:,j])[:cfg['contacts']]
        for u in h:bank[j].add(int(u))
        pairs.extend((j,sign,u) for u in sorted(bank[j]))
    ix=np.array([z[2] for z in pairs]);col=np.array([z[0] for z in pairs]);sign=np.array([z[1] for z in pairs]);v=vec[ix,:,col]
    w=(DW[ix]@v[:,:,None])[:,:,0];gw=(g[ix]@w[:,:,None])[:,:,0]
    blocks=[]
    for a in (0,1):
        zero=np.einsum('ni,nij,nj->n',w,d[ix,a],w)
        row=sp.diags(sign*zero)@B[a][0][ix]
        for b in (0,1):
            row+=sp.diags(2*sign*gw[:,a]*v[:,b])@B[a][1+b][ix]
        blocks.append(row)
    A=sp.hstack(blocks,format='csr')
    scales=np.maximum(old,.1);W=sp.diags(1/scales[col]);b=-sign*ev[ix,col]/scales[col]
    mat=sp.hstack([W@A,-np.ones((len(ix),1))],format='csr')
    bounds=[(max(-cfg['trust'],-cfg['coefficient_limit']-v),min(cfg['trust'],cfg['coefficient_limit']-v)) for v in c]
    s=linprog(np.r_[np.zeros(len(c)),1.],A_ub=mat,b_ub=b,bounds=bounds+[(0,None)],method='highs',
              options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if not s.success:return c,None
    for factor in (1,.5,.25,.125,.0625,.03125):
        v=c+factor*s.x[:-1];Y=geometry(tab,k,q,v,B,log_scales)[0]
        rates=spectrum(Y,target,I)[0];new=np.array([-rates[:,0].min(),rates[:,1].max()])
        if max(new/scales)<.99998:return v,[factor,old.tolist(),new.tolist(),float(abs(v).max())]
    return c,None


def freeze(tab,k,q):
    x=jets(tab,k,q)[:,1:3];g=x@np.swapaxes(x,-1,-2)
    return g,np.linalg.inv(np.linalg.cholesky(g))


def main():
    c=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    cfg=json.loads((root/'actual-fixed-nine-ppm-input.json').read_text());model=near.coefficients(root,cfg)
    fan_members=sorted(root.rglob('fixed-middle-*-1440-64-registered-geodesics.npz'))
    if len(fan_members)!=2:raise ValueError('both finest true fan records are required')
    old=np.load(fan_members[0]);audit_vertices=old['vertices'];rad,az=c['material_grid']
    train=np.vstack([sites(*c['fit_grid'],.373),audit_vertices]);check=sites(*c['audit_grid'],.713)
    K=maps(train,rad,az);A=maps(check,rad,az)
    center,k=near.tabulate(model,2,c['physical_panels']);target=freeze(center,k,train);other=freeze(center,k,check);del center
    record=[];states=[]
    from scipy.optimize import root as solve
    def arc_velocities(tab,k):
        nodes,weights=np.polynomial.legendre.leggauss(20)
        radial=((k[1:]+k[:-1])[:,None]+np.diff(k)[:,None]*nodes)/2
        wu=(np.diff(k)[:,None]*weights/2).ravel()
        h=np.pi/(2*(tab.shape[1]-1));phi=h*(np.arange(tab.shape[1]-1)[:,None]+(nodes+1)/2)
        wa=np.tile(h*weights/2,tab.shape[1]-1)
        return [(jets(tab,k,np.column_stack((radial.ravel(),np.full(radial.size,side))))[:,1],wu) for side in (0.,np.pi/2)]+[(jets(tab,k,np.column_stack((np.zeros(phi.size),phi.ravel())))[:,2],wa)]
    def three_lengths(data,x):
        result=[];rows=[]
        for d,w in data:
            V=d*np.exp(x)[None,:];speed=np.linalg.norm(V,axis=1);length=w@speed
            rows.append((w[:,None]*V**2/speed[:,None]).sum(axis=0)/length)
            result.append(length)
        return np.array(result),np.array(rows)
    center,k=near.tabulate(model,2,c['physical_panels'])
    want=three_lengths(arc_velocities(center,k),np.zeros(3))[0];del center
    for pose in (0,1):
        surface,k=near.tabulate(model,pose,c['physical_panels']);sizes=[b[0].shape[1] for b in K];z=np.zeros(sum(sizes));bank=[set(),set()]
        curve=arc_velocities(surface,k)
        def equation(x):
            v,j=three_lengths(curve,x)
            return np.log(v/want),j
        fit=solve(equation,np.zeros(3),jac=True)
        error=abs(equation(fit.x)[0]).max()
        if not (error<2e-14 and abs(fit.x).max()<5e-5):raise ValueError('three physical arc roots did not close')
        raw_baseline=geometry(surface,k,check,z,A)[0]
        raw_spectrum=spectrum(raw_baseline,*other)[0]
        surface*=np.exp(fit.x)[None,None,None,:,None]
        face=np.load(fan_members[pose])
        raw=face[f'shift_{pose}']*1e6;oldmap=maps(audit_vertices,rad,az)
        # Keep this independently fitted fan proposal as a line-search candidate against the *actual whole metric*.
        init=[]
        from scipy.sparse.linalg import lsqr
        for j in (0,1):init.extend(lsqr(oldmap[j][0],raw[:,j],damp=.03,atol=1e-10,btol=1e-10)[0])
        init=np.clip(np.asarray(init),-c['coefficient_limit'],c['coefficient_limit']);history=[]
        def extrema(z,B,Q,T):
            G=geometry(surface,k,Q,z,B,fit.x)[0];e=spectrum(G,*T)[0]
            return np.array([-e[:,0].min(),e[:,1].max()])
        base=extrema(z,K,train,target)
        for f in (.5,.25,.125):
            if np.max(extrema(f*init,K,train,target)/base)<.99998:z=f*init;break
        for j in range(c['iterations']):
            z,step=minimal_step(target,surface,k,train,z,K,c,bank,fit.x)
            if step is None:break
            history.append(step)
        audit0=extrema(np.zeros_like(z),A,check,other);audit1=extrema(z,A,check,other)
        row=dict(pose=[0,9][pose],steps=history,initial=base.tolist(),working=extrema(z,K,train,target).tolist(),
                 audit_before=audit0.tolist(),audit_after=audit1.tolist(),peak_coefficient=float(np.max(abs(z))),
                 raw_unsized_audit=[float(-raw_spectrum[:,0].min()),float(raw_spectrum[:,1].max())],
                 physical_log_scales=fit.x.tolist(),three_arcs_residual=float(error),central_arcs=want.tolist())
        print('FROZEN CENTRAL METRIC AND GLOBALLY POSITIVE ACTUAL MATERIAL MAP',json.dumps(row),flush=True)
        record.append(row);states.append(z)
        np.savez_compressed(out/'positive-whole-material-maps-and-fixed-middle-reference.npz',coeff=states,
                            radial=rad,angular=az,records=json.dumps(record))
    (out/'whole-positive-map-audit.json').write_text(json.dumps(record,indent=2)+'\n')
if __name__=='__main__':main()
