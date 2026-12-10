"""Local constant-coefficient Dirichlet comparison for the original retained low displacement."""
import numpy as np
from r633_original_material_moment_data import LD, UP, SM, FREQ, REAL_JET, TO_UNIFORM
from r607_south_physical_dtn import CollarBank

N=LD(1062)
WEAK=LD('1.220e-15')

def coefficients(root,nodes,g):
    bank=CollarBank(root/'16212781065',float(nodes[0]),float(nodes[1]))
    cc=bank.coeff(0)
    a0=-LD(cc[0,0,0])
    c=LD(float(LD(cc[2,0,0])/LD(cc[0,0,0])))
    if min(a0,c)<=0 or g['chi'] or g['shell']:raise ValueError('nonelliptic element or changed support')
    ec=[];ea=[]; conn=[]
    def sup(q):
        return (np.sum(abs(q[:,0]))+2*np.sum(abs(q[:,1:])))*UP+SM
    for j,(header,*_) in enumerate(bank.rows):
        q=bank.coeff(j)[:3].astype(LD)
        if np.any(q[:,:,709:]!=0):raise ValueError('nonzero native tail')
        a,s,d=q[:,:,:709]
        if a[0,0]>=0 or d[0,0]>=0:raise ValueError('ellipticity sign')
        ra=(LD(header[2])+LD(g['dA']))*UP+SM;rd=(LD(header[4])+LD(g['dD']))*UP+SM
        da=a.copy(); da[0,0]+=a0
        radius=LD('3e-16')*(sup(d)+(1+c)*sup(a)+a0)+SM
        ec.append((sup(d-c*a)+rd+c*ra+radius)*UP+SM)
        ea.append((sup(da)+ra+radius)*UP+SM)
        conn.append((sup(d-a)+rd+ra+radius)*UP+SM)
    return a0,c,max(ea),max(ec),max(conn)

def source_bounds(m,row,full,eta_xi,extra,kt,kti,point,tab,cs,ssi):
    h=LD(m['nodes'][1])-LD(m['nodes'][0])
    # Both end traces are genuine nodes. The fitted Z representatives have zero endpoint height.
    boundary=np.array(tab[[0,6],0,:])+kt[None,:]+2*FREQ[None,:]*extra
    sup=np.array(point[[0,6]])+kti[None,:]+2*ssi[None,:]*extra
    pulse=LD('1.237e-5')*np.sqrt(h)
    base=(LD('4.395e-17') if full else LD(0))
    d2=np.array(m['momentL2'][0])+np.sqrt(h)*base*FREQ+eta_xi*np.minimum(cs[0],pulse*FREQ)
    di=np.array(m['momentUniform'][0])+np.sqrt(h)*base*REAL_JET+eta_xi*np.minimum(cs[1],pulse*REAL_JET)
    return tuple(x*UP+SM for x in (boundary,sup,d2,di))

def refine(m,row,h,full,amin,A,E,D,w,iw,u,J,jl,pure,reg,wf,
           v,vi,dt,di,boundary,supends,dip,dips):
    a0,c,ea,ec,connection=m['elliptic']
    sq=np.sqrt(c); q=sq*N*h/2
    k=2/sq*(-np.expm1(-min(q,LD(1)))+max(LD(0),np.log(q))/np.exp(LD(1)))
    kin=min(LD(1),np.tanh(q))*UP+SM
    # coth(x) - 1/x is nonnegative, increasing, and bounded by 1.
    asym=min(LD(1),1/np.tanh(q)-1/q)*UP+SM
    M=354
    # For every tail of the finite sine multiplier split its L1 integral at
    # 2/M. The normalized integral of 2 min(M,csc(x/2)) is bounded by
    # 4/pi (1+log(2*M)), since tan(1/(2*M)) >= 1/(2*M).
    # Summation by parts preserves this bound for monotone weights in [0,1].
    hil=LD('9.64')
    # Sharper separate endpoint prices are also available in L2 times the
    # norm of real point evaluation on this exact 709-dimensional subspace.
    hd=np.sqrt(np.sum(boundary**2,axis=0))*UP+SM
    hi=np.max(supends,axis=0)*UP+SM
    dr=np.array([dip[j]/h+sq*(kin*(boundary[0,j+1]+boundary[1,j+1])/2+asym*dip[j+1]/2) for j in (0,1)])*UP+SM
    dri=np.array([dips[j]/h+sq*(
        kin*sum(min(REAL_JET[0]*x,hil*y) for x,y in zip(boundary[:,j+1],supends[:,j+1]))/2+
        asym*min(REAL_JET[0]*dip[j+1],hil*dips[j+1])/2) for j in (0,1)])*UP+SM
    # tanh(x)/x and (coth(x)-1/x)/x are positive mixtures of
    # circle resolvents (1-b*dtheta^2)^(-1) with total masses 1
    # and 1/3 respectively, by the partial fraction expansions.
    # Bernstein bounds the third angular derivative of the band-limited
    # endpoints by N times the measured second derivative.
    for j in (0,1):
        add=LD(1) if j==0 else N
        env=LD('.5')*h*c*add
        dri[j]=min(dri[j],(dips[j]/h+env*(np.sum(supends[:,2])/2+dips[2]/6))*UP+SM)
    # By the maximum principle on the real angular cylinder, both the
    # homogeneous field and its tau derivative attain their sup on the two ends.
    # For angular L2 the homogeneous derivative price follows modewise by
    # centering sinh/cosh at the physical midpoint.
    hforced=np.array([h*h/8,h/(2*sq),k/(2*sq)])*UP+SM
    dforced=np.array([h,k])*UP+SM
    zval=np.zeros(3,dtype=LD); zdr=np.zeros(2,dtype=LD)
    raw=wf*LD(row['F'][1])*UP
    if full:
        f0=LD('.25')*h*(1+h*h)
        n=np.arange(1,355,dtype=LD)*3
        energi=np.minimum(h/4,1/(2*sq*n))*np.maximum(1,(1+n*n)/(c*n*n))
        zval=WEAK*np.array([np.sqrt(max(f0,np.max(energi))) if j==0 else
            np.max(n**j*np.sqrt(energi)) for j in range(3)])/a0*UP+SM
        eps=h*LD(2)**(-np.arange(32,dtype=LD))
        prim=np.min(WEAK*(1/np.sqrt(h)+1/np.sqrt(eps)+np.sqrt((1+N*N)*h))+raw*eps)
        zdr=prim*np.array([1,N])*(2+2*sq*k)/a0*UP+SM
    spatial=m.get('spatial',False)
    if spatial:
        from r633_exterior_comparison import point_weights
        hp,dp,zp,zd=point_weights(h,c,a0,full,raw)
    else:
        hp,dp,zp,zd=(REAL_JET[0]*x for x in (hforced,dforced,zval,zdr))
    # Compare full true physical coefficients on the same cell, retaining the
    # original raw Gauss forcing and its coefficient-freezing error.
    for _ in range(80):
        f=(ec*v[2]+2*E*(dt[1]+u*v[1])+u*connection*dt[0]+
           w*w*jl*(LD('1.54')*iw*dt[0]+LD('.72')*iw*v[1]+v[0])+pure+reg+ea/a0*raw)/amin*UP+SM
        new=np.minimum(v,hd+hforced*f+zval)*UP+SM
        dnew=np.minimum(dt[:2],dr+dforced*f+zdr)*UP+SM
        vinew=np.minimum(vi,hi+(hp*f+zp))*UP+SM
        dinew=np.minimum(di[:2],dri+(dp*f+zd))*UP+SM
        if np.all(new>=v) and np.all(dnew>=dt[:2]) and np.all(vinew>=vi) and np.all(dinew>=di[:2]):break
        vi=np.minimum(vi,vinew);di[:2]=np.minimum(di[:2],dinew)
        v=np.minimum(v,new);dt[:2]=np.minimum(dt[:2],dnew)
        if spatial:
            v=np.minimum(v,vi);dt[:2]=np.minimum(dt[:2],di[:2])
    return v,vi,dt,di

def extremal_fields(m,row,h,full,xi,extra,tr,*args):
    a=source_bounds(m,row,full,xi,extra,*m['boundary'],m['dipPulse'],tr)
    return refine(m,row,h,full,*args,*a)
