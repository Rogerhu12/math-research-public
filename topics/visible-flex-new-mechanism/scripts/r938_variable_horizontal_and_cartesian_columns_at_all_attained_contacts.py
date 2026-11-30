"""All sixty-two raw shape columns at actual targets and both real-shell contact orientations."""
from fractions import Fraction
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import linprog
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_actual_registered_convex_upper_and_polar_lower_tensor_cuts import dataset
from r938_two_buffered_spaces_without_the_retired_R924_reference import DEN


def physical_rows(port,z,observations,job,tau):
    n=port.ncolumns;q,a0,_=unpack(z);a=port.amplitude(q,a0,0.);values=port.split(q)[-1]
    cuts={k:[] for k in ('strain','small_stretch','curvature','ball','fixed_projection')};summary={}
    def add(k,f,d):
        if not np.isfinite(f) or not np.isfinite(d).all():raise ValueError('nonfinite '+k)
        if np.any(d):cuts[k].append((float(f),np.asarray(d,float)))
    def principal(Y,J):
        _,T,V,B,C,D=Y;W=np.cross(T,V);area=np.linalg.norm(W)
        if area<=0:raise ArithmeticError('zero tangent frame on two-bridge shell')
        N=W/area;dw=np.cross(J[1].T,V)+np.cross(T,J[2].T);dn=((dw-(dw@N)[:,None]*N)/area).T
        A=np.stack((T,V),axis=1);k,M=eigh([[N@B,N@C],[N@C,N@D]],A.T@A)
        for i,kap in enumerate(k):
            s,t=M[:,i];X=s*T+t*V;h=s*s*B+2*s*t*C+t*t*D
            dX=s*J[1]+t*J[2];dH=s*s*J[3]+2*s*t*J[4]+t*t*J[5]
            add('curvature',tau*abs(kap),tau*np.sign(kap)*(h@dn+N@dH-2*kap*X@dX))
    for arm in (0,1):
        for grid in (0,1):
            g=dataset(port,z,grid,arm);t,p=g['t'],g['p'];A=g['A']
            Y=port.meridians(t,p,a,values)['six'].reshape(6,-1,3)
            horizontal=A[:,:2,:];hw,hu=np.linalg.eigh(horizontal.transpose(0,2,1)@horizontal)
            e,V=np.linalg.eigh(A.transpose(0,2,1)@A);eta=np.max(abs(e-1),axis=1)
            T,C=Y[1:3];W=np.cross(T,C);ar=np.linalg.norm(W,axis=1)
            if np.any(ar<=0):raise ArithmeticError('singular registered bridge')
            l,m,h=np.einsum('jnd,nd->jn',Y[3:],W/ar[:,None])
            E,F,G=np.sum(T*T,axis=1),np.sum(T*C,axis=1),np.sum(C*C,axis=1)
            mean=(l*G-2*m*F+h*E)/(2*ar**2);kap=abs(mean)+np.sqrt(np.maximum(0.,mean**2-(l*h-m*m)/ar**2))
            count=job['selected_nodes'];ids=np.unique(np.r_[np.argsort(-eta)[:count],np.argsort(e[:,0])[:count],np.argsort(-kap)[:count],np.argsort(-abs(hw[:,1]-1.))[:count]])
            worst=int(np.argmax(kap));ii,jj=divmod(worst,len(p))
            summary[str([arm,grid])]=dict(eta=float(eta.max()),min_stretch=float(np.sqrt(max(0.,e[:,0].min()))),
                tau_k=float(tau*kap[worst]),horizontal_rank_one_peak=float(abs(hw[:,1]-1).max()),t=float(t[ii]),phi=float(p[jj]),six=Y[:,worst].tolist())
            for i in np.unique(ids//len(p)):
                chosen=ids[ids//len(p)==i];j=chosen%len(p)
                J=port.shape_jac(t[i:i+1],p[j],a,values)[:,0]
                bounds=port.world.law.law.bound(*[Fraction.from_float(float(t[i]))]*2)
                m,d=[(v.lo+v.hi)/(2*DEN) for v in bounds]
                for at,idx in enumerate(chosen):
                    Z=J[:,at];principal(Y[:,idx],Z)
                    # Horizontal Gram uses the physical xy columns, including their
                    # dependence on height through the common nonlinear projector.
                    u0=hu[idx,:,1];xy=horizontal[idx]@u0
                    dxy=Z[1,:2]*(u0[0]/m)+Z[2,:2]*(u0[1]/d)
                    add('fixed_projection',abs(hw[idx,1]-1),np.sign(hw[idx,1]-1)*2*(xy@dxy))
                    for k in (0,1):
                        u=V[idx,:,k];v=A[idx]@u;dx=Z[1]*(u[0]/m)+Z[2]*(u[1]/d);de=2*v@dx
                        add('strain',abs(e[idx,k]-1),np.sign(e[idx,k]-1)*de)
                        if not k:
                            lo=np.sqrt(max(1.e-20,e[idx,k]))
                            add('small_stretch',1/lo,-de/(2*lo**3))
    cache={}
    def column(mark):
        if mark['piece']!=1:return np.zeros((6,3,n))
        t,p=mark['material_time'],mark['material_phi'];key=(t,p)
        if key not in cache:cache[key]=port.shape_jac([t],[p],a,values)[:,0,0]
        return cache[key]
    for row in observations:
        phase=row['phase'];c,s=np.cos(phase),np.sin(phase)
        R=np.array([[c,-s,0.],[s,c,0.],[0.,0.,1.]])
        for mark in row['curvatures']:
            if mark['piece']==1:principal(np.array(mark['raw_six']),column(mark))
        for rec in row['ordered_balls']:
            i,j=rec['source'],rec['target'];sg=rec['sign'];ratio=rec['ratio'];d=np.asarray(j['xyz'])-i['xyz'];sq=d@d
            if sq<=0:raise ArithmeticError('coincident distinct marks '+str([i['native_address'],j['native_address']]))
            u=np.array(i['normal']);A=column(i);dd=R@(column(j)[0]-A[0]);dn=np.zeros_like(dd)
            if i['piece']==1:
                T,V=np.array(i['raw_six'])[1:3];W=np.cross(T,V);ar=np.linalg.norm(W);N=W/ar
                dw=np.cross(A[1].T,V)+np.cross(T,A[2].T)
                dn=np.sign(u@(R@N))*R@((dw-(dw@N)[:,None]*N)/ar).T
            add('ball',ratio,(2*sg*tau*(d@dn+u@dd)-2*ratio*(d@dd))/sq)
    scales={k:max([1.]+[b for b,d in terms]) for k,terms in cuts.items()}
    return {k:[(b/scales[k],d/scales[k]) for b,d in terms] for k,terms in cuts.items()},scales,summary
