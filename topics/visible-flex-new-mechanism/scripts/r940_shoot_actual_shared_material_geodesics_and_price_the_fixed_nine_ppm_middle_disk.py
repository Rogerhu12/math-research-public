"""Compare true geodesic triangle data against the unchanged central material disk."""
from pathlib import Path
from math import sqrt
import json,sys
import numpy as np
from numba import njit
from scipy import sparse as sp
from scipy.optimize import lsq_linear
import r940_the_three_independent_nine_ppm_caps_as_paired_material_two_jets_for_geodesic_shooting as near


@njit(cache=True)
def tensors(tab,knots,z):
    x=near.material_jet(tab,knots,z[0],z[1]);U=x[1];V=x[2];a=U@U;b=U@V;c=V@V;d=a*c-b*b
    n=np.cross(U,V)/sqrt(d);g=np.array([[a,b],[b,c]])
    gamma=np.empty((2,3));second=np.empty(3)
    for j in range(3):
        W=x[3+j];p=U@W;q=V@W
        gamma[0,j]=(c*p-b*q)/d;gamma[1,j]=(a*q-b*p)/d;second[j]=n@W
    K=(second[0]*second[2]-second[1]**2)/d
    return g,gamma,K


@njit(cache=True)
def rhs(tab,knots,y):
    g,conn,K=tensors(tab,knots,y);v=y[2:4];f=np.zeros(6);f[:2]=v
    A=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
    f[2:4]=-conn@A;f[4]=y[5];f[5]=-K*(v@(g@v))*y[4]
    return f


@njit(cache=True)
def path(tab,k,p,v,n):
    y=np.zeros(6);y[:2]=p;y[2:4]=v;y[5]=1.;Y=np.empty((n+1,6));Y[0]=y
    dt=1./n
    for i in range(n):
        a=rhs(tab,k,y);b=rhs(tab,k,y+dt*a/2);c=rhs(tab,k,y+dt*b/2);d=rhs(tab,k,y+dt*c)
        y+=dt/6*(a+2*b+2*c+d);Y[i+1]=y
    return Y


@njit(cache=True)
def frame(g,v):
    cov=g@v;length=sqrt(cov@v);T=v/length
    E=np.array([-cov[1],cov[0]])/(length*sqrt(np.linalg.det(g)))
    return length,T,E


@njit(cache=True)
def shoot(tab,k,p,q,steps):
    v=q-p;g=tensors(tab,k,p)[0]
    previous=1e10
    for i in range(15):
        Y=path(tab,k,p,v,steps);end=Y[-1];delta=q-end[:2];miss=np.max(np.abs(delta))
        ell,T,E=frame(g,v)
        if miss<3.e-12:return Y,ell,miss
        if i>=4 and miss>.70*previous:
            # Differentiate the actual discrete endpoint if its RK chart crosses a spline knot.
            M=np.empty((2,2))
            for j in range(2):
                h=2e-7*(1+abs(v[j]));a=v.copy();b=v.copy();a[j]+=h;b[j]-=h
                M[:,j]=(path(tab,k,p,a,steps)[-1,:2]-path(tab,k,p,b,steps)[-1,:2])/(2*h)
            v=v+np.linalg.solve(M,delta);previous=miss;continue
        previous=miss
        H=tensors(tab,k,end)[0];_,U,W=frame(H,end[2:4])
        v=v+T*(U@(H@delta))+E*(W@(H@delta))/end[4]
    print('FAILED SHORT GEODESIC',p[0],p[1],q[0],q[1],miss,steps)
    raise ValueError('geodesic endpoint iteration did not converge')


@njit(cache=True)
def edges(tab,k,q,E,n):
    P=np.empty((len(E),n+1,6));L=np.empty(len(E));ends=np.empty((len(E),2,2));worst=0.
    for i in range(len(E)):
        a,b=E[i];Y,h,er=shoot(tab,k,q[a],q[b],n);P[i]=Y;L[i]=h;worst=max(worst,er)
        for j,z in enumerate((Y[0],Y[-1])):
            g=tensors(tab,k,z)[0];ends[i,j]=(g@z[2:4])/h
    return P,L,ends,worst


@njit(cache=True)
def fans(tab,k,q,F,opp,P,L,n):
    G=np.empty((len(F),3,3,2,2));charges=np.empty((len(F),3,4));worst=0.;minimum=1e50
    for i in range(len(F)):
        a,b,c=F[i];j=opp[i];sign=1 if b<c else -1
        for j0 in range(3):
            s=j0+1;end=P[j,(s*n//4 if sign>0 else (4-s)*n//4)]
            Y,ell,er=shoot(tab,k,q[a],end[:2],n);worst=max(worst,er);last=Y[-1];g=tensors(tab,k,last)[0]
            vel=last[2:4];ep=sign*((g@vel)@end[2:4])/sqrt(vel@(g@vel))
            b2=L[j]**2-ep**2
            if b2<=0 or np.min(Y[1:,4])<=0:raise ValueError('singular radial Jacobi fan')
            minimum=min(minimum,b2/L[j]**2);be=sqrt(b2);J=last[4]
            charges[i,j0,0]=(be/ell)*(1-last[5]/J)
            for r in range(3):
                x=(r+1)/4;ratio=Y[(r+1)*n//4,4]/J
                G[i,j0,r]=np.array([[ell**2,x*ell*ep],[x*ell*ep,(x*ep)**2+b2*ratio**2]])
                charges[i,j0,r+1]=(be/ell)*(ratio/x-1)
    return G,charges,worst,minimum


def mesh(c):
    v=np.asarray(c['radial']);phi=np.linspace(0.,np.pi/2,c['longitude']+1)
    points=np.stack(np.meshgrid(v,phi,indexing='ij'),axis=-1).reshape(-1,2)
    m=len(phi);F=[]
    for i in range(len(v)-1):
        for j in range(m-1):
            a=i*m+j;b=a+m;d=a+1;e=b+1
            F.extend([(a,b,e),(a,e,d)] if (i+j)%2==0 else [(a,b,d),(d,b,e)])
    F=np.asarray(F);E=np.array(sorted({tuple(sorted((int(u),int(v)))) for a,b,c in F for u,v in ((a,b),(b,c),(c,a))}))
    ids={tuple(k):i for i,k in enumerate(E)};opp=np.array([ids[tuple(sorted((b,c)))] for _,b,c in F])
    # The equator is a material geodesic; meridian axes and the two endpoints of its marked quadrant are kept.
    fixed=np.zeros((len(points),2),bool);fixed[:,0]=(points[:,0]==0)|(points[:,0]==v[-1])
    fixed[:,1]=(points[:,1]==0)|(points[:,1]==phi[-1])
    return points,F,E,opp,fixed


def edge_correction(E,ref,L,ends,fixed,cap):
    d=2*len(fixed);A=sp.lil_matrix((len(E),d))
    for i,(a,b) in enumerate(E):
        A[i,2*a:2*a+2]=-ends[i,0]/L[i];A[i,2*b:2*b+2]=ends[i,1]/L[i]
    free=~fixed.ravel();A=A.tocsr()[:,free]
    # Bounded physical material-coordinate changes. The initial central metric is held exactly.
    from scipy.optimize import linprog
    from scipy.sparse import hstack,vstack
    y=np.log(L/ref);ones=-np.ones((len(E),1))
    K=vstack([hstack([A,ones]),hstack([-A,ones])]).tocsr()
    fit=linprog(np.r_[np.zeros(A.shape[1]),1.],A_ub=K,b_ub=np.r_[-y,y],
                bounds=[(-cap,cap)]*A.shape[1]+[(0,None)],method='highs',
                options={'primal_feasibility_tolerance':1e-10,'dual_feasibility_tolerance':1e-10})
    if not fit.success:raise ArithmeticError(fit.message)
    shift=np.zeros(d);shift[free]=fit.x[:-1];return shift.reshape(-1,2)


def proposal(Y,G0,L0,H0):
    G,L,H=Y;I=np.linalg.inv(np.linalg.cholesky(G0));ev=np.linalg.eigvalsh(I@G@np.swapaxes(I,-1,-2))
    resid=ev-1;worst=np.unravel_index(np.argmax(abs(resid)),resid.shape)
    return dict(whole_fan_ppm=[float(-resid[...,0].min()*1e6),float(resid[...,1].max()*1e6)],
                side_ppm=float(np.max(np.abs(L/L0-1))*1e6),worst=list(map(int,worst)),
                signed_moment=float(np.max(np.abs(H[:,:,0]-H0[:,:,0]))),
                angular_green=float(np.max(np.abs(H[:,:,1:]-H0[:,:,1:]))))


@njit(cache=True)
def mirror_arcs(tab,knots,nodes,weights):
    result=np.zeros(3)
    for k in range(len(knots)-1):
        lo=knots[k];b=(knots[k+1]-lo)/2
        for i in range(len(nodes)):
            v=lo+b*(1+nodes[i])
            for j,phi in enumerate((0.,np.pi/2)):
                z=near.material_jet(tab,knots,v,phi)[1]
                result[j]+=b*weights[i]*sqrt(z@z)
    panels=tab.shape[1]-1;h=np.pi/(2*panels)
    for a in range(panels):
        for i in range(len(nodes)):
            phi=h*(a+(1+nodes[i])/2);z=near.material_jet(tab,knots,0.,phi)[2]
            result[2]+=h/2*weights[i]*sqrt(z@z)
    return result


def main():
    c=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    conf=json.loads((root/'actual-fixed-nine-ppm-input.json').read_text());model=near.coefficients(root,conf)
    q,F,E,opp,fixed=mesh(c);shifts={};records=[];last={}
    for level,(panels,n) in enumerate(c['resolutions']):
        stage={};ref=None;arc_ref=None
        for ix in (2,0,1):
            tab,k=near.tabulate(model,ix,panels)
            qa,wa=np.polynomial.legendre.leggauss(12);qb,wb=np.polynomial.legendre.leggauss(24)
            arcs=mirror_arcs(tab,k,qb,wb);coarse_arc=mirror_arcs(tab,k,qa,wa)
            if ix==2:arc_ref=arcs
            print('MIRROR MERIDIANS AND EQUATOR',ix,panels,arcs.tolist(),
                  ((arcs/arc_ref)**2*1e6-1e6).tolist(),np.max(abs(arcs-coarse_arc)),flush=True)
            def inspect(points):
                P,L,ends,er=edges(tab,k,points,E,n);G,H,r,s=fans(tab,k,points,F,opp,P,L,n)
                return (G,L,H),ends,max(er,r),s
            result,ends,e,angle=inspect(q)
            if ix==2:
                ref=result
                X=near.material_jet(tab,k,0.,0.)
                print('FROZEN REFERENCE',panels,n,X[0].tolist(),float(e),len(q),len(F),flush=True)
                continue
            G,L,H=result;raw=proposal(result,*ref)
            if level==0:shifts[ix]=edge_correction(E,ref[1],L,ends,fixed,c['max_vertex_change'])
            changed,_,er,angle2=inspect(q+shifts[ix]);new=proposal(changed,*ref)
            # Compare changes, not distances of curves from distinct numerical integrations.
            diff=None
            if ix in last:
                delta=L/ref[1]-last[ix][0]
                diff=[float(abs(delta).max()*1e6),float(np.max(abs((H-ref[2])-last[ix][1])))]
            last[ix]=(L/ref[1],H-ref[2])
            record=dict(physical_pose=[0,9,18][ix],panels=panels,steps=n,old=raw,new=new,
                        max_material_shift=float(abs(shifts[ix]).max()),endpoint=float(max(e,er)),
                        nonradial_sine_squared=float(min(angle,angle2)),change_from_previous=diff)
            records.append(record);print('GENUINE NINE-PPM PHYSICAL FAN',json.dumps(record),flush=True)
            buf={f'shift_{d}':v for d,v in shifts.items()}
            np.savez_compressed(out/f'fixed-middle-{ix}-{panels}-{n}-registered-geodesics.npz',
                                vertices=q,faces=F,edges=E,initial_side=ref[1],initial_tensor=ref[0],initial_charge=ref[2],
                                physical_side=L,physical_tensor=G,physical_charge=H,
                                adjusted_side=changed[1],adjusted_tensor=changed[0],adjusted_charge=changed[2],**buf)
            (out/'whole-fixed-middle-fan-prices.json').write_text(json.dumps(records,indent=2)+'\n')
if __name__=='__main__':main()
