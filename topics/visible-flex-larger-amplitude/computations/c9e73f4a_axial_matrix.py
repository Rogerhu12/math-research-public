"""Eight Cartesian physical directions with their real axial meridian and curvature responses."""
import json
from pathlib import Path
import numpy as np
from scipy import sparse
import clarabel
from c9e73f4a_axial_columns import *
from c9e73f4a_hierarchical_step import knot_geometry
from c9e73f4a_true_core_joint import full_geometry

class World:
    def __init__(self,g,ax):
        self.original=g;self.ax=ax
        self.conformal_breaks=np.unique(np.r_[g.conformal_breaks,[v for band in BANDS for v in band]])
    def __getattr__(self,k):return getattr(self.original,k)
    def at(self,t,u,a=0,b=0):
        from math import comb
        g=self.original;out=0.
        for i in range(a+1):
            for j in range(b+1):
                out=out+comb(a,i)*comb(b,j)*g.base.at(t,u,a-i,b-j)*radial(g,np.asarray(t),u,i,j)
        out[0]+=self.ax.jets(t,u,a,b);return out
    def world_jets(self,t,u):
        g=self.original;slots=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
        X,S,T,SS,ST,TT=[g.base.at(t,u,*k) for k in slots]
        f,s,v,ss,sv,vv=[radial(g,np.asarray(t),u,*k) for k in slots]
        vals=(f*X,f*S+s*X,f*T+v*X,f*SS+2*s*S+ss*X,f*ST+s*T+v*S+sv*X,f*TT+2*v*T+vv*X)
        for p,k in zip(vals,slots):p[0]+=self.ax.jets(t,u,*k)
        return vals

def georows(g,ax,t,u,D):
    X,S,T,SS,ST,TT=World(g,ax).world_jets(t,u)
    dot=lambda a,b:(a*b).sum(0);exp=lambda x:x[...,None]
    N=np.cross(T,S,axis=0);area=np.linalg.norm(N,axis=0);N/=area
    E,F,G=dot(S,S),dot(S,T),dot(T,T);e,f,h=dot(N,SS),dot(N,ST),dot(N,TT)
    a,b,c=1/np.sqrt(E),-F/(np.sqrt(E)*area),np.sqrt(E)/area
    W=np.array([a*a*e,a*b*e+a*c*f,b*b*e+2*b*c*f+c*c*h])
    q,st,su,stt,stu,suu=[ax.columns(t,u,*k) for k in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]
    dE,dF,dG=2*exp(S[0])*st,exp(T[0])*st+exp(S[0])*su,2*exp(T[0])*su
    ns=exp(N[0]/area**2)*(exp(F)*su-exp(G)*st);nu=exp(N[0]/area**2)*(exp(F)*st-exp(E)*su)
    dII=[exp(dot(S,v))*ns+exp(dot(T,v))*nu+exp(N[0])*der for v,der in zip((SS,ST,TT),(stt,stu,suu))]
    def white(tensor):
        i,j,k=tensor
        return np.stack((exp(a*a)*i,exp(a*b)*i+exp(a*c)*j,exp(b*b)*i+exp(2*b*c)*j+exp(c*c)*k),axis=-2)
    dI=white((dE,dF,dG));dB=white(dII);B=np.moveaxis(W,0,-1)
    K=9.99977
    I=np.array([1.,0.,1.])
    hs=[];dhs=[]
    for sign in (-1,1):
        hs.append((K*I+sign*D*B).reshape(-1,3))
        dhs.append(np.concatenate((K*dI+sign*D*dB,sign*B[...,None]),axis=-1).reshape(-1,3,len(ax.coeff)+1))
    radius=np.sqrt(dot(X,X));diam=2*exp(X[0]/radius)*q
    row=np.column_stack((diam.reshape(-1,len(ax.coeff)),-np.ones(radius.size)))
    return row,(D-2*radius).ravel(),np.vstack(hs),np.concatenate(dhs)

def material_projection(ch):
    col=[];bands=((.015,.245),(.075,.37),(.13,.48),(.21,.67),(.38,.85),(.55,.985))
    for angular,B,offset in ((False,ch.V,0),(True,ch.Q,ch.nv)):
        raw=B.base.base;grid=np.array([np.mean(raw.t[i+1:i+4]) for i in range(len(raw.t)-4)])
        one=np.sum(raw.c!=0.,axis=0)==1
        position=grid[np.argmax(abs(raw.c),axis=0)]
        nmode=len(ch.k)-int(angular)
        for l,r in bands:
            profile=np.maximum(0.,1-((2*position-l-r)/(r-l))**2)**3*one
            for mode in ((1,2,3,4) if angular else (0,1,2,3,4)):
                v=np.zeros(ch.nv+ch.nq)
                v[offset+np.arange(len(profile))*nmode+mode-int(angular)]=profile
                col.append(v)
    return sparse.csr_matrix(np.array(col).T)

def assemble(g,ch,c,ax,carry,proj,pools=()):
    t=np.unique(np.r_[np.linspace(0,1,58),np.linspace(.11,.36,35),radial_ends(g),ch.guide.t[::13],
                    .2284090909090909,.25357142857142856,.11464285714285716])
    u=np.unique(np.r_[np.linspace(0,np.pi/2,39),.21871847588283372,.06700738761137724])
    residual=[];Z=[[] for _ in range(3)];GI=[];rows=[];rhs=[];H=[];JH=[];D=2.5692389464298633
    def add_bank(tt,uu):
        bank=Bank(g,ch,tt,uu,ax,carry);r,w,j=bank.derivative(c);residual.append(r)
        for k in range(3):
            Z[k].append(sparse.hstack((sparse.csr_matrix(w[k]),sparse.csr_matrix((r.shape[1],1)),j[k]@proj),format='csr'))
        E,F,G=bank.I;h=F/E;s=G-h*F
        dt,du=bank.cols[1:];sx=bank.sx[:,None];ux=bank.ux[:,None]
        d=2*sx*dt;e=sx*du+ux*dt;f=2*ux*du
        GI.append(np.stack((d/E[:,None],(e-h[:,None]*d)/np.sqrt(E*s)[:,None],(f-2*h[:,None]*e+(h*h)[:,None]*d)/s[:,None]),axis=1))
    for i in range(0,len(t),2):
        tt=t[i:i+2];add_bank(tt,u)
        x,y,h,dh=georows(g,ax,tt,u,D);rows.append(x);rhs.append(y);H.append(h);JH.append(dh)
    for t0,u0 in pools:add_bank(np.array([t0]),np.asarray(u0))
    return np.column_stack(residual),[sparse.vstack(v,format='csr') for v in Z],np.vstack(GI),np.vstack(rows),np.concatenate(rhs),np.vstack(H),np.concatenate(JH)

def eigmin(V):
    a,b,c=V
    return (a+c)/2-np.hypot((a-c)/2,b)

def soc_psd(v,J,slack):
    # Affine symmetric two-by-two matrix, represented in one fixed parent frame.
    a,b,c=J;n=len(v[0]);order=np.arange(3*n).reshape(3,n).T.ravel()
    M=sparse.vstack(((a+c)*.5,(a-c)*.5,b),format='csr')[order];s=np.zeros(3*n)
    s[::3]=float(slack)
    return -sparse.hstack((M,s[:,None]),format='csc'),np.column_stack(((v[0]+v[2])*.5,(v[0]-v[2])*.5,v[1])).ravel()

def step(g,ch,c,ax,carry,proj,pools=()):
    r,J,dI,wall,h,H,dH=assemble(g,ch,c,ax,carry,proj,pools);n=len(ax.coeff);num=J[0].shape[1];mer,dm=lengths(g,ch,c,ax)
    d=np.max([abs(j).max(axis=0).toarray().ravel() for j in J],axis=0)
    bounds=np.r_[np.full(n,.0006),.0025,np.minimum(.015,.0032/np.maximum(.05,d[n+1:]))]
    wl=wall*bounds[:n+1];keep=h<abs(wl).sum(1)+2e-7
    wl,hs=wl[keep],h[keep];scale=np.maximum(abs(wl).max(1),1e-7)
    diam=sparse.hstack([sparse.csr_matrix(wl/scale[:,None]),sparse.csr_matrix((len(wl),num-n))],format='csc')
    # A curvature pencil separated by more than the sum of all trust-box
    # spectral perturbations cannot become indefinite in this affine program.
    dH=dH*bounds[:n+1]
    kg=eigmin(H.T);norms=.5*(abs(dH[:,0]+dH[:,2])+np.hypot(dH[:,0]-dH[:,2],2*dH[:,1]))
    ids_g=np.flatnonzero(kg<norms.sum(1)+3e-7);kgH=H[ids_g];kgJ=dH[ids_g]
    cur,cr=soc_psd(kgH.T,[sparse.hstack((sparse.csr_matrix(kgJ[:,i,:]),sparse.csr_matrix((len(ids_g),num-n-1))),format='csr') for i in range(3)],False)
    mr=np.vstack((dm,-dm));mt=np.r_[np.maximum(.96*abs(mer),.00010)-mer,np.maximum(.96*abs(mer),.00010)+mer];ms=.001
    merwall=sparse.hstack((sparse.csc_matrix(mr*bounds[:n]/ms),sparse.csc_matrix((4,num+1-n))),format='csc')
    eye=sparse.eye(num);box=sparse.hstack((sparse.vstack((eye,-eye)),sparse.csc_matrix((2*num,1))),format='csc')
    geo=sparse.vstack((cur,diam,merwall,box),format='csc');hb=np.r_[cr,hs/scale,mt/ms,np.ones(2*num)]
    JS=[j.multiply(bounds).tocsr() for j in J];dI*=bounds[:n]
    IS=[sparse.hstack((sparse.csr_matrix(dI[:,i,:]),sparse.csr_matrix((len(dI),num-n))),format='csr') for i in range(3)]
    peak=lambda e:np.unique(np.r_[np.argsort(e)[-100:],*[v[np.argmax(e[v])] for v in np.array_split(np.arange(len(e)),95)]])
    ids=peak(score(r)[0]);hist=[];opts=clarabel.DefaultSettings();opts.verbose=False;opts.max_threads=1;opts.max_iter=120
    opts.tol_feas=opts.tol_gap_abs=opts.tol_gap_rel=1e-9
    P=sparse.diags(np.r_[np.full(num,6e-8),0.],format='csc');eye2=np.array([[1.],[0.],[1.]])
    eps=.00384
    for wave in range(32):
        matrices=[];rhs=[]
        for sign in (-1,1):
            q=sign+eps
            v=eps*eye2+q*r[:,ids]
            X=[q*j[ids]+eps*i[ids] for j,i in zip(JS,IS)]
            a,b=soc_psd(v,X,True);matrices.append(a);rhs.append(b)
        cones=[clarabel.SecondOrderConeT(3) for _ in range(2*len(ids)+len(ids_g))]
        cones.append(clarabel.NonnegativeConeT(len(hb)-len(cr)))
        ans=clarabel.DefaultSolver(P,np.r_[np.zeros(num),1.],sparse.vstack((*matrices,geo),format='csc'),np.r_[*rhs,hb],cones,opts).solve()
        if str(ans.status) not in ('Solved','AlmostSolved'):return None,dict(status=str(ans.status),meridian=mer.tolist(),jacobian=dm.tolist(),history=hist)
        v=np.array(ans.x[:-1]);Q=r+np.array([j@v for j in JS]);Ig=eye2+np.array([i@v for i in IS])
        err=np.maximum(-eigmin(eps*Ig+(1+eps)*Q),-eigmin(eps*Ig-(1-eps)*Q))
        # Exact generalized eigenvalues of the affine pair, for pivoting epsilon.
        a,b,c0=Ig;f=b/a;g0=c0-f*b
        if min(a.min(),g0.min())<=0:raise ArithmeticError('indefinite tangent first form')
        spec=score(np.stack((Q[0]/a,(Q[1]-f*Q[0])/np.sqrt(a*g0),(Q[2]-2*f*Q[1]+f*f*Q[0])/g0)))[0]
        m=spec.max();hist.append((len(ids),float(m),float(eps),ans.x[-1]));new=peak(err)
        new=np.setdiff1d(new[err[new]>ans.x[-1]+2e-7],ids)
        if len(new):ids=np.union1d(ids,new)
        elif abs(m-eps)>3e-8:eps=m
        else:break
    z=bounds*v
    return z,dict(status=str(ans.status),meridian=mer.tolist(),meridian_predicted=(mer+dm@z[:n]).tolist(),jacobian=dm.tolist(),tangent_curvature_pencils=len(ids_g),
                  diameter_rows=len(wl),capped_iterations=32,history=hist,axial_step=z[:n].tolist(),diameter_step=z[n])

def phases(g,ch,c,ax,carry,n=24):
    def point(t,u):
        bank=Bank(g,ch,np.array([t]),np.array([u]),ax,carry)
        v,vt,vu,q,qt,qu=[a.item() for a in bank.fields(c)]
        R,_,A,*_=ch.reference(np.array([v]),ch.fixed_radius,c,False)
        J=np.array([[vt,vu],[qt,qu]]);e,f,h=bank.I[:,0]
        return np.array([v,q]),J,np.array([[e,f],[f,h]]),J.T@np.diag([A[0]**2,R[0]**2])@J
    peak=cov=0.
    for t,u in ((0.,.18),(.02,.7),(.145,.38),(.24,.04),(.3783,1.063),(.52,.3),(.79,.9),(1.,.72)):
        P,M,_,H=point(t,u);C=np.linalg.inv(np.linalg.cholesky(H))
        for a in np.arange(n)*2*np.pi/n:
            target=P+np.array([0.,a]);v,w=t,u+a
            for _ in range(20):
                y,J,I,T=point(v,w);d=y-target
                if max(abs(d))<2e-12:break
                step=np.linalg.solve(J,d);v=np.clip(v-step[0],0,1);w-=step[1]
            else:raise ArithmeticError('physical axial material inverse')
            B=np.linalg.solve(J,M)
            norm=lambda U:max(abs(np.linalg.eigvalsh(C@(B.T@U@B-H)@C.T)))
            peak=max(peak,norm(I));cov=max(cov,norm(T))
    return dict(material_points=8,angles=n,fixed_g_peak=peak,covariance=cov)

def scan(g,ch,c,ax,carry,da,dc,alphas,shift,holdout=False,collect=True):
    a,u0=fg.grid(g,ch,42,1);b,u1=fg.grid(g,ch,56,3);v=ch.guide.t
    v=np.unique(np.r_[v,v[:-1]+.5*np.diff(v)])
    L=np.unique(np.r_[0.,*[np.linspace(0,x,13) for x in (.0035,.006,.045,.18)]])
    t=np.unique(np.r_[a,b,v,v[:-1]+shift*np.diff(v),L,1-L])
    u=np.unique(np.r_[u0,u1,np.linspace(0,np.pi/2,80),(np.arange(79)+shift)*np.pi/2/79])
    if holdout:
        t=np.unique(np.r_[np.linspace(0,1,121),g.base.ends,g.sp.t,g.conformal_breaks,.08923911051063052,.04522727272727273,.3754184275081755])
        u=np.unique(np.r_[np.linspace(0,np.pi/2,121),.11802316506648582,.8283917099791759,.07376869063175646])
        blend=(.5,) if shift==.37 else (.2886751345948,.7113248654052)
        t=np.unique(np.r_[t,*[t[:-1]+q*np.diff(t) for q in blend]])
        u=np.unique(np.r_[u,*[u[:-1]+q*np.diff(u) for q in blend]])
    peaks=np.zeros(len(alphas));mins=np.full(len(alphas),np.inf);points=[None]*len(alphas)
    ax.coeff[:]=0.
    pcap=dc[:ch.nv];qcap=dc[ch.nv:];probes=[]
    for i in range(0,len(t),2):
        tt=t[i:i+2];bank=Bank(g,ch,tt,u,ax,carry)
        F0=np.asarray(bank.fields(c));diff=np.array([H@(pcap if k<3 else qcap)+bank.gauge[k]@da for k,H in enumerate(bank.vB+bank.qB)])
        st=bank.cols[1]@da;su=bank.cols[2]@da
        I1=np.array((2*bank.sx*st,bank.sx*su+bank.ux*st,2*bank.ux*su));I2=np.array((st*st,st*su,su*su))
        for aa,z in enumerate(alphas):
            y,vt,vu,_,qt,qu=F0+z*diff;E,F,G=bank.I+z*I1+z*z*I2
            R,_,A,*_=ch.reference(y,bank.rW,c,False)
            a=(A*vt)**2+(R*qt)**2;b=A*A*vt*vu+R*R*qt*qu;d=(A*vu)**2+(R*qu)**2
            ell=F/E;sch=G-ell*F
            A1=a/E-1;B1=(b-ell*a)/np.sqrt(E*sch);C1=(d-2*ell*b+ell*ell*a)/sch-1
            e,_=score(np.stack((A1,B1,C1)));m=e.max();j,k=np.unravel_index(e.argmax(),(len(tt),len(u)))
            if m>peaks[aa]:peaks[aa]=m;points[aa]=(tt[j],u[k])
            mins[aa]=min(mins[aa],(vt*qu-vu*qt).min())
            if collect and aa in (0,1,3) and m>.00353:
                g4=e.reshape(len(tt),len(u))
                for jj,t0 in enumerate(tt):
                    row=g4[jj];local=np.r_[True,(row[1:-1]>=row[:-2])&(row[1:-1]>=row[2:]),True]
                    ix=np.flatnonzero(local&(row>.00353))
                    probes.extend((row[k0],t0,u[k0]) for k0 in ix)
    return [dict(alpha=float(z),peak=float(m),where=p,det_min=float(h),radial=len(t),angular=len(u)) for z,m,p,h in zip(alphas,peaks,points,mins)],probes

def choose(points,count=110):
    # Retain real angular extrema from distinct neighborhoods, in strongest order.
    points.sort(reverse=True);out=[]
    for _,t,u in points:
        if all(abs(t-v)>.003 or abs(u-w)>.018 for v,w in out):out.append((t,u))
        if len(out)==count:break
    return out

def main():
    from collections import defaultdict
    z=options();g,ch,c,ax=restored(z);carry=AxialCarrier(g,ch,c);proj=material_projection(ch)
    probe=Bank(g,ch,np.array([.2284090909090909]),np.array([0.]),ax,carry)
    before=float(score(probe.evaluate(c)[0])[0][0]);assert abs(before-.0038812803557163756)<3e-10
    anchors=[(.32558139534883723,1.292427357489472),(.25225225225225223,.47720394738072813),
            (.34464285714285714,.14279966607226333),(.2284090909090909,0.),(.25357142857142856,.21871847588283372)]
    pts=[(v+dt,np.clip(u+du,0,np.pi/2)) for v,u in anchors for dt in (-.004,-.001,0,.001,.004) for du in (-.02,0,.02)]
    alphas=(1.,.72,.48,.30,.18,.1)
    out=Path('out');out.mkdir(exist_ok=True)
    for exchange in range(2):
        ax.coeff[:]=0.;pool=defaultdict(set)
        for t0,u0 in pts:pool[t0].add(u0)
        p,info=step(g,ch,c,ax,carry,proj,[(t0,sorted(u0)) for t0,u0 in pool.items()])
        emit('independent_axial_cone',wave=exchange,extra_sites=len(pts),**info)
        if p is None:raise ArithmeticError('physical cone did not solve')
        n=len(ax.coeff);da=p[:n].copy();dc=proj@p[n+1:]
        np.savez_compressed(out/f'axial-direction-{exchange}.npz',da=da,dc=dc)
        if exchange==0:
            rr,points=scan(g,ch,c,ax,carry,da,dc,alphas,.37)
            selected=[h['alpha'] for h in rr if h['peak']<before-1e-7 and h['det_min']>.2]
            regular=[]
            if selected:
                regular,other=scan(g,ch,c,ax,carry,da,dc,selected,.5);points+=other
            extra=choose(points);pts+=extra
            emit('first_direction_generates_moving_sites',shifted=rr,regular=regular,new_sites=len(extra))
    # Identical complete tensor, genuinely different radial and angular station sets.
    test=(0.,.0125,.03,.05,.075,.1,.14,.18,.24);audits=[]
    for holdout,shift in ((False,.37),(False,.5),(True,.37),(True,.5)):
        results,_=scan(g,ch,c,ax,carry,da,dc,test,shift,holdout,False);audits.append(results)
        emit('complete_longitudinal_ray',holdout=holdout,shift=shift,values=results)
    if max(abs(v[0]['peak']-want) for v,want in zip(audits,(.0038812803557163756,.0038812803557163756,.003885304477097854,.003885396224935039)))>2e-10:
        raise ArithmeticError('different physical or material starting world')
    winners=sorted((max(v[j]['peak'] for v in audits),j) for j in range(1,len(test)) if all(v[j]['peak']<v[0]['peak']-1.e-7 and v[j]['det_min']>.2 for v in audits))
    for _,j in winners:
        alpha=test[j];ax.coeff[:]=alpha*da;cc=c.copy();cc[:len(dc)]+=alpha*dc
        world=World(g,ax);geo=knot_geometry(world,full_geometry(world))
        emit('axial_complete_world',alpha=alpha,surveys=[v[j] for v in audits],geometry=geo)
        if geo['kD']>9.99996 or geo['finite_ratio_upper']<.100001:continue
        pos=phases(g,ch,cc,ax,carry);lm=lengths(g,ch,cc,ax)[0]
        np.savez_compressed(out/'axial-local.npz',source=WIDE,physical=ax.coeff,coordinates=cc,carrier_t=carry.t,carrier=carry.coefficients,fixed=FROZEN)
        emit('accepted_longitudinal_world',state_parent=WIDE,reference=FROZEN,alpha=alpha,surveys=[v[j] for v in audits],phases=pos,physical=ax.coeff.tolist(),meridians=lm.tolist())
        return
    emit('longitudinal_trial_stalled',parent=WIDE)
if __name__=='__main__':main()
