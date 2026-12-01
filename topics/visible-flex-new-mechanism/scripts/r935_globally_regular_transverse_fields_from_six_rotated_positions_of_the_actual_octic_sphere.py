"""Use seven actual positions on the sphere to form a globally regular signed transverse direction with its true two-jet."""
import numpy as np
from r935_two_native_label_charts_and_saved_secondary_contacts_at_their_original_loads import native_charts
from r935_oblique_threefold_cartesian_positions_and_directed_endpoint_coefficients import add_phase
from r935_a_bounded_circular_residue_seed_on_the_projective_material import extend
from r935_positive_material_time_denominator_and_true_projective_spatial_jets import product
from r935_two_crossed_material_clocks_and_their_actual_cartesian_position_jets import Shape,full_numerator
from r935_the_calibrated_twofold_velocity_of_a_complete_quartic_sphere import jd,unary
from r935_the_two_parities_of_the_forced_projective_meridian import constants


def axes(n):
    u=np.eye(3)[np.argmin(abs(n),axis=1)]
    u-=np.sum(u*n,axis=1)[:,None]*n
    u/=np.linalg.norm(u,axis=1)[:,None]
    return np.stack((u,np.cross(n,u)),axis=1)


def cross_jet(x,y):
    return np.stack([product(x[:,:,(i+1)%3],y[:,:,(i+2)%3])-
                     product(x[:,:,(i+2)%3],y[:,:,(i+1)%3]) for i in range(3)],axis=2)


def dot_jet(x,y):
    return sum(product(x[:,:,i],y[:,:,i]) for i in range(3))


def rotation(j,cosine,sine):
    M=np.eye(3);a=(j+1)%3;b=(j+2)%3
    M[a,a]=M[b,b]=cosine;M[b,a]=sine;M[a,b]=-sine
    return M


def pulled(Y,Q):
    out=Y.copy()
    out[:,1:3]=Q@Y[:,1:3]
    H=Y[:,[3,4,4,5]].reshape(-1,2,2,3)
    B=np.einsum('nai,nbj,nijv->nabv',Q,Q,H)
    out[:,3:]=B[:,[0,0,1],[0,1,1]]
    return out


def projective(world,labels,weights):
    model,axis,modes,fields=world.model,world.axis,world.modes,world.fields
    C,B,R=native_charts(model,np.ones(3),modes,fields,labels,weights)
    alpha,c=map(float,constants(model['projective_half_parameter']))
    for chart in (C,B):
        X=chart.X.copy()
        xx,xy,z=X.transpose(2,0,1)
        one=z*0
        one[:,0]=1
        den=one-alpha*z
        a=den[:,0]
        inv=unary(den,1/a,-1/a**2,2/a**3)
        def transport(Y):
            x,y,h=Y.transpose(2,0,1)
            return np.stack((c*jd(inv,x),c*jd(inv,y),h-alpha*jd(inv,jd(xx,x)+jd(xy,y))),axis=-1)/axis
        chart.V=transport(chart.V)
        for j in range(len(fields)):
            ix=slice(len(modes)+3*j,len(modes)+3*j+3)
            chart.P[:,:,ix]=transport(chart.P[:,:,ix])
        chart.X=np.stack((c*jd(inv,xx),c*jd(inv,xy),jd(inv,z-alpha*one)),axis=-1)*axis
        T=chart.X[:,1:3]
        chart.L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    return C,B,R


def at(world,labels,weights):
    if 'projective_half_parameter' in world.model:
        return extend(world,[projective(world,labels,weights)])[1][0]
    C,B,R=native_charts(world.model,world.axis,world.modes,world.fields,labels,weights)
    donor=world.transfer
    D,E,_=native_charts(donor.model,donor.axis,donor.modes,donor.first,labels,weights)
    for c,g in ((C,D),(B,E)):
        add_phase(g,donor.model,donor.axis,donor.oblique,donor.bearing)
        c.P=np.concatenate([c.P,*[g.six(p)-g.X for p in donor.end]],axis=2)
        c.dim+=9*donor.n
    return extend(world,[(C,B,R)])[1][0]


def prepare(world,grid,parents,times,u):
    """Only one neighboring frame is allocated at a time, and every parent uses those same observed labels."""
    C,B,R=grid
    cc=(1-u*u)/(1+u*u);ss=2*u/(1+u*u)
    native=(C,B)
    tapes=[{} for _ in parents]
    times=sorted(set(times)|{0.,1.})
    frames=[axes(c.labels) for c in native]
    for side,c in enumerate(native):
        for ib,(p,x,spec) in enumerate(parents):
            poly=full_numerator(c,p,x,spec)
            for t in times:tapes[ib][side,t]=[Shape(c,t,p,x,spec,poly=poly).X,[]]
    for j in range(3):
        previous={}
        for sign in (-1,1):
            O=rotation(j,cc,sign*ss)
            dest=at(world,C.labels@O.T,C.weights)
            for side in (0,1):
                c=dest[side]
                # B uses n@R, hence its positive/negative samples for x and y swap.
                turn=O if side==0 else R.T@O@R
                orient=-1 if side==1 and j<2 else 1
                Q=(frames[side]@turn.T)@axes(c.labels).swapaxes(1,2)
                for ib,(p,x,spec) in enumerate(parents):
                    poly=full_numerator(c,p,x,spec)
                    for t in times:
                        yy=pulled(Shape(c,t,p,x,spec,poly=poly).X,Q)
                        if sign<0:previous[ib,side,t]=yy
                        else:tapes[ib][side,t][1].append(orient*(yy-previous.pop((ib,side,t)))/(2*ss))
            del dest
    for side,c in enumerate(native):
        n=c.labels;frame=frames[side]
        pn=np.stack((n,frame[:,0],frame[:,1],-n,np.zeros_like(n),-n),axis=1)
        for tape in tapes:
            for t in times:
                base,D=tape[side,t]
                J=sum(product(pn[:,:,i],cross_jet(D[(i+1)%3],D[(i+2)%3])) for i in range(3))
                tape[side,t]=base,J
    return tapes


_SYM=[(0,0),(1,1),(2,2),(0,1),(0,2),(1,2)]
def sym(q):
    A=np.zeros((3,3))
    for x,(i,j) in zip(q,_SYM,strict=True):A[i,j]=A[j,i]=x
    return A


def cofactor(A):
    return np.stack([np.cross(A[(i+1)%3],A[(i+2)%3]) for i in range(3)])


def dcofactor(A,E):
    return np.stack([np.cross(E[(i+1)%3],A[(i+2)%3])+np.cross(A[(i+1)%3],E[(i+2)%3])
                     for i in range(3)])


class Stage:
    def __init__(self,c,side,t,parent,live,spec,tape,mat,eps,poly,role=None,order=0,ix=None):
        # mat[side,order] consists of the six symmetric coefficients of A-I, then s.
        self.labels=c.labels;self.L=c.L;self.weights=c.weights
        Y=Shape(c,t,parent,live,spec,role,order,ix,poly)
        original,J=tape[side,t]
        z=sum(t**k*a for k,a in enumerate(mat[side]))
        A=np.eye(3)+sym(z[:6]);v=J@cofactor(A).T
        d=dot_jet(v,v);d[:,0]+=eps**2
        h=d[:,0]**(-.5)
        inv=unary(d,h,-.5*h**3,.75*h**5)
        N=product(inv,v)
        self.X=Y.X+original@(A-np.eye(3)).T+z[6]*N
        if role is None:return
        col=[Y.P[:,:,3*j:3*j+3] for j in range(len(ix))]
        for leg in range(2):
            for j in range(7):
                if leg!=side:value=np.zeros_like(N)
                elif j==6:value=N
                else:
                    E=sym(np.eye(6)[j]);dv=J@dcofactor(A,E).T
                    dN=product(inv,dv-product(dot_jet(N,dv),N))
                    value=original@E.T+z[6]*dN
                col.append((t**order)*value)
        self.P=np.stack(col,axis=2).reshape(len(c.X),6,-1)
        self.V=np.zeros_like(c.V);self.dim=1+3*self.P.shape[2]
        self.diagonal=np.asarray([1+9*j+4*k for j in range(len(col)) for k in range(3)])
    def six(self,unused):return self.X
    def bind(self,jac):
        return jac[...,self.diagonal].reshape(jac.shape[:-1]+(-1,3)).sum(axis=-1)
