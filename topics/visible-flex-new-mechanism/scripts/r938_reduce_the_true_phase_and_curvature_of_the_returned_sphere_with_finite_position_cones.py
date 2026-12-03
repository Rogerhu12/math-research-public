"""Simultaneous finite-position curvature, ordered phase and shared metric constraints.

Each prospective step uses the old Levi-Civita connection. The spatial chart
remains the one that defines the returned eight-step map, so all six physical
jets are affine in its total coefficients. The old optimization is not replayed.
"""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog

import r938_fit_a_signed_affine_ellipsoid_position_with_full_ordered_matrix_separation as aff

donor,old,hard,cap,prev,native=aff.donor,aff.old,aff.hard,aff.cap,aff.prev,aff.native
mother=aff.mother
DOT,NORM,A,T=aff.DOT,aff.NORM,aff.A,aff.T
AXIS=np.array([1.,1.,.23])


def doubled_direction(w):
    angle=.5*np.arctan2(w[...,1],w[...,0])
    return np.stack((np.cos(angle),np.sin(angle)),axis=-1)


def curvature_direction(W,M):
    """Maximize ||W(v,v)|| subject to v.M.v=1 by a 2D secular equation.

    W has the three ambient-valued entries tt,tu,uu in that order. In the
    hard case choose the positive component along a top eigenvector. The
    unit vector is evaluated again in the original pencil before making a cut.
    """
    C=aff.white(M)
    a,b,c=C[...,0,0,None],C[...,1,0,None],C[...,1,1,None]
    u=a*a*W[...,0,:]
    v=a*(b*W[...,0,:]+c*W[...,1,:])
    w=b*b*W[...,0,:]+2*b*c*W[...,1,:]+c*c*W[...,2,:]
    origin=(u+w)/2
    mat=np.stack(((u-w)/2,v),axis=-1)
    S=mat.swapaxes(-1,-2)@mat
    g=(mat.swapaxes(-1,-2)@origin[...,None])[...,0]
    ev,Q=np.linalg.eigh(S);g=(Q.swapaxes(-1,-2)@g[...,None])[...,0]
    gap=np.maximum(0.,ev[...,1]-ev[...,0]);gn=NORM(g)
    low=np.divide(g[...,0],gap,out=np.zeros_like(gap),where=gap>0)
    hard_case=(g[...,1]==0)&((gn==0)|((gap>0)&(abs(low)<=1)))
    lo=np.zeros_like(gap);hi=gn.copy()
    for _ in range(47):
        mid=(lo+hi)/2
        d=np.maximum(mid,np.finfo(float).tiny)
        z1=g[...,0]/np.maximum(gap+d,np.finfo(float).tiny)
        z2=g[...,1]/d
        above=np.hypot(z1,z2)>1
        lo=np.where(above,mid,lo);hi=np.where(above,hi,mid)
    d=np.maximum(hi,np.finfo(float).tiny)
    z=np.stack((g[...,0]/(gap+d),g[...,1]/d),axis=-1)
    hardlo=np.clip(low,-1.,1.)
    z=np.where(hard_case[...,None],
               np.stack((hardlo,np.sqrt(np.maximum(0.,1-hardlo**2))),axis=-1),z)
    z/=np.maximum(NORM(z)[...,None],np.finfo(float).tiny)
    z=(Q@z[...,None])[...,0]
    y=doubled_direction(z)
    ray=(C.swapaxes(-1,-2)@y[...,None])[...,0]
    # An independent upper bound uses the dual secular majorant at s>lambda_max.
    # Subtracting lambda_max before bisection avoids loss at equal eigenvalues.
    d=np.maximum(hi,1e-14*np.maximum(1.,ev[...,1]))
    upper2=DOT(origin,origin)+ev[...,1]+d+g[...,0]**2/(gap+d)+g[...,1]**2/d
    return ray,np.sqrt(np.maximum(upper2,0.))


def grid_jets(j,p):
    p=p[:,None,None]
    first=np.stack((j[1],j[2]/p),axis=-2)
    second=np.stack((j[3],j[4]/p,j[5]/p**2),axis=-2)
    return first,second


def gram(J):
    return J@J.swapaxes(-1,-2)


def forms_at(M,v):
    return np.einsum('...i,...ij,...j->...',v,M,v)


def square_vector(W,v):
    return (v[...,0,None]**2*W[...,0,:]+2*v[...,0,None]*v[...,1,None]*W[...,1,:]
            +v[...,1,None]**2*W[...,2,:])


def cov_g(p,v,w):
    C=np.zeros((6,3));C[1]=2*v[0]*w;C[2]=2*v[1]*w/p
    return C


class Finite:
    def __init__(self,f,c,r,norm,off,settings):
        self.f,self.r,self.norm,self.off=f,r,norm,off
        f.radius=r
        self.j,self.pt=f.six(c)
        self.P=prev.jmetric(f.d,self.j);self.G=old.matrix_entries(self.P['g'])
        self.N=self.P['N'];self.J,second=grid_jets(self.j,f.d['p'])
        # These are projections of the coordinate second jets with factors
        # 1,1/p,1/p^2 into the scaled true tangent basis (Xt,Xu/p). No
        # derivative of 1/p is needed when subtracting their tangential part.
        self.conn=np.linalg.solve(self.G,self.J@second.swapaxes(-1,-2)).swapaxes(-1,-2)
        self.W=second-self.conn@self.J
        opt=cap.optimum(self.P['g']);self.H=np.stack((opt['a'],opt['b']),-1)
        self.flow=DOT(self.N,(self.j[0]-r*self.N)*AXIS)
        self.floor=float(settings['flow_floor'])
        self.tau=np.minimum(settings['tangent_limit'],
            np.maximum(0.,self.flow-self.floor)/(2*(NORM((self.j[0]-2*r*self.N)*AXIS)+r+1)))
        if self.tau.min()<=0:raise ValueError('no positive supported tangent room at the anchor')
        self.gamma=self.tau*np.sqrt(2/(1+np.sqrt(1-self.tau**2)))
        self.pttau=float(settings['tangent_limit'])
        self.e,self.ph,self.k=norm[0],norm[1],(1+norm[2])/r
        self.curv_unit=norm[2]/r
        we=self.P['eig']
        err=float(np.max(abs(self.W-self.P['h'][...,None]*self.N[...,None,:])))
        # Independent actual II in the (t,u/p) coordinate pair.
        if err>2e-8*max(1,float(np.max(abs(we)))):raise FloatingPointError('inconsistent connection and physical second form')
        self.connection_error=err

    def separate(self,dc,clock,s,count,jet_trust):
        f=self.f;p=f.d['p'];N=self.N;G=self.G;J=self.J
        dj,dp=f.six(dc);dj-=f.base;dp-=f.pole
        D,Z=grid_jets(dj,p);J1=J+D;X=self.j[0]+dj[0]
        G1=gram(J1);mix=J@D.swapaxes(-1,-2);L=G+mix+mix.swapaxes(-1,-2)
        W=self.W+Z-self.conn@D
        H0=np.zeros_like(G);H0[...,0,0]=self.H[:,None,0];H0[...,1,1]=self.H[:,None,1]
        hc=clock.reshape(-1,2);H=H0.copy()
        H[...,0,0]*=(1+hc[:,None,0]);H[...,1,1]*=(1+hc[:,None,1])
        ids=lambda i:[int(self.off[i]),int(self.off[i])+1]
        for sg in (1,-1):
            mult=1+sg*self.e;weight=1.12*self.e
            K=G1-mult*H if sg==1 else mult*H-L
            e,V=aff.eigend(K,H0);viol=e[...,1]/weight-s
            for i,k in aff.picks(viol,count):
                v=V[i,k,:,1];w=v@(J1 if sg==1 else J)[i,k]
                grad=sg*f.row(i,k,cov_g(p[i],v,w));h=-sg*mult*self.H[i]*v**2
                value=v@K[i,k]@v;inter=value-grad@dc-h@hc[i]
                yield float(viol[i,k]),(inter,grad,ids(i),h,weight,'metric')
        # The scale in each denominator is independent of numerator angle.
        wp=self.ph*(1+2*self.tau)
        pen=(1+self.ph)*L+(s*wp)[...,None,None]*G
        pairs,partners=aff.high_pair(G,G1,pen)
        viol=pairs/wp
        for i,k in aff.picks(viol,count):
            b=int(partners[i,k]);_,V=aff.eigend(G1[i,b]-pen[i,k],G[i,k]);v=V[:,-1]
            grad=f.row(i,b,cov_g(p[i],v,v@J1[i,b]))-(1+self.ph)*f.row(i,k,cov_g(p[i],v,v@J[i,k]))
            value=v@(G1[i,b]-(1+self.ph)*L[i,k])@v
            yield float(viol[i,k]),(value-grad@dc,grad,[],[],wp[i,k],'phase')
        wk=self.curv_unit*(1+2*self.tau)
        M=self.k*L+(s*wk)[...,None,None]*G
        emin,V=aff.eigend(M,G);lam=emin[...,0]
        if np.any(lam<=.02):
            # Affine positive-definiteness separator; also pick a genuine
            # direction below using an auxiliary positive whitening metric.
            bad=(.02-lam)/wk
            for i,k in aff.picks(bad,count):
                if bad[i,k]<=0:break
                v=V[i,k,:,0];grad=-self.k*f.row(i,k,cov_g(p[i],v,v@J[i,k]))
                val=.02-self.k*(v@L[i,k]@v)
                yield float(bad[i,k]),(val-grad@dc,grad,[],[],wk[i,k],'tangent metric')
        shift=np.maximum(0.,.03-lam)
        Mpos=M+shift[...,None,None]*G
        v,upper=curvature_direction(W,Mpos)
        v/=np.sqrt(forms_at(G,v))[...,None]
        Wv=square_vector(W,v);mag=NORM(Wv)
        viol=(mag-self.k*forms_at(L,v))/wk-s
        # The maximizing ratio need not maximize the additive violation
        # normalized by old G. Bound the latter on the ENTIRE unit circle:
        # |W|-M <= (upper-1) Mpos + shift G. Choose the appropriate
        # extremal eigenvalue according to the sign of upper-1.
        scale=np.where(upper>=1,emin[...,1]+shift,lam+shift)
        excess_upper=((upper-1)*scale+shift)/wk
        self.secular_violation_upper=float(excess_upper.max())
        for i,k in aff.picks(excess_upper,count):
            ray=v[i,k];n=Wv[i,k]/max(mag[i,k],np.finfo(float).tiny)
            coeff=np.array([ray[0]**2,2*ray[0]*ray[1],ray[1]**2])
            conn=coeff@self.conn[i,k]
            cv=np.zeros((6,3));cv[1]=-conn[0]*n;cv[2]=-conn[1]*n/p[i]
            cv[3]=coeff[0]*n;cv[4]=coeff[1]*n/p[i];cv[5]=coeff[2]*n/p[i]**2
            cv-=self.k*cov_g(p[i],ray,ray@J[i,k]);grad=f.row(i,k,cv)
            val=mag[i,k]-self.k*(ray@L[i,k]@ray)
            yield float(viol[i,k]),(val-grad@dc,grad,[],[],wk[i,k],'curvature')
        # The dual upper and the attained ray diagnose the actual angular
        # separation, including a repeated/effectively repeated eigenvalue.
        ratio=mag/forms_at(Mpos,v)
        self.secular_error=float(np.max(upper-ratio))
        self.min_augmented_metric=float(lam.min())
        eig,V=aff.eigend(gram(D),G);rate=np.sqrt(np.maximum(eig[...,1],0.));tau=self.tau
        viol=rate/tau-1
        for i,k in aff.picks(viol,count):
            if rate[i,k]==0:continue
            v=V[i,k,:,1];w=(v@D[i,k])/rate[i,k]
            grad=.5*f.row(i,k,cov_g(p[i],v,w))
            yield float(viol[i,k]),(-tau[i,k],grad,[],[],0.,'tangent trust')
        y=(X-2*self.r*N)*AXIS;mag=NORM(y)
        gap=self.floor+self.gamma*mag+self.r*self.gamma**2-DOT(N,(X-self.r*N)*AXIS)
        for i,k in aff.picks(gap,count):
            cv=np.zeros((6,3));cv[0]=AXIS*(self.gamma[i,k]*y[i,k]/max(mag[i,k],1e-100)-N[i,k])
            grad=f.row(i,k,cv)
            yield float(gap[i,k]/.05),(gap[i,k]-grad@dc,grad,[],[],0.,'flow cone')
        if np.any(dc):
            for code,z in enumerate(aff.trust_fields(f,dj)):
                bound=jet_trust[code];mag=np.max(abs(z),axis=-1)/bound-1.
                for i,k in aff.picks(mag,count)[:12]:
                    ax=int(np.argmax(abs(z[i,k])));sg=1 if z[i,k,ax]>=0 else -1
                    yield float(mag[i,k]),(-bound,f.row(i,k,aff.trust_cov(f,i,code,ax,sg)),[],[],0.,'jet trust')
        yield from self.polar(dc,dp,s)

    def polar(self,dc,dp,s):
        # At the Cartesian pole the mirror axes diagonalize both true tensors.
        # The desired common metric is isotropic there; eliminate its scalar.
        f=self.f;v=np.array([self.pt[1,0,0,0],self.pt[2,0,0,1]])
        dv=np.array([dp[1,0,0,0],dp[2,0,0,1]]);tau=self.pttau
        if np.any(v==0):raise ArithmeticError('singular base Cartesian pole')
        lin=v*v+2*v*dv;end=(v+dv)**2
        b=self.pt[[3,5],0,0,2];db=dp[[3,5],0,0,2]
        def row(der,axis,value):
            cv=np.zeros((6,3));cv[der,axis]=value
            return f.polar_row(cv)
        for i in range(2):
            other=1-i;h=row(1+i,i,2*v[i]);h1=row(1+i,i,2*(v[i]+dv[i]))
            h2=row(1+other,other,2*v[other])
            weight=self.ph*(1+2*tau)*v[other]**2
            val=end[i]-(1+self.ph)*lin[other];g=h1-(1+self.ph)*h2
            yield float(val/weight-s),(val-g@dc,g,[],[],weight,'polar phase')
            weight=self.e*(1+tau)**2*np.sum(v**2)
            val=(1-self.e)*end[i]-(1+self.e)*lin[other]
            g=(1-self.e)*h1-(1+self.e)*h2
            yield float(val/weight-s),(val-g@dc,g,[],[],weight,'polar metric')
            for sg in (-1,1):
                weight=self.curv_unit*(1+2*tau)*v[i]**2
                val=sg*(b[i]+db[i])-self.k*lin[i];g=row(3+2*i,2,sg)-self.k*h
                yield float(val/weight-s),(val-g@dc,g,[],[],weight,'polar curvature')
            for sg in (-1,1):
                g=row(1+i,i,sg);val=sg*dv[i]-tau*abs(v[i])
                yield float(val/abs(v[i])),(-tau*abs(v[i]),g,[],[],0.,'polar tangent trust')
        val=self.floor-.23*(self.pt[0,0,0,2]+dp[0,0,0,2]-self.r)
        g=row(0,2,-.23)
        yield float(val/.05),(val-g@dc,g,[],[],0.,'polar flow')


def solve_rows(rows,ne,nc,c,op,net):
    # s is minus a shared decrease fraction, so every dimensional row uses
    # its own baseline excess and any feasible s < 0 improves all three.
    total=2*ne+nc+1;rr=[];cc=[];vv=[];rhs=[]
    for i,(value,g,ids,vals,w,_) in enumerate(rows):
        idx=np.flatnonzero(g);rr.extend([i]*(len(idx)+len(ids)+int(w>0)))
        cc.extend(idx);vv.extend(g[idx]);cc.extend(ids);vv.extend(vals)
        if w>0:cc.append(total-1);vv.append(-w)
        rhs.append(-value)
    cut=sparse.coo_matrix((vv,(rr,cc)),shape=(len(rows),total)).tocsr()
    eye=sparse.eye(ne,format='csr');no=sparse.csr_matrix((ne,nc));z=sparse.csr_matrix((ne,1))
    P=sparse.hstack((eye,no,-eye,z));Q=sparse.hstack((-eye,no,-eye,z))
    netM,netB=net;pad=sparse.csr_matrix((len(netB),total-ne))
    M=sparse.hstack((netM,pad),format='csr')
    B=op['coefficient_bound'];step=op['step_coefficient_bound']
    lb=np.r_[np.maximum(-B-c,-step),np.full(nc,-.12),np.zeros(ne),-1.]
    ub=np.r_[np.minimum(B-c,step),np.full(nc,.12),np.full(ne,step),1e-7]
    if np.any(lb>ub):raise ValueError('returned coefficient outside fixed chart limits')
    obj=np.r_[np.zeros(ne+nc),np.full(ne,op['l1']/ne),1.]
    LP=linprog(obj,A_ub=sparse.vstack((cut,P,Q,M,-M),format='csr'),
        b_ub=np.r_[rhs,np.zeros(2*ne),netB,netB],bounds=np.column_stack((lb,ub)),method='highs',
        options={'time_limit':op['lp_seconds']})
    meta=dict(status=int(LP.status),success=bool(LP.success),message=LP.message,
              rows=len(rows),nonzeros=int(cut.nnz))
    if LP.success:meta.update(reward_predicted=float(-LP.x[-1]),l1=float(np.sum(abs(LP.x[:ne]))))
    return LP.x if LP.success else None,meta


def separate_all(models,dc,hc,s,op,first=False):
    rows=[];worst={};tops={};secular=0.;small=np.inf
    for m in models:
        it=m.separate(dc,hc[m.clock_ids],s,op['peak_count'],op['jet_trust'])
        for gap,row in it:
            kind=row[-1];worst[kind]=max(worst.get(kind,-np.inf),gap)
            # Keep the most limiting rows of each physical family for every
            # layout, including the near-boundary tangent rays at zero.
            if gap>op['separation_tolerance'] or (first and gap>-.5):rows.append(row)
            if kind not in tops or gap>tops[kind][0]:tops[kind]=(gap,row)
        worst['curvature']=max(worst.get('curvature',-np.inf),m.secular_violation_upper)
        secular=max(secular,m.secular_error);small=min(small,m.min_augmented_metric)
    if first:
        for _,row in tops.values():rows.append(row)
    soft=max((v for key,v in worst.items() if any(a in key for a in ('metric','curvature','phase'))))
    hard=max((v for key,v in worst.items() if not any(a in key for a in ('metric','curvature','phase'))),default=-1.)
    return rows,dict(by_kind=worst,worst_soft=float(soft),worst_hard=float(hard),
        exchange_reward_score=float(-s-soft),largest_secular_upper_minus_ray=secular,
        minimum_curvature_whitening=small,selected=len(rows))


def exchange(models,c,coords,op,net,checkpoint):
    ne=len(c);nc=2*len(coords);dc=np.zeros(ne);hc=np.zeros(nc);s=0.
    acc=[];report=[];candidates=[];last_cut={}
    for it in range(op['rounds']+1):
        new,reading=separate_all(models,dc,hc,s,op,first=(it==0))
        reading.update(index=it,requested_reward=-s)
        if it:
            # Preserve every solved proposal before possible LP failure.
            candidates.append((dc.copy(),hc.copy(),s,reading))
        report.append(reading)
        checkpoint(report,candidates)
        if it and max(reading['worst_soft'],reading['worst_hard'])<=op['separation_tolerance']:break
        if it==op['rounds']:break
        for row in new:
            value,g,ids,h,w,kind=row
            tag=(kind,float(value),float(w),tuple(ids),tuple(h),g.tobytes())
            if tag not in last_cut:
                last_cut[tag]=True;acc.append(row)
        sol,info=solve_rows(acc,ne,nc,c,op,net);reading['lp']=info
        if sol is None:break
        dc=sol[:ne];hc=sol[ne:ne+nc];s=float(sol[-1])
        if max(abs(dc))<1e-11:break
    return candidates,report

def envelope_pair(dense,Ls,Gs):
    # All original grids have nested angles. Compare separate evaluations at
    # equal physical tags before using the largest grid's all-pair relation.
    # G_other <= a G_dense and L_other >= b L_dense imply cross ratio <=
    # (a/b) max G_dense(v)/L_dense(u), including both evaluation orders.
    a=1.;b=1.;dL,dG=Ls[dense],Gs[dense];n=len(dL)
    for j,(L,G) in enumerate(zip(Ls,Gs,strict=True)):
        if j==dense:continue
        if n%len(L):raise ArithmeticError('non-nested angular labels at shared station')
        ix=slice(None,None,n//len(L))
        a=max(a,float(aff.eigend(G,dG[ix])[0][...,1].max()))
        b=min(b,float(aff.eigend(L,dL[ix])[0][...,0].min()))
    return a/b


def cone_measure(models,dc,hc,pre):
    result=[];packs=[]
    for m in models:
        f=m.f;tau=m.tau;r=m.r
        jd,pd=f.six(dc);jd-=f.base;pd-=f.pole
        D,Z=grid_jets(jd,f.d['p']);Dy=gram(D);Y=m.J+D;G1=gram(Y)
        M=m.J@D.swapaxes(-1,-2);L=m.G+M+M.swapaxes(-1,-2)
        if np.min(np.linalg.eigvalsh(L)[...,0])<=0:raise ArithmeticError('indefinite lower metric in proposal')
        hc0=hc[m.clock_ids].reshape(-1,2)
        H=np.zeros_like(G1)
        H[...,0,0]=m.H[:,None,0]*(1+hc0[:,None,0]);H[...,1,1]=m.H[:,None,1]*(1+hc0[:,None,1])
        lo=aff.eigend(L,H)[0][...,0];hi=aff.eigend(G1,H)[0][...,1]
        _,ub=curvature_direction(m.W+Z-m.conn@D,L)
        ph,_=aff.high_pair(L,G1,np.zeros_like(G1))
        rate=np.sqrt(np.maximum(aff.eigend(Dy,m.G)[0][...,1],0.))
        x=m.j[0]+jd[0]
        support=DOT(m.N,(x-r*m.N)*AXIS)-m.gamma*NORM((x-2*r*m.N)*AXIS)-r*m.gamma**2
        v=np.array([m.pt[1,0,0,0],m.pt[2,0,0,1]])
        dv=np.array([pd[1,0,0,0],pd[2,0,0,1]])
        l=v*v+2*v*dv;e=(v+dv)**2
        if min(l)<=0:raise ArithmeticError('indefinite lower metric at the pole')
        polar_common=(max(e)-min(l))/(max(e)+min(l))
        ratios=abs(m.pt[[3,5],0,0,2]+pd[[3,5],0,0,2])/l
        worst=np.unravel_index(ub.argmax(),ub.shape)
        result.append(dict(common=max(float(1-lo.min()),float(hi.max()-1),polar_common,pre['measured_metric']),
            phase=max(float(ph.max()-1),max(e)/min(l)-1,pre['prefix_phase_upper']),
            k=max(float(ub.max()),float(ratios.max()),pre['sampled_k']),
            tau_ratio=max(float((rate/tau).max()),float(max(abs(dv/v)))/m.pttau),
            support_lower=min(float(support.min()),pre['fmin'],.23*(m.pt[0,0,0,2]+pd[0,0,0,2]-r)),
            k_witness=[float(f.t[worst[0]]),float(f.u[worst[1]])]))
        packs.append((f.t,L,G1,ph.max(axis=1)))
    joint=0.;inflation=1.;groups={}
    for j,(tt,*_) in enumerate(packs):
        for i,t in enumerate(tt):groups.setdefault(float(t),[]).append((j,i))
    for tags in groups.values():
        if len(tags)==1:continue
        Ls=[packs[j][1][i] for j,i in tags];Gs=[packs[j][2][i] for j,i in tags]
        den=int(np.argmax([len(a) for a in Ls]));rat=envelope_pair(den,Ls,Gs)
        j,i=tags[den];joint=max(joint,rat*packs[j][3][i]-1);inflation=max(inflation,rat)
    return dict(common=max(v['common'] for v in result),phase=max(joint,*[v['phase'] for v in result]),
        k=max(v['k'] for v in result),support_lower=min(v['support_lower'] for v in result),
        tau_ratio=max(v['tau_ratio'] for v in result),shared_phase_factor=inflation,layouts=result)


def share(models,coords,ne):
    groups={}
    for m in models:
        ii=np.searchsorted(coords,m.f.t)
        if not np.array_equal(coords[ii],m.f.t):raise ArithmeticError('missing true shared latitude')
        m.off=ne+2*ii;m.clock_ids=np.stack((2*ii,2*ii+1),axis=-1).ravel()
        for i,t in enumerate(m.f.t):groups.setdefault(float(t),[]).append((m,i))
    for group in groups.values():
        if len(group)>1:
            g=np.concatenate([m.P['g'][i] for m,i in group])
            opt=cap.optimum(g[None])
            for m,i in group:m.H[i]=[opt['a'][0],opt['b'][0]]
    return sum(len(v)>1 for v in groups.values())


def point_values(fs,c,r,pre):
    series=[];read=[];pencils=[]
    for f in fs:
        v,aux=donor.readings(f,c,r,pre);read.append(v)
        series.append((f.t,aux[0]['g'],aux[1]['a'],aux[1]['b'],aux[1]['error']))
        pencils.append((old.matrix_entries(aux[0]['g']),aux[2].max(axis=1)))
    joint,clock=aff.joint_clocks(series,read)
    groups={}
    for j,f in enumerate(fs):
        for i,t in enumerate(f.t):groups.setdefault(float(t),[]).append((j,i))
    phase=max(x['phase'] for x in read);maxratio=1.
    for tags in groups.values():
        if len(tags)==1:continue
        gg=[pencils[j][0][i] for j,i in tags];dense=int(np.argmax([len(G) for G in gg]))
        scale=envelope_pair(dense,gg,gg);j,i=tags[dense]
        phase=max(phase,scale*(1+pencils[j][1][i])-1);maxratio=max(maxratio,scale)
    joint.update(ordered_phase_upper_over_all_shared_angles=float(phase),
                 largest_cross_layout_multiplier=maxratio)
    return read,np.array([joint['common'],phase,max(x['focal'] for x in read)-1]),joint,clock
def run(args,cfg,out,doc,save):
    pre,src,early=prev.read_inputs(args,cfg)
    hold=cfg['convex'];oldfit=json.loads(old.checked(args.convex,hold['summary']).read_bytes())
    if (oldfit['status']!='complete' or oldfit['accepted']!=3 or oldfit['state']!=hold['state'] or
        [v['file'] for v in oldfit['held']]!=hold['maps'] or oldfit['source']!=cfg['returned']['state']):
        raise ValueError('Different accepted complete convex sphere')
    with np.load(old.checked(args.convex,hold['state']),allow_pickle=False) as z:
        weights=z['coefficients'].copy();r=float(z['radius']);L=float(z['L'])
        if (str(z['source'])!=cfg['returned']['state']['sha256'] or str(z['physical_plans'])!=cfg['returned']['plans']['sha256']
            or not np.array_equal(z['radial_breaks'],cfg['blend']['radial_breaks'])
            or not np.array_equal(z['angle_breaks'],cfg['blend']['angle_breaks'])
            or float(z['multiplier'])!=cfg['blend']['paid_multiplier']
            or float(z['spatial_amplitude'])!=cfg['blend']['spatial_amplitude']
            or float(z['donor_eta'])!=cfg['blend']['donor_eta'] or r!=.306
            or L!=float(np.nextafter(5*r,0.))):raise ValueError('Changed convex-position geometry')
    with np.load(old.checked(args.paid,cfg['returned']['plans']),allow_pickle=False) as z:plans=z['native_coefficients'].copy()
    with np.load(old.checked(args.returned,cfg['returned']['state']),allow_pickle=False) as z:
        steps=z['increments'].copy();etas=z['etas'].copy();four=z['old_four'].copy();oldr=float(z['original_radius'])
    with np.load(old.checked(args.hard,cfg['hard']['state']),allow_pickle=False) as z:radial=z['coefficients'].copy()
    with np.load(old.checked(args.cuts,cfg['cuts']['state']),allow_pickle=False) as z:ctrl=z['coefficients'].copy()
    room=oldfit['final_room']
    if room!=native.cap_room(oldr,r,[*etas,cfg['blend']['donor_eta']]):raise ValueError('changed global room')
    parent=cap.Canonical(src[-1],pre,early['held'][-1]['pole_cartesian_stretches'],early['held'][-1]['pole_shape'])
    context=(parent,ctrl,radial,oldr,four,steps,etas,plans,L,weights,cfg['blend'])
    PP=old.physical(pre,pre['j'],protected=True)
    flow=mother.Axial(np.array([0.,2.]),np.array([0.,.46]))
    pre['fmin']=float(native.test_flow(PP['X'],PP['N'],r,flow).min())
    pre['D_lower']=2*float(NORM(pre['j'][0]).max())
    pre['sigma_min']=float(DOT(PP['X'],PP['N']).min())
    pre['prefix_phase_upper']=2*7.712e-7/(1-7.712e-7)
    data=[hard.read_map(args.convex,m) for m in hold['maps']]

    opt=cfg['affine'];op=cfg['cone'];paid=cfg['signed']
    receipt=json.loads(old.checked(args.signed,paid['summary']).read_bytes())
    if (receipt['status']!='complete' or receipt['accepted']!=8 or receipt['state']!=paid['state']
        or [v['file'] for v in receipt['held']]!=paid['maps'] or receipt['source']!=hold['state']):
        raise ValueError('wrong eight-step position')
    with np.load(old.checked(args.signed,paid['state']),allow_pickle=False) as z:
        c=z['coefficients'].copy()
        if (str(z['parent'])!=hold['state']['sha256'] or float(z['radius'])!=r or float(z['L'])!=L
            or not np.array_equal(z['radial_breaks'],opt['radial_breaks'])
            or not np.array_equal(z['angle_breaks'],opt['angle_breaks'])
            or str(z['global_room_exact'])!=receipt['room']['D_upper_exact']):
            raise ValueError('changed physical affine definition')
    if aff.true_room(room,L,c)!=receipt['room']:raise ValueError('global radius mismatch')
    fs=[];checks=[]
    for i,(d,identity) in enumerate(zip(data,paid['maps'],strict=True)):
        d['vp']=np.gradient(d['p'],d['t'],edge_order=2)
        f=aff.Affine(d,donor.pole_chart(d),L,opt);fs.append(f)
        j,pt=f.six(c);q=donor.read_pole(pt)
        with np.load(old.checked(args.signed,identity),allow_pickle=False) as z:
            if not (np.array_equal(d['t'],z['t']) and np.array_equal(d['u'],z['u']) and
                    np.array_equal(d['p'],z['p'].ravel())):raise ValueError('changed material tags')
            err=[float(NORM(j[k]-z[name]).max()) for k,name in enumerate(('X','Xt','Xu','Xtt','Xtu','Xuu'))]
            pol=max(float(np.max(abs(v-z[name]))) for v,name in (
                (q['pole'],'pole'),(q['pk'],'pole_shape'),(q['stretch'],'pole_cartesian_stretches')))
        checks.append(dict(layout=i,six=err,polar=pol,source=identity))
        if max(*err,pol)>2e-11:raise ArithmeticError('stored physical closure failed reproduction')
    ne=len(c);coords=np.unique(np.concatenate([f.t for f in fs]))
    net=aff.coefficient_bounds(fs[0],{**opt,**op})
    doc.update(source=paid['state'],old_scientific_optimizations_repeated=0,old_PDE_runs=0,
        parent_map_reproduction=checks,geometry_coefficients=ne,free_metric_components=2*len(coords),
        complete_layouts=[[len(f.t),len(f.u)] for f in fs],starting_room=aff.true_room(room,L,c))
    def state():
        doc['state']=old.save_npz(out/'finite-cone-position-state.npz',coefficients=c,
            parent=paid['state']['sha256'],chart_base=hold['state']['sha256'],L=L,radius=r,
            radial_breaks=opt['radial_breaks'],angle_breaks=opt['angle_breaks'],
            global_room_exact=aff.true_room(room,L,c)['D_upper_exact'])
        save()
    state()
    actual,metrics,joint,clock=point_values(fs,c,r,pre)
    doc.update(initial_actual=actual,initial_joint=joint,initial_budgets=metrics);save()
    for it in range(op['iterations']):
        if min(metrics)<=1e-8:break
        models=[Finite(f,c,r,metrics,None,op) for f in fs]
        repeat=share(models,coords,ne)
        stage=dict(index=it,before=metrics.copy(),shared_radii=repeat,
            connection_maxima=[m.connection_error for m in models],trials=[])
        doc['steps'].append(stage)
        def checkpoint(report,candidates):
            stage['exchange']=report
            if candidates:
                d,h,s,_=candidates[-1];j=len(candidates)-1
                names=stage.setdefault('proposals',[])
                if j==len(names):
                    names.append(old.save_npz(out/f'finite-cone-plan-{it}-{j}.npz',
                        dc=d,hc=h,slack=s,radial_labels=coords,parent=doc['state']['sha256']))
            save()
        proposals,report=exchange(models,c,coords,op,net,checkpoint)
        stage['exchange']=report;save()
        if not proposals:stage['stop']='no nonzero master direction';save();break
        ranked=sorted(range(len(proposals)),key=lambda j:(
            proposals[j][3]['exchange_reward_score']-
              max(0.,proposals[j][3]['worst_hard']),-proposals[j][2]),reverse=True)
        # Later exchanges remove false active directions. Keep a second
        # distinct proposal if its unscaled optimum is materially different.
        chosen=[ranked[0]]
        for j in ranked[1:]:
            if NORM(proposals[j][0]-proposals[chosen[0]][0])>.015*NORM(proposals[chosen[0]][0]):
                chosen.append(j);break
        candidates=[]
        for j in chosen:
            d,h,_,_=proposals[j]
            for a in op['fractions']:
                rec=dict(plan=j,fraction=a)
                try:
                    v=c+a*d;R=aff.true_room(room,L,v);con=cone_measure(models,a*d,a*h,pre)
                    levels=np.array([con['common'],con['phase'],r*con['k']-1.])
                    guaranteed=float(np.min((metrics-levels)/metrics))
                    rec.update(cone=con,cone_common_gain=guaranteed,continuous_room=R)
                    if con['tau_ratio']<=1+1e-8 and con['support_lower']>=op['flow_floor']:
                        candidates.append((guaranteed,j,a,v.copy(),rec))
                except (ValueError,ArithmeticError,np.linalg.LinAlgError) as exc:rec['error']=repr(exc)
                stage['trials'].append(rec);save()
        # Unresolved conic bounds do not veto an actual physical evaluation.
        # Every accepted step must improve ALL three directly measured budgets.
        candidates.sort(key=lambda x:-x[0])
        if not candidates:
            j=chosen[0];a=min(op['fractions']);v=c+a*proposals[j][0]
            rec=dict(plan=j,fraction=a,actual_only=True,reason='conservative trust/support window')
            stage['trials'].append(rec);candidates=[(-1.,j,a,v,rec)]
        tested=0;best=None
        for guaranteed,j,a,v,rec in candidates:
            if tested>=op['nonlinear_checks'] and (guaranteed<=0 or best is not None):break
            vals,current,joint_new,clock_new=point_values(fs,v,r,pre)
            gain=float(np.min((metrics-current)/metrics));R=aff.true_room(room,L,v)
            rec.update(actual_metrics=current,actual_common_gain=gain,actual_joint=joint_new,
                       actual_flow=min(w['flow'] for w in vals),actual_curvature=[w['k'] for w in vals])
            tested+=1;save()
            if (gain>op['actual_tolerance'] and rec['actual_flow']>=op['flow_floor'] and R['D_upper']<10*r
                and (best is None or gain>best[0])):
                best=(gain,j,a,v,vals,current,joint_new,clock_new,guaranteed)
        if best is None:stage.update(accepted=False,stop='no new trial improves all three full observed budgets');save();break
        gain,j,a,c,actual,metrics,joint,clock,guaranteed=best
        stage.update(accepted=True,plan=j,fraction=a,actual_common_gain=gain,after=metrics,
                     cone_common_gain=guaranteed)
        doc['accepted']+=1;state()
        del models
    for i,f in enumerate(fs):
        d=f.d;j,pt=f.six(c);P=prev.jmetric(d,j);O=cap.optimum(P['g']);q=donor.read_pole(pt)
        deep,_=native.evaluate(d,pre,j,pt,r,flow,True);v=dict(actual[i])
        v.update(chord=deep['chord'],room=aff.true_room(room,L,c),file=old.save_npz(
            out/f'finite-cone-held-sphere-{i}.npz',t=f.t,u=f.u,p=d['p'][None],
            X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5],pole=q['pole'],
            pole_shape=q['pk'],pole_cartesian_stretches=q['stretch'],
            clock_squared=O['a'],radius_squared=O['b']*d['p']**2))
        doc['held'].append(v);save()
    doc['joint_held']=joint;doc['final_budgets']=metrics
    doc['joint_clock_file']=old.save_npz(out/'finite-cone-common-metric.npz',t=clock[:,0],
        clock_squared=clock[:,1],normalized_angular_entry=clock[:,2])
    state()
    if doc['accepted']:
        tt=np.unique(np.r_[A+.004,.3756476,.3783524,.383,.4916905,.9622193312,1.4732,T-.05,
            [h['worst_curvature'][0] for h in doc['held']],[h['worst_common'][0] for h in doc['held']]])
        for nu,h in op['independent']:
            doc['checks'].append(aff.check_independent(context,opt,tt,nu,h,c));save()
    doc.update(status='complete',room=aff.true_room(room,L,c));save()
def main():
    parser=argparse.ArgumentParser()
    for key in ('config','parent','normal','cuts','hard','paid','returned','convex','signed','out'):
        parser.add_argument('--'+key,type=Path,required=True)
    a=parser.parse_args();cfg=json.loads(a.config.read_bytes());out=a.out;out.mkdir(parents=True,exist_ok=True)
    tick=time.perf_counter_ns();doc=dict(status='entered',accepted=0,held=[],checks=[],steps=[],continuous_metric_or_tube=False)
    def save():
        doc['contained_ns']=time.perf_counter_ns()-tick
        p=out/'summary.json';tmp=p.with_suffix('.tmp')
        tmp.write_text(json.dumps(doc,allow_nan=False,default=donor.arrjson)+'\n');tmp.replace(p)
    save()
    try:run(a,cfg,out,doc,save)
    except Exception as exc:
        doc.update(status='partial',error=repr(exc),traceback=traceback.format_exc());save();raise

if __name__=='__main__':main()
