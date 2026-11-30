"""Independent complex and compensated signed real checks using the same physical surface and selected contacts."""
import numpy as np
from r932_common_closed_phase_flow_and_visible_stationary_caps import wings,rotate,REFLECT
from r937_curvature_and_two_ordered_contact_derivatives import dot
def frozen_values(ref,test):
    # Evaluate the same material labels, signed directions and diameter witnesses on a genuinely changed world.
    i,j=ref.dp;diameter_vector=test.P[i]-test.P[j];tau=.03*np.sqrt(dot(diameter_vector,diameter_vector));rows=[]
    for kind,ids,e,sign in ref.probes:
        if kind=='curvature':
            sq=np.stack((e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2),axis=-1)
            H=np.einsum('na,nai->ni',sq,test.Y[ids,3:])
            X=np.einsum('na,nai->ni',e,test.T[ids])
            rows.append(sign*tau*dot(H,test.N[ids])/dot(X,X)-1)
        elif kind=='signed_ball':
            d=test.P[e]-test.P[ids];rows.append(2*sign*tau*dot(test.N[ids],d)/dot(d,d)-1)
        elif kind=='gram':
            ix=test.active[ids];a=e[:,0]/test.m[ids];b=e[:,1]/test.D[ids]-a*test.c[ids]
            X=a[:,None]*test.T[ix,0]+b[:,None]*test.T[ix,1]
            rows.append(sign*(dot(X,X)-1))
    return np.concatenate(rows)


def sample_complex(ref,grid,shape,beta):
    # Hull selection and normal orientation remain those of the real contact. Re-read the
    # independent physical surface, including all six jets; preserve its imaginary part.
    from types import SimpleNamespace
    p=grid.p;G,W=wings(p,grid.n,beta,np.zeros(3))
    t,a=np.meshgrid(grid.t,p+beta,indexing='ij')
    S=rotate(shape.field(t,a),beta)
    upper=np.concatenate([v.reshape(-1,6,3) for v in (G,S,W)])
    y=np.concatenate([upper,grid.caps[0][0],upper[len(p):]*REFLECT,grid.caps[1][0]])
    n=np.cross(y[:,1],y[:,2]);n=n/np.sqrt(dot(n,n))[:,None]
    return SimpleNamespace(Y=y,P=y[:,0],T=y[:,1:3],N=n,active=ref.active,m=ref.m,D=ref.D,c=ref.c)


def independent_constraints(ref,g,f,beta,d,linear):
    J=np.vstack([v[2] for v in linear]);rhs=J@d.ravel()
    slices=np.cumsum([len(v[1]) for v in linear])[:-1]
    h=1.e-24
    test=sample_complex(ref,g,f.with_q(f.q+1j*h*d),beta)
    z=frozen_values(ref,test).imag/h
    blocks=lambda v:np.split(v,slices)
    def errors(v):
        return [float(np.linalg.norm(a-b)/max(1.,np.linalg.norm(b)))
                for a,b in zip(blocks(v),blocks(rhs),strict=True)]
    ordinary=[]
    for q in (1.e-4,1.e-5,1.e-6,1.e-7):
        plus=sample_complex(ref,g,f.with_q(f.q+q*d),beta)
        minus=sample_complex(ref,g,f.with_q(f.q-q*d),beta)
        ordinary.append([q,errors((frozen_values(ref,plus)-frozen_values(ref,minus))/(2*q))])
    # The signed physical position/derivative increments come independently from the complex
    # source re-read. Evaluate the same real plus/minus operands in extended precision. Form
    # the short target-source chord *before* adding its signed change, eliminating absolute
    # coordinate subtraction on tiny terminal cells. No analytic contact Jacobian enters.
    dtype=np.longdouble;real=ref.Y.astype(dtype);dy=np.asarray(test.Y.imag/h,dtype=dtype)
    i,j=ref.dp;db=real[i,0]-real[j,0];vb=dy[i,0]-dy[j,0]
    def vals(step):
        step=dtype(step);base=real+step*dy
        tau=dtype('.03')*np.sqrt(dot(db+step*vb,db+step*vb));vec=np.cross(base[:,1],base[:,2])
        n=vec/np.sqrt(dot(vec,vec))[:,None];out=[]
        for kind,ids,e,sign in ref.probes:
            if kind=='signed_ball':
                chord=real[e,0]-real[ids,0]+step*(dy[e,0]-dy[ids,0])
                out.append(2*sign*tau*dot(n[ids],chord)/dot(chord,chord)-1)
            elif kind=='curvature':
                e=e.astype(dtype);sq=np.stack((e[:,0]**2,2*e[:,0]*e[:,1],e[:,1]**2),axis=-1)
                X=(e[:,:,None]*base[ids,1:3]).sum(axis=1);H=(sq[:,:,None]*base[ids,3:]).sum(axis=1)
                out.append(sign*tau*dot(n[ids],H)/dot(X,X)-1)
            else:
                e=e.astype(dtype);rad=e[:,0]/ref.m[ids];ang=e[:,1]/ref.D[ids]-rad*ref.c[ids]
                X=rad[:,None]*base[ref.active[ids],1]+ang[:,None]*base[ref.active[ids],2]
                out.append(sign*(dot(X,X)-1))
        return np.concatenate(out)
    signed=[]
    for step in (1.e-5,1.e-6,1.e-7,1.e-8):
        signed.append([step,errors((vals(step)-vals(-step))/(2*dtype(step)))])
    complex_error=errors(z)
    return dict(kinds=[v[0] for v in linear],direct_complex=complex_error,ordinary=ordinary,
                true_signed_recentered=signed,passed=bool(max(complex_error)<5.e-4 and min(max(v) for _,v in signed)<5.e-4))
