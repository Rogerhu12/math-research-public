"""Move the genuine paired sphere by four physical frame controls, relative to its own jets."""
import argparse,json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import minimize


def periodic(a,j=1):
    M=a.shape[1];sp=np.fft.rfft(a,axis=1);f=(1j*np.arange(sp.shape[1]))**j
    if j%2:f[-1]=0
    return np.fft.irfft(sp*f.reshape((1,-1)+(1,)*(a.ndim-2)),n=M,axis=1)


def hats(z):
    p=np.zeros((*z.shape[:-1],3,3))
    p[...,0,1]=z[...,0];p[...,0,2]=z[...,1];p[...,1,2]=z[...,2]
    return p-p.swapaxes(-1,-2)


def unhat(z):
    w=z-z.swapaxes(-1,-2)
    return np.stack([w[...,0,1],w[...,0,2],w[...,1,2]],axis=-1)


def transfer(l,R0,o0,z):
    # C right-rotation is measured relative to the true physical frame.
    h=np.diff(l);omega=R0@hats(z[:,:,1:])@R0.swapaxes(-1,-2)
    H=h[:,None,None,None]/2*(omega[1:]+omega[:-1])
    L=np.linalg.inv(np.eye(3)-H/2);Q=L@(np.eye(3)+H/2)
    m,n=o0.shape[:2];C=np.zeros((m,n,3,3));P=np.zeros((m,n,3));C[0]=np.eye(3);F=np.zeros_like(P)
    v=R0[:,:,:,1];amp=o0[:,:,0,None]
    def diff(i):
        return np.einsum('nij,nj->ni',C[i]-np.eye(3),amp[i]*v[i])+z[i,:,0,None]*np.einsum('nij,nj->ni',C[i],v[i])
    F[0]=diff(0)
    for j,hd in enumerate(h):
        C[j+1]=C[j]@Q[j];F[j+1]=diff(j+1)
        P[j+1]=P[j]+hd/2*(F[j]+F[j+1])
    return P,C,Q,L,F


def adjoint(l,R,o,z,physical,gP,gC,gV):
    P,C,Q,L,F=physical;g=np.zeros_like(z);a=o[:,:,0]+z[:,:,0];v=R[:,:,:,1]
    for j in range(len(l)-2,-1,-1):
        h=l[j+1]-l[j];b=h/2*gP[j+1]
        gV[j+1]+=b;gV[j]+=b;gP[j]+=gP[j+1]
    g[:,:,0]+=np.sum(gV*np.einsum('...ij,...j->...i',C,v),axis=-1)
    gC+=a[:,:,None,None]*gV[:,:,:,None]*v[:,:,None,:]
    gw=np.zeros_like(C)
    for j in range(len(l)-2,-1,-1):
        h=l[j+1]-l[j];b=gC[j+1];q=C[j].swapaxes(-1,-2)@b
        gh=.5*L[j].swapaxes(-1,-2)@q@(np.eye(3)+Q[j]).swapaxes(-1,-2)
        gw[j]+=h/2*gh;gw[j+1]+=h/2*gh;gC[j]+=b@Q[j].swapaxes(-1,-2)
    g[:,:,1:]+=unhat(R.swapaxes(-1,-2)@gw@R)
    return g



def true_polar_jets(raw,summary):
    W=raw['world'][0];Q=raw['comparison'][0];T=np.linalg.inv(Q[1:3]);D=T@W[1:3]
    alpha=np.trace(D@D.T)/sum(summary['pole']['relative_Gram'])
    phase=summary['canonical_azimuth_shift'];c,s=np.cos(phase),np.sin(phase)
    T=np.array([[c,-s],[s,c]])@T/np.sqrt(alpha)
    def second(jet,a,b):
        return a[0]*b[0]*jet[3]+(a[0]*b[1]+a[1]*b[0])*jet[4]+a[1]*b[1]*jet[5]
    w=W.copy();w[1:3]=T@W[1:3]
    for j,(a,b) in enumerate(((0,0),(0,1),(1,1))):
        w[3+j]=second(W,T[a],T[b])-second(Q,T[a],T[b])@D
    return w


def polar_basis(g,cut):
    a=g.l[:,None];theta=g.d['material_angle'];v=np.stack([np.cos(theta),np.sin(theta)],axis=1)[None,:,:]
    v1=np.stack([-np.sin(theta),np.cos(theta)],axis=1)[None,:,:]
    x=a/cut;t=np.maximum(0.,1.-x*x)
    f=a*t**4;fp=t**4-8*x*x*t**3;fpp=(-24*x*t**3+48*x**3*t**2)/cut
    f=f[:,:,None];fp=fp[:,:,None];fpp=fpp[:,:,None]
    return np.stack([f*v,f*v1,fp*v,-f*v,fp*v1,fpp*v],axis=2)


class Relative:
    def __init__(self,source,nr,nm,pole,cut):
        self.d=source;self.W=source['orthogonal_world_six'];self.R=source['orthogonal_frames']
        self.h=source['actual_four_controls'];self.l=source['meridian_arclength']
        self.f=source['comparison_circumference_radius'];self.r=float(source['normal_radius']);self.D=float(source['diameter'])
        self.P=np.asarray(source['positive_ray_numerators'],float)/2**20
        self.orient=float(source['outward_sign']);self.span=float(self.l[-1]-self.l[0])
        self.nm=nm;self.nr=nr-4;self.nframe=4*self.nr*nm;self.sz=self.nframe+6
        self.pole=pole;self.polar=polar_basis(self,cut)
        s=(self.l-self.l[0])/self.span;u=source['material_angle'];N=len(u)
        knots=np.r_[np.zeros(4),np.linspace(0,1,nr-2)[1:-1],np.ones(4)]
        B=BSpline(knots,np.eye(nr),3,axis=0)
        self.S=B(s)[:,2:-2];self.S1=B(s,1)[:,2:-2]/self.span
        # Periodic cardinal interpolation of nm real samples. The physical angle
        # may have a nonzero independent-grid offset.
        modes=np.arange(1,nm//2)
        phi=u[:,None]-np.arange(nm)[None,:]*(2*np.pi/nm)
        self.A=(1+2*np.cos(phi[:,:,None]*modes).sum(axis=2)+np.cos(phi*(nm//2)))/nm
        self.c=(10*s**3-15*s**4+6*s**5)[:,None,None]
        self.cp=((30*s**2-60*s**3+30*s**4)/self.span)[:,None,None]
        self.cpp=((60*s-180*s**2+120*s**3)/self.span**2)[:,None,None]
        self.a0l=np.sum(self.W[:,:,5]*self.R[:,:,:,1],axis=-1)
        self.w=np.zeros_like(s);self.w[:-1]+=np.diff(self.l)/2;self.w[1:]+=np.diff(self.l)/2
        self.w=(self.w/self.w.sum())[:,None]/N

    def fields(self,p):
        c=p[:self.nframe].reshape(4,self.nr,self.nm)
        z=np.einsum('ki,bij,uj->kub',self.S,c,self.A,optimize=True)
        za=np.einsum('ki,ij,uj->ku',self.S1,c[0],self.A,optimize=True)
        return z,za

    def actual(self,p):
        z,za=self.fields(p);l,R,o=self.l,self.R,self.h
        pos=transfer(l,R,o,z);neg=transfer(l[::-1],R[::-1],o[::-1],z[::-1])
        c,cp,cpp=self.c,self.cp,self.cpp
        P,C,V=pos[0],pos[1],pos[4];S,D,U=neg[0][::-1],neg[1][::-1],neg[4][::-1]
        v,t,n=R[:,:,:,1],R[:,:,:,0],R[:,:,:,2]
        pr=lambda A,x:np.einsum('...ij,...j->...i',A,x)
        acc0=o[:,:,1,None]*t-o[:,:,3,None]*n
        abase=self.a0l[:,:,None]*v+o[:,:,0,None]*acc0
        da=(za[:,:,None]*v+z[:,:,0,None]*acc0+
            (o[:,:,0,None]+z[:,:,0,None])*(z[:,:,1,None]*t-z[:,:,3,None]*n))
        a=pr(C-np.eye(3),abase)+pr(C,da);b=pr(D-np.eye(3),abase)+pr(D,da)
        X=(1-c)*P+c*S;E=(1-c)*V+c*U+cp*(S-P)
        H=(1-c)*a+c*b+2*cp*(U-V)+cpp*(S-P)
        raw=self.W.copy()
        raw[:,:,0]+=X;raw[:,:,1]+=periodic(X);raw[:,:,2]+=E
        raw[:,:,3]+=periodic(X,2);raw[:,:,4]+=periodic(E);raw[:,:,5]+=H
        raw+=self.polar@p[self.nframe:].reshape(2,3)
        return raw,(z,za,pos,neg,abase,da)

    def energy(self,p,detail=False,supplied=None):
        if supplied is None:
            W,cache=self.actual(p);z,za,pos,neg,abase,da=cache
        else:
            if not detail:raise ValueError('separate grid is for the same continuous world audit only')
            W=supplied
        f=self.f[:,None,None]
        X=W[:,:,0];T=W[:,:,1]/f;V=W[:,:,2];U=W[:,:,3]/f**2;M=W[:,:,4]/f;H=W[:,:,5]
        dot=lambda a,b:np.sum(a*b,axis=-1)
        cr=np.cross(T,V);area=np.maximum(np.linalg.norm(cr,axis=-1),1e-12);N=cr/area[:,:,None]
        g=np.stack([dot(T,T),dot(T,V),dot(T,V),dot(V,V)],axis=-1).reshape(*area.shape,2,2)
        s=np.stack([dot(N,U),dot(N,M),dot(N,M),dot(N,H)],axis=-1).reshape(g.shape)
        out=self.orient*N;support=dot(out,X*self.P)-self.r*dot(N,N*self.P)
        norm=np.maximum(np.linalg.norm(X,axis=-1),1e-15);point=2*norm-self.D
        poleD=self.pole[1:3]+p[self.nframe:].reshape(2,3);poleG=poleD@poleD.T
        if detail:
            pN=np.cross(poleD[0],poleD[1]);pN/=np.linalg.norm(pN)
            ip=np.linalg.inv(np.linalg.cholesky(poleG));sf=self.pole[3:]@pN
            pole_curv=np.linalg.eigvalsh(ip@np.array([[sf[0],sf[1]],[sf[1],sf[2]]])@ip.T)
            iv=np.linalg.inv(np.linalg.cholesky(g));curv=np.linalg.eigvalsh(iv@s@iv.swapaxes(-1,-2))
            return dict(peak_gram=float(max(abs(np.linalg.eigvalsh(g)-1).max(),abs(np.linalg.eigvalsh(poleG)-1).max())),
                        pole_gram=np.linalg.eigvalsh(poleG).tolist(),gram_rms=float(np.sqrt(np.mean((g-np.eye(2))**2))),
                        focal=float(self.r*max(abs(curv).max(),abs(pole_curv).max())),support=float(support.min()),point=float(point.max()),
                        center_diameter=float(2*norm.max()),minimum_frame_area=float(area.min()),angular=len(self.d['material_angle']),
                        radial=len(self.l),unchanged_waist=float(abs(W[-1]-self.W[-1]).max())),W
        w=self.w;wg=w[:,:,None,None];dg=g-np.eye(2)
        # Direct matrix powers raise the contribution of the largest strains;
        # both focal signs and the actual point/support remain in the same functional.
        e,E=np.linalg.eigh(dg);pen=(.5*e**2+4*e**4)
        val=float(np.sum(w[:,:,None]*pen));G=wg*((E*(e+16*e**3)[...,None,:])@E.swapaxes(-1,-2))
        S=np.zeros_like(G)
        for sign in [-1,1]:
            ev,vec=np.linalg.eigh(g+sign*self.r*s)
            negv=np.minimum(ev-.003,0.)
            val+=float(9*np.sum(w[:,:,None]*negv**2))
            v=18*wg*((vec*negv[...,None,:])@vec.swapaxes(-1,-2));G+=v;S+=sign*self.r*v
        h=lambda y:y[:,:,None]
        NT=h(S[:,:,0,0])*U+2*h(S[:,:,0,1])*M+h(S[:,:,1,1])*H
        sv=np.minimum(support-.015,0);op=np.maximum(point,0.)
        val+=float(np.sum(w*(sv**2+op**2)))
        extra=h(2*w*sv)*out*self.P+h(4*w*op/norm)*X
        NT+=h(2*w*sv)*(self.orient*X*self.P-2*self.r*N*self.P)
        Gc=(NT-N*h(dot(N,NT)))/area[:,:,None]
        Gt=2*h(G[:,:,0,0])*T+2*h(G[:,:,0,1])*V+np.cross(V,Gc)
        Gv=2*h(G[:,:,1,1])*V+2*h(G[:,:,1,0])*T+np.cross(Gc,T)
        gu=h(S[:,:,0,0])*N;gm=2*h(S[:,:,0,1])*N;gh=h(S[:,:,1,1])*N
        gx=extra-periodic(Gt)/f+periodic(gu,2)/f**2;gv=Gv-periodic(gm)/f
        c,cp,cpp=self.c,self.cp,self.cpp;R,o=self.R,self.h
        gp=(1-c)*gx-cp*gv-cpp*gh;gs=c*gx+cp*gv+cpp*gh
        gvp=(1-c)*gv-2*cp*gh;gvs=c*gv+2*cp*gh
        base=abase+da;ga=(1-c)*gh;gb=c*gh;C=pos[1];D=neg[1][::-1]
        gC=ga[:,:,:,None]*base[:,:,None,:];gD=gb[:,:,:,None]*base[:,:,None,:]
        ff=np.einsum('...i,...ij->...j',ga,C)+np.einsum('...i,...ij->...j',gb,D)
        t,v,n=R[:,:,:,0],R[:,:,:,1],R[:,:,:,2]
        ac=(o[:,:,1,None]+z[:,:,1,None])*t-(o[:,:,3,None]+z[:,:,3,None])*n
        go=adjoint(self.l,R,o,z,pos,gp,gC,gvp)
        go+=adjoint(self.l[::-1],R[::-1],o[::-1],z[::-1],neg,gs[::-1].copy(),gD[::-1].copy(),gvs[::-1].copy())[::-1]
        go[:,:,0]+=dot(ff,ac);go[:,:,1]+=(o[:,:,0]+z[:,:,0])*dot(ff,t);go[:,:,3]-=(o[:,:,0]+z[:,:,0])*dot(ff,n)
        grad=np.einsum('ki,kub,uj->bij',self.S,go,self.A,optimize=True)
        grad[0]+=self.S1.T@dot(ff,v)@self.A
        gradient_slots=(extra,Gt/f,Gv,gu/f**2,gm/f,gh)
        polarg=sum(np.einsum('luk,luc->kc',self.polar[:,:,j],v0,optimize=True)
                   for j,v0 in enumerate(gradient_slots))
        pd=poleG-np.eye(2);pw=.025
        val+=float(pw*np.sum(pd*pd)/2)
        polarg+=2*pw*pd@poleD
        return val,np.r_[grad.ravel(),polarg.ravel()]


def continuous_correction(origin,correction,target):
    radial=origin.l;angle=origin.d['material_angle'];theta=target.d['material_angle']
    rows=np.stack([correction[:,:,i] for i in (0,2,5)],axis=1)
    ft=np.fft.rfft(rows,axis=2)/len(angle);na=ft.shape[2]
    # Quintic Hermite interpolation of the same three vector traces. Derive
    # every other slot from this position, including on independent grids.
    def radial_value(x,order):
        left=np.clip(np.searchsorted(radial,x,side='right')-1,0,len(radial)-2)
        right=left+1;turn=x>(radial[left]+radial[right])/2
        i=np.where(turn,right,left);j=np.where(turn,left,right)
        h=(radial[j]-radial[i])[:,None,None];t=(x-radial[i])[:,None,None]/h
        y=ft[i,0];dy=ft[j,0]-y;v=h*ft[i,1];v1=h*ft[j,1]
        w=h*h*ft[i,2];w1=h*h*ft[j,2]
        a3=10*dy-6*v-4*v1-1.5*w+.5*w1
        a4=-15*dy+8*v+7*v1+1.5*w-w1
        a5=6*dy-3*v-3*v1-.5*w+.5*w1
        if order==0:return y+t*(v+t*(w/2+t*(a3+t*(a4+t*a5))))
        if order==1:return (v+t*(w+t*(3*a3+t*(4*a4+t*5*a5))))/h
        return (w+t*(6*a3+t*(12*a4+t*20*a5)))/(h*h)
    m=np.arange(na);factors=np.ones(na)*2;factors[0]=factors[-1]=1.
    phase=np.exp(1j*(theta-angle[0])[:,None]*m[None,:])*factors
    values=np.zeros_like(target.W);inside=(target.l>=radial[0])&(target.l<=radial[-1])
    for k,(angular,depth) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
        # A real even-grid Nyquist coefficient multiplies cos(m theta);
        # taking the real part after angular differentiation implements this convention.
        E=phase*(1j*m)**angular;coeff=radial_value(target.l[inside],depth)
        values[inside,:,k]=np.einsum('uf,lfc->luc',E,coeff,optimize=True).real
    return values


def main():
    import sys,time
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    grids=[]
    summary=json.loads((root/'summary.json').read_text())
    with np.load(root/'actual-polar-point-world-and-comparison.npz',allow_pickle=False) as d:pole=true_polar_jets(d,summary)
    for j in cfg['grid_ids']:
        with np.load(root/f'parent-physical-orthogonal-four-generator-field-{j}.npz',allow_pickle=False) as d:
            data={k:np.asarray(d[k]) for k in d.files}
        if str(data['pair'])!=cfg['actual_joint_state_sha256']:raise ValueError('world/comparison mismatch')
        grids.append(Relative(data,cfg['radial_controls'],cfg['angular_controls'],pole,cfg['polar_release_arclength']))
    main_id=cfg['source_grid_position'];model=grids[main_id];p0=np.zeros(model.sz)
    for g in grids:
        raw,_=g.actual(p0)
        if not np.array_equal(raw,g.W):raise ArithmeticError('zero changes the original physical six jets')
    base=[g.energy(p0,True)[0] for g in grids]
    def emit(tag,val):print(tag,json.dumps(val,allow_nan=False),flush=True)
    emit('SAME_PAIRED_WORLD_ZERO_CHANGE',base)
    rng=np.random.default_rng(713);v=rng.standard_normal(model.sz);v/=np.linalg.norm(v)
    tst=1.7e-5*rng.standard_normal(model.sz)
    c,grad=model.energy(tst);der=float(grad@v);err=[]
    for eps in (1e-4,3e-5,1e-5):
        dp=(model.energy(tst+eps*v)[0]-model.energy(tst-eps*v)[0])/(2*eps)
        err.append(dict(step=eps,adjoint=der,centered=dp,absolute=abs(dp-der)))
    emit('ACTUAL_RELATIVE_POSITION_GRADIENT',err)
    if min(k['absolute'] for k in err)>2e-7*max(1.,abs(der)):raise ArithmeticError('relative physical gradient audit')
    probe=model.actual(tst)[0]-model.W-model.polar@tst[model.nframe:].reshape(2,3);reproduced=continuous_correction(model,probe,model)
    slot_errors=np.max(np.abs(probe-reproduced),axis=(0,1,3))
    emit('ONE_POSITION_FUNCTION_INTERPOLATION',dict(six_slot_errors=slot_errors.tolist()))
    if np.max(slot_errors)>2e-8:raise ArithmeticError('position jet chart has inconsistent mixed derivatives')
    base_e=model.energy(p0)[0];best=p0.copy();bestscore=base_e;history=[];started=time.monotonic()
    def score(x):
        row=model.energy(x);return row[0]/base_e,row[1]/base_e
    def checkpoint(x):
        nonlocal best,bestscore
        W,_=model.actual(x);pole_coeff=x[model.nframe:].reshape(2,3);delta=W-model.W-model.polar@pole_coeff
        records=[]
        for j,g in enumerate(grids):
            ww=W if j==main_id else g.W+continuous_correction(model,delta,g)+g.polar@pole_coeff
            row=g.energy(x,True,supplied=ww)[0]
            records.append(row)
        val=model.energy(x)[0]
        # Only retain a candidate improving both global sampled measures on
        # all three grids. Keep rejected proposals and their reasons in the log.
        guard=all(row['peak_gram']<=old['peak_gram']+5e-11 and
                  row['focal']<=max(1.,old['focal'])+5e-10 and
                  row['support']>0. and row['point']<=max(old['point'],0.)+5e-9
                  for row,old in zip(records,base))
        accepted=val<bestscore and guard
        history.append(dict(step=len(history)+1,objective=val,guard=guard,accepted=accepted,reports=records))
        emit('TRUE_SAME_FUNCTION_PHYSICAL_PROPOSAL',history[-1])
        if accepted:
            best=x.copy();bestscore=val
            np.savez_compressed(out/'actual-relative-physical-correction.npz',coefficients=best,
                primary_angular=model.d['material_angle'],primary_radial=model.l,
                polar_coefficient=pole_coeff,polar_cutoff=cfg['polar_release_arclength'],
                delta_position_and_two_radial_traces=delta[:,:,[0,2,5]],
                pair=cfg['actual_joint_state_sha256'],source_world=model.d['source_world'],
                source_comparison=model.d['source_comparison'])
        (out/'summary.json').write_text(json.dumps(dict(parent=cfg['actual_joint_state_sha256'],
              base=base,gradient_audit=err,primary_grid=main_id,history=history,accepted_objective=bestscore),indent=2))
    result=minimize(score,p0,jac=True,method='L-BFGS-B',bounds=[(-cfg['maximum_control'],cfg['maximum_control'])]*model.sz,
                    callback=checkpoint,options=dict(maxiter=cfg['maximum_iterations'],maxls=18,ftol=1e-13,gtol=2e-9))
    # A genuine damped physical trial can differ from the unconstrained training
    # minimum. Test the original search ray only if every acceptance failed.
    if np.array_equal(best,p0):
        for n in range(1,11):
            checkpoint(result.x/(2**n))
            if not np.array_equal(best,p0):break
    emit('FINAL_RELATIVE_PHYSICAL_WORLD',dict(time=time.monotonic()-started,iterations=int(result.nit),
             message=str(result.message),best=bestscore,baseline=base_e,accepted=int(sum(k['accepted'] for k in history))))
    (out/'run.json').write_text(json.dumps(dict(pair=cfg['actual_joint_state_sha256'],
             iterations=int(result.nit),status=str(result.message),best_objective=bestscore,baseline=base_e,
             accepted=int(sum(k['accepted'] for k in history))),indent=2))


if __name__=='__main__':main()
