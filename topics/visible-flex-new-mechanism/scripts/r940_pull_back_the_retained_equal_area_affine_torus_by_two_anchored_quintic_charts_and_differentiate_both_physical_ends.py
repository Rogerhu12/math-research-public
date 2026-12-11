"""Differentiate and reprice one frozen tensor under complete physical affine and globally positive material shears."""
import numpy as np

import fixed_terminal_quintic_material_shears as chart
import directed_equal_area_post_affinities as aff

pos=aff.positive
I=np.eye(3)
E=np.array([np.diag([1.,-1.,0]),np.diag([0.,1.,-1.]),
            [[0,1,0],[1,0,0],[0,0,0]],[[0,0,1],[0,0,0],[1,0,0]],[[0,0,0],[0,0,1],[0,1,0]]],float)


def normal_rule(T):
    n=np.cross(T[:,0],T[:,1]);w=np.linalg.norm(n,axis=1)
    if min(w)<=0:raise ArithmeticError('degenerate area jet')
    return n/w[:,None],w/w.sum()


def signed_spectrum(T,W):
    U=W@T;lam,V=np.linalg.eigh(U@U.swapaxes(-1,-2))
    return lam,V


def peak_rows(F,W,q,axis_nodes,w_area,n_area,active=False):
    # F contains actual world six-jets, including the baseline area correction and affinity.
    kx,ky=axis_nodes;T=F[:,1:3]
    lam,U=signed_spectrum(T,W)
    low,high=lam[:,0],lam[:,1];n=min(len(q),24)
    sites=[np.argpartition(low,n-1)[:n],np.argpartition(-high,n-1)[:n]]
    area_response=.5*(np.trace(E,axis1=1,axis2=2)-w_area@np.einsum('ni,kij,nj->nk',n_area,E,n_area))
    rows=[];bounds=[];stations=[]
    for axis,sign in ((0,-1),(1,1)):
        idx=sites[axis];v=np.einsum('ni,nij->nj',U[idx,:,axis],W[idx]);Tv=np.einsum('ni,nij->nj',v,T[idx])
        # Relative physical field acts in the post-affine world axes; T already carries its common positive scale.
        phys=np.einsum('ni,kij,nj->nk',Tv,E,Tv)-lam[idx,axis,None]*area_response
        hxx,hxy,hyy=[F[idx,j] for j in (3,4,5)]
        tx,ty=T[idx,0],T[idx,1];u0,u1=v[:,0,None],v[:,1,None]
        fx=2*np.sum(Tv*(u0*hxx+u1*hxy),axis=1);dfx=2*v[:,1]*np.sum(Tv*tx,axis=1)
        fy=2*np.sum(Tv*(u0*hxy+u1*hyy),axis=1);dfy=2*v[:,0]*np.sum(Tv*ty,axis=1)
        matx=fx[:,None]*chart.dense_basis(q[idx,1],ky,0)+dfx[:,None]*chart.dense_basis(q[idx,1],ky,1)
        maty=fy[:,None]*chart.dense_basis(q[idx,0],kx,0)+dfy[:,None]*chart.dense_basis(q[idx,0],kx,1)
        stations.append((idx,v,sign))
        rows.extend(sign*np.column_stack((matx,maty,phys)))
        bounds.extend(-sign*(lam[idx,axis]-1))
    out=(np.asarray(rows),np.asarray(bounds),float(max(1-low.min(),high.max()-1)))
    return (*out,stations) if active else out


def physical_matrix(t,knots,coeff,atoms,den):
    d=sum(w*coeff[j] for j,w in pos.interpolate(float(t),knots))
    P=I+np.einsum('k,kij->ij',d/den,atoms/16)
    return np.linalg.cholesky(P)


def interpolate(t,nodes,value):
    return sum(w*value[j] for j,w in pos.interpolate(float(t),nodes))


def model_factors(model,t,area,baseL,beta,physical):
    st=model.state(float(t));_,K,b,scale=st
    U=aff.reg.rational_jets(area.jets(K),b)[:,1:3]
    n,w=normal_rule(U)
    L=baseL@np.linalg.cholesky(I+np.einsum('j,jik->ik',physical,E))
    P=L@L.T;ratio=aff.theta(P,n,w)
    if not ratio>0:raise ArithmeticError('physical area ratio')
    return st,L,np.sqrt(beta/ratio),U


def finite_difference(model,t,q,area,baseL,beta,nodes,direction,active,rows):
    nm=3*(len(nodes[0])+len(nodes[1]));eps=2**-16
    def values(h):
        x=h*direction;st,L,s,_=model_factors(model,t,area,baseL,beta,x[nm:]);sides=[]
        for ids,v,sg in active:
            pts,J=chart.chart(q[ids],x[:nm],*nodes)
            tang=J@(model.jets(float(t),pts,st,1)@L)*s
            vec=np.einsum('ni,nij->nj',v,tang)
            sides.extend(sg*np.einsum('ni,ni->n',vec,vec))
        return np.asarray(sides)
    fd=(values(eps)-values(-eps))/(2*eps);pred=rows@direction
    e=np.max(abs(fd-pred)/(1+abs(fd)+abs(pred)))
    if not np.isfinite(e) or e>4e-6:raise ArithmeticError('mixed physical and material jet derivative '+str(e))
    return float(e)


def assemble_local(model,q,W,t,area,baseL,beta,axis_nodes):
    st,L,s,U=model_factors(model,t,area,baseL,beta,np.zeros(len(E)))
    F=s*(model.jets(float(t),q,st,2)@L)
    n,w=normal_rule(U@L)
    return peak_rows(F,W,q,axis_nodes,w,n)


def endpoints_after_both(physical,denominator,old,den,atoms,beta,ep,marks):
    from flint import arb
    from signed_directed_quaternion_support import quadratic
    labels,X,chord=marks;L=[];area_bounds=[];length_upper=[]
    eye=np.array([[arb(int(i==j)) for j in range(3)] for i in range(3)],object)
    for t in (0,-1):
        M=eye+np.array([arb(int(x))/(16*den) for x in np.einsum('k,kij->ij',old[t],atoms).flat],object).reshape(3,3)
        F=eye+np.array([arb(int(x))/denominator for x in np.einsum('k,kij->ij',physical[t],E.astype(np.int64)).flat],object).reshape(3,3)
        A=aff.directed_cholesky(M)@aff.directed_cholesky(F)
        gram=A@A.T;rad=sum(((x-y)**2 for x,y in zip(gram.flat,eye.flat)),arb(0)).sqrt().upper()
        lo=(1-rad).lower();hi=(1+rad).upper()
        if not lo>0:return dict(valid=False)
        L.append(A);area_bounds.append((lo,hi));length_upper.append(hi.sqrt().upper())
    (l0,h0),(l1,h1)=area_bounds;sl,su=map(arb,ep['relative_scales'])
    rel_lo=(sl*(l0/h1).sqrt()).lower();rel_hi=(su*(h0/l1).sqrt()).upper()
    D=arb(ep['raw_diameter']);d0=D*length_upper[0]
    out=[]
    for row,sg in zip(ep['signed'],(1,-1)):
        ii=[labels.index(int(j)) for j in row['labels']]
        A,B,T=quadratic(X[0,ii]@L[0],X[1,ii]@L[1],
                        dict(labels=list(range(len(ii))),weights=row['weights'],sign=sg))
        if not B>0:return dict(valid=False)
        if T/B<rel_lo:Q=A+B*rel_lo**2-2*T*rel_lo
        elif T/B>rel_hi:Q=A+B*rel_hi**2-2*T*rel_hi
        else:Q=A-T*T/B
        out.append((Q.sqrt()/d0).lower() if Q>0 else arb(0))
    d=chord@L[1];s0=arb(ep['physical_s0'][0]);beta=arb(float(beta))
    hm=(s0*beta.sqrt()*(sl*(d@d).sqrt()/h1.sqrt()-d0/l0.sqrt())/2).lower()
    diam=(arb(ep['initial_physical_diameter'])*beta.sqrt()*length_upper[0]/l0.sqrt()).upper()
    return dict(valid=bool(min(out)>arb(3)/10 and hm>0),signed=list(map(str,out)),
                image=str(hm),initial_diameter_upper=str(diam),endpoint_area_bounds=[list(map(str,z)) for z in area_bounds])


def all_spectra(model,q,W,when,area,basefun,coef,nodes,axis_nodes,nm,beta):
    worst=np.zeros(2);feet=np.zeros((2,3))
    for t in when:
        a=interpolate(t,nodes,coef);z,J=chart.chart(q,a[:nm],*axis_nodes)
        st,L,s,U=model_factors(model,t,area,basefun(t),beta,a[nm:])
        T=J@(model.jets(float(t),z,st,1)@L)*s;lambda_,_=signed_spectrum(T,W)
        for j,side in enumerate((1-lambda_[:,0],lambda_[:,1]-1)):
            i=int(np.argmax(side))
            if side[i]>worst[j]:worst[j]=side[i];feet[j]=[t,*q[i]]
    return worst,feet
