"""A joint Cartesian and registered-tangent step for the selected coherent sphere."""
import numpy as np
from scipy.optimize import linprog
from r938_global_bernstein_fields_on_both_physical_endpoints_and_the_same_material_times import clock,metric

def step(rows,v,g,peaks,registration_trust,xyz_trust,mode):
    # The first temporal block is identically zero in both families, preserving the fixed wide source.
    nv=v[1:].size;ng=g[1:].size;A=[];rhs=[]
    for family,value,w,jv,jg in rows:
        if value<.56*peaks[family]:continue
        a=np.r_[(w[:,None]*jv[None,:]).ravel(),(w[:,None,None]*jg[None,:,:]).ravel()]/peaks[family]
        e=np.zeros(3);e[family]=-1.
        A.append(np.r_[a,e]);rhs.append(-value/peaks[family])
    if not A:return None,None,dict(reason='no active geometric or Gram rows')
    A=np.asarray(A);n=nv+ng
    gain=np.maximum(1.,np.max(abs(A[:,:n]),axis=0));A[:,:n]/=gain
    G=np.column_stack((A[:,:n],-A[:,:n],A[:,n:]))
    limits=[(0.,registration_trust)]*nv+[(0.,xyz_trust)]*ng
    target=np.array(((1.,.4,.45),(.8,.7,.65),(1.,.18,.26))[mode%3])
    result=linprog(np.r_[np.full(2*n,.0003),target],A_ub=G,b_ub=rhs,
                   bounds=limits+limits+[(0.,1.04)]*3,method='highs')
    info=dict(status=int(result.status),message=result.message,rows=len(rhs))
    if not result.success:return None,None,info
    d=(result.x[:n]-result.x[n:2*n])/gain
    dv=np.zeros_like(v);dg=np.zeros_like(g)
    dv[1:]=d[:nv].reshape(dv[1:].shape);dg[1:]=d[nv:].reshape(dg[1:].shape)
    return dv,dg,dict(info,predicted=(result.x[2*n:]*peaks).tolist(),
                      registration_nonzero=int(np.count_nonzero(dv)),cartesian_nonzero=int(np.count_nonzero(dg)))

def schur(net,t,packet):
    M=net.raw;Z=packet['Y'];G=packet['wide']
    lab=net.view.labels;result=[]
    # Use actual Cartesian material tangents in a cube chart to form a longitudinal
    # unit u-coefficient vector and a transverse coordinate vector. In the flat
    # interior both +/- h faces admit an axial vector in their tangent plane.
    for i in np.argsort(-abs(np.linalg.eigvalsh(packet['W']@packet['gram']@packet['W'].transpose(0,2,1))-1).max(axis=1))[:40]:
        m=M[i,1:3];q=net.motion.vpatch
        if abs(M[i,0,0])>=.39 or not q:continue
        basis2=m@m.T
        coeff=np.linalg.solve(basis2,m@np.array([1.,0.,0.]))
        axial=coeff@m
        if abs(axial[0]-1.)>1.e-8 or np.linalg.norm(axial[1:])>1.e-8:continue
        transverse=np.array([-m[1,0],m[0,0]])
        if np.linalg.norm(transverse)<1.e-11:continue
        directions=np.stack((coeff,transverse))
        def reduced(Y):
            b=directions@Y[i,1:3];e=b[0]@b[0];f=b[0]@b[1]
            return e,f,b[1]@b[1]-f*f/e
        E,F,S=reduced(Z);e,f,s=reduced(G)
        val=S/s;result.append(dict(label=list(lab[i]),geometric_time=t,transverse_ratio=float(val),
            optimum_for_a_further_local_registration=abs(float(val)-1.),axial_scale=float(np.sqrt(e/E)),
            mixed_correction_in_this_transverse_coordinate=float(f/e*np.sqrt(e/E)-F/E)))
    return sorted(result,key=lambda z:-z['optimum_for_a_further_local_registration'])[:4]
