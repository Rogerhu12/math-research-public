"""Direction selection from actual signed mean-coordinate shape derivatives and both material alignments."""
import numpy as np
from scipy.optimize import linprog
from r940b_true_phase_material_correspondence_and_rolling_on_the_B11_sphere import spectra
from r940_material_labeled_rigid_alignment_for_closed_shell_positions import registration
from r940_three_gram_components_and_true_all_phase_reach_on_the_large_rounded_shell import measured


def stretch(y,z,g,norm):
    E,K,V,L,n=spectra(y,g);T=y[:,1:3];dT=z[:,1:3]
    I=T@T.swapaxes(1,2);B=L@T;J=np.einsum('nij,njdk->nidk',L,dT)
    _,U=np.linalg.eigh(B@B.swapaxes(1,2))
    metric=[];curv=[]
    for k in (0,1):
        v=U[:,:,k];a=np.einsum('ni,nid->nd',v,B);b=np.einsum('ni,nidk->ndk',v,J)
        metric.append(2*np.einsum('nd,ndk->nk',a,b))
        u=V[:,:,k];w=np.column_stack((u[:,0]**2,2*u[:,0]*u[:,1],u[:,1]**2))
        rawH=np.einsum('ni,nid->nd',w,y[:,3:]);gamma=np.linalg.solve(I,np.einsum('nid,nd->ni',T,rawH)[...,None])[...,0]
        cov=np.einsum('ni,nidk->ndk',w,z[:,3:])-np.einsum('ni,nidk->ndk',gamma,dT)
        tx=np.einsum('ni,nid->nd',u,T);txp=np.einsum('ni,nidk->ndk',u,dT)
        curv.append(norm*(np.einsum('nd,ndk->nk',n,cov)-2*K[:,k,None]*np.einsum('nd,ndk->nk',tx,txp)))
    return E,norm*K,np.stack(metric,1),np.stack(curv,1),n


@measured('B11_combined_mean_field_Gauss_both_O3_spatial_principal_curvature_and_true_old_pair_rows')
def constraints(state,actual,atlas,maps,ids,D,carried,reg_pairs):
    G=state.G;M=state.c.shape[1];tau=.1*D;rows=[];rhs=[];kind=[]
    def add(j,g,A,h):
        aa=np.atleast_2d(A);rows.append(np.hstack([s*aa for s in state.time_weights(j)]))
        hh=np.atleast_1d(h);rhs.append(np.broadcast_to(hh,(len(aa),)));kind.extend([g]*len(aa))
    kept=np.asarray(ids,dtype=int);ref=atlas.Y[kept,0];cindex={int(v):k for k,v in enumerate(kept)}
    report=[]
    for j in range(1,len(state.c)):
        y,z=state.physical_columns(actual,atlas,maps,j,kept)
        e,k,dm,dk,n=stretch(y,z,atlas.h[kept],tau)
        for a in (0,1):
            for sign in (-1,1):
                ix=np.argsort(sign*e[:,a])[-36:];add(j,0,sign*dm[ix,a],-sign*e[ix,a])
                ix=np.argsort(sign*k[:,a])[-25:];add(j,1,sign*dk[ix,a],.999-sign*k[ix,a])
        contacts=[]
        if carried:
            jj=np.unique([v for _,i,l,_ in carried for v in (i,l)])
            if not all(int(v) in cindex for v in jj):raise ValueError('missing original physical contact endpoints')
            raw=atlas.Y[jj]+atlas.delta(state.nodal[j])[jj]
            zz=np.stack([np.einsum('nm,mdk->ndk',s[jj],state.cols[j],optimize=True) for s in atlas.B],axis=1)
            h,_,_,_,rn=spectra(raw,atlas.h[jj]);rn*=atlas.g.orientation[atlas.ids[jj],None]
            lu={int(v):p for p,v in enumerate(jj)}
            for br,i,k0,sgn in carried:
                ii,kk=lu[int(i)],lu[int(k0)];d=raw[kk,0]-raw[ii,0];den=d@d
                if den<1e-16:continue
                T=raw[ii,1:3];v=np.linalg.solve(T@T.T,T@d)
                dn=-np.einsum('a,d,adk->k',v,rn[ii],zz[ii,1:3])
                row=(2*sgn*tau*rn[ii]-2*d)@(zz[kk,0]-zz[ii,0])+2*sgn*tau*dn
                defect=2*sgn*tau*(rn[ii]@d)-den
                add(j,2,row/max(.0001,den),-defect/max(.0001,den));contacts.append(float(defect))
        for br,i0,k1,sgn in reg_pairs:
            i=cindex[int(i0)];l=cindex[int(k1)]
            diff=y[l,0]-y[i,0];den=diff@diff
            if den<1.e-16:continue
            orient=atlas.g.orientation[atlas.ids[kept[i]]]
            nr=n[i]*orient;T=y[i,1:3]
            v=np.linalg.solve(T@T.T,T@diff)
            dn=-np.einsum('a,d,adk->k',v,nr,z[i,1:3])
            defect=2*sgn*tau*(nr@diff)-den
            row=(2*sgn*tau*nr-2*diff)@(z[l,0]-z[i,0])+2*sgn*tau*dn
            add(j,2,row/max(.0001,den),-defect/max(.0001,den));contacts.append(float(defect))
        R,JR,_,_=G.mean.residual(state.c[j]);rr=np.argsort(abs(R))[-40:]
        for sig in (-1,1):add(j,3,sig*JR[rr]*D**2,abs(R[rr])*D**2+.002-sig*R[rr]*D**2)
        rg=registration(ref,y[:,0],14)
        if j>=len(state.c)-2:
            # F0 and its metric are fixed. Both actual O(3) components participate.
            for c in rg['components']:
                kk=c['indices'];w=c['weights'];err=y[kk,0]-ref[kk]@c['rotation'].T-c['translation']
                a=np.sqrt(max(0,c['lower_squared']))
                if a>1e-12:add(j,4,-np.einsum('n,nd,ndk->k',w,err,z[kk,0])/(a*D),a/D-.3)
        report.append(dict(node=j,finite_metric=float(abs(e).max()),finite_curvature=float(abs(k).max()),contacts=contacts,
                           material_lower=rg['lower'],Gauss_peak=float(np.max(abs(R)))))
    return np.vstack(rows),np.concatenate(rhs),np.asarray(kind),report


@measured('B11_solve_joint_original_and_latest_material_extrema_with_both_actual_ordered_contact_systems')
def select(data):
    J=np.vstack([q[0] for q in data]);v=np.concatenate([q[1] for q in data]);kind=np.concatenate([q[2] for q in data])
    M=J.shape[1]//2
    scales=np.linalg.norm(J,axis=0)/np.sqrt(len(J));scales=np.maximum(scales,.002)
    A=np.column_stack((J/scales,-np.eye(5)[kind]));solutions=[]
    for trust,weights in ((.015,(2,10,4,.5,4)),(.045,(2,12,5,.3,6)),(.12,(2,9,4,.3,8)),(.20,(1.,8,8,.5,12))):
        sol=linprog(np.r_[np.zeros(2*M),weights],A_ub=A,b_ub=v,bounds=[(-trust,trust)]*(2*M)+[(0,None)]*5,method='highs')
        if sol.success:solutions.append((sol.x[:2*M]/scales,dict(trust=trust,slacks=sol.x[-5:],weights=weights)))
    return solutions
