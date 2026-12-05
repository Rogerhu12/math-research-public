"""Fit the second derivative of the entire physical donor graft with positive sectional supports."""
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import r939_invert_the_complete_polar_center_section_and_continue_the_native_waist_across_both_physical_splices as ports

def collocate(B,left,right,widths,count):
    u=np.linspace(0.,np.pi/2,count);A=B.angle(u,0);rows=[[],[],[]];bias=[[],[],[]];orig=[];num=[]
    for s,sg,width,donor in ((B.z0,1,widths[0],left),(B.z1,-1,widths[1],right)):
        frac=np.unique(np.r_[np.arange(21)/20,.10+(1-np.cos(np.arange(15)*np.pi/14))*.45])
        z=s+sg*width*frac;u2=np.tile(u,len(z));z2=np.repeat(z,len(u))
        H=donor.section(z2,u2);f,df,ddf=ports.graft(z,B.z0,B.z1,widths)
        t=[B.rad((z-B.z0)/B.span,j)/B.span**j for j in range(3)]
        rd=(f[:,None]*t[0],f[:,None]*t[1]+df[:,None]*t[0],f[:,None]*t[2]+2*df[:,None]*t[1]+ddf[:,None]*t[0])
        for j in range(3):rows[j].append(sparse.kron(rd[j],A,format='csr'))
        f,df,ddf=[np.repeat(v,len(u)) for v in (f,df,ddf)]
        const=((1-f)*H[0],(1-f)*H[1]-df*H[0],(1-f)*H[2]-2*df*H[1]-ddf*H[0])
        for j in range(3):bias[j].append(const[j])
        orig.append(H[:3]);num.append(len(z2))
    return [sparse.vstack(v,format='csr') for v in rows],[np.concatenate(v) for v in bias],np.hstack(orig),num

def fit(B,left,right,r,budget,slab,widths,count,prior=None):
    nc=B.na*B.nr;I=sparse.eye(B.na)
    T2=sparse.kron(B.D2,I,format='csr');floor=sparse.kron(sparse.eye(B.nr),B.radius_controls(),format='csr')
    ysupport=sparse.kron(sparse.eye(B.nr),B.angle(np.array([np.pi/2]),0),format='csr')
    upper=np.repeat(np.sqrt((budget-r)**2-B.zg**2),B.na)
    bounds=[(.002,float(v)) for v in upper]+[(0,None)]*3
    U,C,H,num=collocate(B,left,right,widths,count)
    # h' of the donor supplies a genuine supporting line for (1+s^2)^(3/2) at every splice point.
    p=H[1];history=[];best=None;cap=1/(2*r)
    z=np.repeat(B.zg,B.na);ang=np.tile(np.linspace(0,np.pi/2,B.na),B.nr)
    rand=(z-B.z0)/B.span
    Z=B.rad(rand,0);A=B.angle(ang,0);selector=sparse.csr_matrix((Z[:,:,None]*A[:,None,:]).reshape(len(z),nc))
    if prior is None:
        ends=[d.section(np.full(B.na,s),ang[:B.na])[0] for s,d in ((B.z0,left),(B.z1,right))]
        ref=np.ravel((1-B.greville[:,None])*ends[0]+B.greville[:,None]*ends[1])
    else:ref=prior.evaluate(z,ang)
    for step in range(3):
        E=[];tar=[]
        def add(A,b,slack=(0.,0.,0.)):
            cols=[sparse.csr_matrix(np.broadcast_to(v,(A.shape[0],))[:,None]) for v in slack]
            E.append(sparse.hstack((A,*cols),format='csr'));tar.append(np.broadcast_to(b,(A.shape[0],)))
        add(-floor,-.003);add(ysupport,slab-r)
        add(T2,cap-.007);add(-T2,60.)
        f=np.hypot(1.,p);fp=3*p*f;offset=f**3-fp*p
        add(U[2]-cap*sparse.diags(fp)@U[1],cap*(offset+fp*C[1])-C[2]-.004,(-1.,0.,0.))
        # Minimize the residual at the actual graft and restrict excessive residuals of the lower curvature.
        add(-U[2],52.+C[2],(-1.,0.,0.))
        for j,scale in ((0,.001),(1,.12),(2,12.)):
            add(U[j],H[j]-C[j],(0.,-scale,0.));add(-U[j],C[j]-H[j],(0.,-scale,0.))
        add(selector,ref,(0.,0.,-1.));add(-selector,-ref,(0.,0.,-1.))
        eta=np.r_[np.zeros(nc),1.,.001,.06]
        sol=linprog(eta,A_ub=sparse.vstack(E),b_ub=np.concatenate(tar),bounds=bounds,method='highs')
        if not sol.success:
            if best is None:raise ArithmeticError('Whole-splice LP '+sol.message)
            break
        controls=sol.x[:nc];p1=C[1]+U[1]@controls;s2=C[2]+U[2]@controls
        qz=s2/np.hypot(1.,p1)**3;score=float(qz.max())
        history.append(dict(step=step,splice_upper_slack=sol.x[-3],donor_fit=sol.x[-2],prior_departure=sol.x[-1],
                            qz_upper=score,each_side=[float(a.max()) for a in np.split(qz,np.cumsum(num)[:-1])],minimum_radius_control=float(np.min(floor@controls))))
        if best is None or score<best[0]:best=(score,controls.reshape(B.nr,B.na))
        if score<=cap-.002:break
        p=p1
    return best[1],history
