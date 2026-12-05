"""Fit the normalized center acceleration on the entire graded net and exchange independent physical splice peaks."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r939_install_the_two_true_angular_endpoint_spectra_in_the_radial_control_net_of_each_moving_center_bridge as boundary
P=boundary.P

def rows(B,z,u):
    x=(z-B.z0)/B.span;T=[B.rad(x,j)[:,B.free]/B.span**j for j in range(3)]
    A=B.angle(u,0);R=A+B.angle(u,2)
    def mul(t,a):return sparse.csr_matrix((t[:,:,None]*a[:,None,:]).reshape(len(z),-1))
    return [mul(T[0],A),mul(T[1],A),mul(T[2],A),mul(T[0],R)]

def system(B,left,right,widths,z,u):
    V=rows(B,z,u);A=B.fixed(z,u);f,d,dd=P.graft(z,B.z0,B.z1,widths)
    H=np.zeros_like(A);l=z<=B.z0+widths[0];r=z>=B.z1-widths[1]
    if l.any():H[:,l]=left.section(z[l],u[l])
    if r.any():H[:,r]=right.section(z[r],u[r])
    M=[sparse.diags(f)@V[0],sparse.diags(d)@V[0]+sparse.diags(f)@V[1],
       sparse.diags(dd)@V[0]+2*sparse.diags(d)@V[1]+sparse.diags(f)@V[2],sparse.diags(f)@V[3]]
    D=H+f*(A-H);D[1]+=d*(A[0]-H[0]);D[2]+=2*d*(A[1]-H[1])+dd*(A[0]-H[0])
    return M,D[[0,1,2,5]],H,f

def fit(B,left,right,widths,old,limits,settings):
    nr,na=len(B.free),B.na;nc=nr*na;r=limits['r'];cap=1/(2*r)
    knots=np.unique(B.t);qu=np.linspace(0.,np.pi/2,settings['angular_collocation'])
    def grids(offset):
        frac=((np.arange(6)+offset)/6).clip(0,1)
        s=(knots[:-1,None]+np.diff(knots)[:,None]*frac).ravel()
        zs=np.unique(np.r_[B.z0+B.span*s,B.zg,B.z0+widths[0]*(np.arange(19)+offset)/19,B.z1-widths[1]*(np.arange(19)+offset)/19])
        us=np.unique(np.r_[0.,np.clip(qu+offset*(qu[1]-qu[0]),0.,np.pi/2),np.pi/2])
        return [g.ravel() for g in np.meshgrid(zs,us,indexing='ij')]
    z,u=grids(0);test_z,test_u=grids(.46)
    M,b,hard,f=system(B,left,right,widths,z,u)
    H,g,_,_=system(B,left,right,widths,test_z,test_u)
    y=(z-B.z0)/B.span;v=old.B.evaluate(old.C,old.B.z0+y*old.B.span,u)
    desired=v[0];slope=(1-f)*hard[1]+f*v[1]*old.B.span/B.span
    R=sparse.kron(sparse.eye(nr),B.radius_controls(),format='csr')
    Lim=np.repeat(np.sqrt((limits['world']-r)**2-B.zg[B.free]**2),na)
    slab=sparse.kron(sparse.eye(nr),B.angle(np.array([np.pi/2]),0),format='csr')
    active=np.zeros(len(test_z),dtype=bool);history=[];winner=None
    C=B.coeff[B.idx]
    ang=np.linspace(0,np.pi/2,2001);fixed_r=C@((1-B.freq[:,None]**2)*np.cos(B.freq[:,None]*ang))
    for k in range(settings['exchanges']):
        Z=np.r_[z,test_z[active]];U=np.r_[u,test_u[active]]
        Mat=[sparse.vstack((m,h[active]),format='csr') for m,h in zip(M,H)]
        bias=np.column_stack((b,g[:,active]))
        if k==0:p=slope
        else:p=bias[1]+Mat[1]@coef
        F=np.hypot(1.,p);df=3*p*F;zmargin=np.minimum(abs(Z-B.z0)/widths[0],abs(Z-B.z1)/widths[1])
        reserve=.005+.074*np.minimum(zmargin,1.)**2
        reserve=np.where(zmargin<.13,.001,reserve)
        A=[];bb=[]
        def add(E,val,slack=(0.,0.,0.)):
            cols=[sparse.csr_matrix(np.broadcast_to(v,(E.shape[0],))[:,None]) for v in slack]
            A.append(sparse.hstack((E,*cols),format='csr'));bb.append(np.broadcast_to(val,(E.shape[0],)))
        add(-R,-.003);add(slab,limits['slab']-r)
        add(-Mat[3],bias[3]-.002)
        add(Mat[2]-sparse.diags(cap*df)@Mat[1],cap*(F**3+df*(bias[1]-p))-bias[2]-reserve,(-1.,0.,0.))
        # Keep downward turning free; the last variable is only a small regularizer.
        add(-Mat[2],bias[2],(0.,0.,-1.))
        add(Mat[0],np.sqrt((limits['world']-r)**2-Z*Z)-bias[0])
        yspan=abs(U-np.pi/2)<1.e-12
        add(Mat[0][yspan],limits['slab']-r-bias[0,yspan])
        add(M[0],desired-b[0],(0.,-1.,0.));add(-M[0],b[0]-desired,(0.,-1.,0.))
        res=linprog(np.r_[np.zeros(nc),1.,.018,.00002],A_ub=sparse.vstack(A,format='csr'),b_ub=np.concatenate(bb),
                    bounds=[(.0002,v) for v in Lim]+[(0,None)]*3,method='highs')
        if not res.success:
            if winner is None:raise ArithmeticError('True boundary-spectrum fit '+res.message)
            break
        coef=res.x[:nc];q=(g[2]+H[2]@coef)/np.hypot(1.,g[1]+H[1]@coef)**3
        q0=(b[2]+M[2]@coef)/np.hypot(1.,b[1]+M[1]@coef)**3
        sc=max(q.max(),q0.max());C=np.zeros((B.nr,B.na));C[B.free]=coef.reshape(nr,na)
        if winner is None or sc<winner[0]:winner=(sc,C)
        history.append(dict(pass_number=k,added=int(active.sum()),linear_slack=float(res.x[-3]),max_deviation=float(res.x[-2]),
                            maximal_downward_acceleration=float(res.x[-1]),training_qz=float(q0.max()),exchange_qz=float(q.max()),
                            minimum_radius=float((g[3]+H[3]@coef).min()),fixed_boundary_curvature_control=float(fixed_r.min())))
        banned=(~active)&(q>cap-.04)
        for band in np.array_split(np.argsort(test_z),18):
            ids=band[banned[band]];active[ids[np.argsort(q[ids])[-18:]]]=True
        if sc<cap-.008 and k>=1:break
    return winner[1],history
