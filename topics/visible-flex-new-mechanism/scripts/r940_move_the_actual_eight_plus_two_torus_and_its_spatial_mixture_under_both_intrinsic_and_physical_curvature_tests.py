"""Restart only from the returned eight plus two torus and jointly vary the actual world and common metric."""
from pathlib import Path
import json
import time
import math
import numpy as np
from scipy import sparse
from scipy.interpolate import BSpline
import clarabel
import r940_join_nonharmonic_mark_fixed_material_maps_and_trace_free_local_world_shears_on_the_actual_eight_step_torus as film
import r940_compute_curvature_of_spatially_weighted_actual_phase_metrics_with_only_the_world_two_jets as curve
phys,atlas=film.phys,film.atlas
RAD=phys.R;CURVE=1/RAD**2
NX,NY=5,4
BASIS=BSpline.basis_element(np.arange(7.),extrapolate=False)
NCTRL=NX*NY;NT=9;D=film.NW;NW=NT*D


def basis(p):
    def one(x,n):
        v=x*n;k=np.floor(v).astype(int)
        j=k[:,None]+np.arange(-2,4);a=v[:,None]-j+3
        out=[]
        for d in range(3):
            v=np.nan_to_num(BASIS(a,nu=d),nan=0.)*n**d
            # Fewer than six knots are allowed: duplicate periodic columns add.
            z=np.zeros((len(x),n));np.add.at(z,(np.broadcast_to(np.arange(len(x))[:,None],j.shape),j%n),v);out.append(z)
        return out
    A=one(p[:,0],NX);B=one(p[:,1],NY)
    return np.stack([(A[i][:,:,None]*B[j][:,None,:]).reshape(len(p),-1)
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1)


def full_reference(st,c,p,deriv):
    mat=st.film.material
    f,d=mat.values(p);m=c[D:].reshape(-1,2)
    raw,g=mat.raw(p);freq=np.tile(mat.freq,(2,1))
    hh=-raw[:,:,None,None]*freq[None,:,:,None]*freq[None,:,None,:]
    hh-=hh[:,mat.j,None,:,:]*(mat.d/mat.d[mat.j])[None,:,None,None]
    J=np.eye(2)+np.einsum('pki,ka->pia',d,m,optimize=True)
    J2=np.einsum('pkij,ka->pija',hh,m,optimize=True)
    xy,dU,err=atlas.inverse(st.chart,p+f@m+st.shift)
    U2=film.frame_second(st.chart,xy);Uinv=np.linalg.inv(dU);A=J@Uinv
    X,V=st.world(c,xy,deriv)
    def transform(w):
        T=Uinv@w[:,1:3];t=J@T
        w2=w[:,[3,4,4,5]].reshape(-1,2,2,3)-np.einsum('pijk,pka->pija',U2,T,optimize=True)
        z=np.einsum('pir,pjs,prsa->pija',A,A,w2,optimize=True)+np.einsum('pijk,pka->pija',J2,T,optimize=True)
        return np.concatenate([w[:,0,None],t,z[:,[0,0,1],[0,1,1]]],axis=1)
    q=transform(X)
    if not deriv:return q,None
    dv=np.stack([transform(V[:,:,:,k]) for k in range(D)])
    return q,dv


def measure(states,coef,wtab,p,der=False):
    bs=basis(p);w=np.einsum('prk,kt->tpr',bs,wtab,optimize=True)
    nine=np.rint(np.linspace(0,len(states)-1,NT)).astype(int);X=[];dX=[];G=[]
    for st in states:
        c=st.b@coef;z,d=full_reference(st,c,p,der)
        X.append(z);G.append(z[:,1:3]@z[:,1:3].swapaxes(-2,-1))
        if der:dX.append(d)
    X=np.asarray(X);G=np.asarray(G);H,K,grad,values,cols=curve.mixture(X[nine],w)
    L=np.linalg.cholesky(H);B=np.linalg.inv(L);E,R=np.linalg.eigh(B[None]@G@B.swapaxes(-1,-2)[None])
    logs=np.log(E);key=np.unravel_index(abs(logs).argmax(),logs.shape)
    area=np.sqrt(np.linalg.det(H));pos=np.mean(np.maximum(K,0)*area);neg=np.mean(np.maximum(-K,0)*area)
    m=states[0].film.mk
    marks=[full_reference(states[j],states[j].b@coef,m,False)[0] for j in (0,-1)]
    d=np.linalg.norm(marks[1][1,0]-marks[1][0,0])-np.linalg.norm(marks[0][1,0]-marks[0][0,0])
    diag=dict(K=[float(K.min()),float(K.max())],pos=float(pos),neg=float(neg),area=float(area.mean()),
        log=float(abs(logs).max()),relative=float(abs(E-1).max()),rms=float(np.sqrt(np.mean(logs**2))),
        worst=[states[key[0]].h,*p[key[1]].tolist(),key[2].item()],marks=float(d/2),
        badK_site=p[np.argmax(abs(K))].tolist())
    if not der:return diag
    if len(states)!=NT:raise ValueError('the physical linearization uses its nine actual knot surfaces')
    # M is a real quadratic function of the full jet. Its imaginary part at X+iV
    # gives exactly the full directional derivative without a small step subtraction.
    md=[];dG=[]
    for j in range(NT):
        dcol=curve.columns(X[j][None].astype(complex)+1j*dX[j]).imag
        dm=np.einsum('apri,pr->pia',dcol,w[j],optimize=True);md.append(dm)
        dG.append(dcol[:,:,0,:3].transpose(1,2,0))
    md=np.asarray(md);dG=np.asarray(dG)
    # Output shape material by ten scalar components by every physical or weight control.
    dw=np.einsum('tpri,prk->pikt',cols,bs,optimize=True).reshape(len(p),10,-1)
    dm=np.concatenate((md.transpose(1,2,0,3).reshape(len(p),10,-1),dw),axis=-1)
    dK=np.einsum('pi,pid->pd',grad,dm,optimize=True)
    return diag,(H,K,G,X,bs,w,cols,grad,E,R,B,area,dK,dm[:,0:3],dG,dX)


def geometry(states,coef,level):
    n,m=level;return film.geo(states,coef,n,m)


def step(states,coef,wp,p,packet,allowance):
    H,K,G,X,bs,w,cols,grad,E,R,B,area,dK,dH,dG,dX=packet;N=NW+NCTRL*NT; rows=[];upper=[]
    def append(x,b):rows.append(np.atleast_2d(x));upper.append(np.atleast_1d(b))
    for t in range(NT):
        for j in range(2):
            l=np.log(E[t,:,j]);ids=np.argsort(abs(l))[-min(80,len(p)):]
            for i in ids:
                z=B[i].T@R[t,i,:,j];dual=np.array([z[0]**2,2*z[0]*z[1],z[1]**2]);sg=np.sign(l[i])
                load=-(dual@dH[i]);load[t*D:(t+1)*D]+=(dual@dG[t,i])/E[t,i,j]
                append(np.r_[sg*load,-1.,0.],-abs(l[i]))
    for sg in (-1.,1.):
        ids=np.argsort(sg*K)[-min(200,len(p)):]
        append(np.column_stack([sg*dK[ids],np.zeros(len(ids)),-np.ones(len(ids))]),CURVE*.995-sg*K[ids])
    mask=(K>0)*area;inv=np.linalg.inv(H)
    trace=np.stack([inv[:,0,0],2*inv[:,0,1],inv[:,1,1]],axis=1)
    dkarea=np.mean(mask[:,None]*(dK+.5*K[:,None]*np.einsum('pi,pid->pd',trace,dH)),axis=0)
    append(np.r_[-dkarea,0.,-1.],np.mean(K*mask)-4*np.pi-.15)
    gj,gb=film.contact_jac(states,coef)
    gj=gj.reshape(len(gj),NT,-1)[:,:,:D].reshape(len(gj),NW)
    append(np.column_stack([gj,np.zeros((len(gj),N+2-NW))]),gb)
    M=sparse.csr_matrix(np.concatenate(rows));b=np.concatenate(upper)
    # The control net is a partition of unity at every actual material point.
    Aeq=sparse.hstack([sparse.csr_matrix((NCTRL,NW)),sparse.kron(sparse.eye(NCTRL),np.ones((1,NT))),sparse.csr_matrix((NCTRL,2))],format='csc')
    lim=np.r_[np.full(NW,.005),np.full(NCTRL*NT,.10),1.,5.]
    neg=lim.copy();neg[NW:N]=np.minimum(neg[NW:N],wp.ravel()-.0001);neg[-2:]=0.
    eye=sparse.eye(N+2,format='csc')
    A=sparse.vstack([Aeq,M,eye,-eye],format='csc')
    rhs=np.r_[np.zeros(NCTRL),b,lim,neg]
    obj=np.r_[np.zeros(N),1.,allowance]
    reg=np.r_[np.full(NW,10.),np.full(NCTRL*NT,.02),.00001,.0001]
    opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_iter=100
    z=clarabel.DefaultSolver(sparse.diags(reg,format='csc'),obj,A,rhs,[clarabel.ZeroConeT(NCTRL),
        clarabel.NonnegativeConeT(len(rhs)-NCTRL)],opt).solve()
    if str(z.status) not in ('Solved','AlmostSolved'):return None,None,dict(status=str(z.status))
    a=np.array(z.x)
    return a[:NW].reshape(NT,D),a[NW:N].reshape(NCTRL,NT),dict(status=str(z.status),log=float(a[-2]),estimated_K_slack=float(a[-1]),constraints=len(rhs))


def main():
    tic=time.monotonic();mov=film.Film();start=np.load(next(Path('double').rglob('actual-anchored-material-and-anisotropic-world-coefficients.npz')))['controls']
    coef=start.copy();wtab=np.full((NCTRL,NT),1/NT)
    s=[film.State(mov,i/8) for i in range(9)];hold=[s[i//2] if i%2==0 else film.State(mov,i/16) for i in range(17)]
    p=phys.grid(43,25).reshape(-1,2);ph=(phys.grid(71,37).reshape(-1,2)+[.211/71,.417/37])%1
    finite=measure(hold,coef,wtab,ph);initial=finite.copy();g0=geometry(hold,coef,(65,35));gg=g0;history=[];audit=None
    for it in range(6):
        x=np.unique(np.vstack([p,finite['badK_site'],finite['worst'][1:3]]),axis=0)
        now,pack=measure(s,coef,wtab,x,True)
        if audit is None:
            ids=np.arange(0,min(29,len(x)));X=pack[3][:,ids];w=pack[5][:,ids]
            rnd=np.random.default_rng(8459);dw=rnd.standard_normal(w.shape)*.006;dw-=dw.mean(0)
            dx=np.stack([np.einsum('apij,a->pij',v[:,ids],rnd.standard_normal(D)*.0003) for v in pack[-1]])
            audit=curve.diagnostics(X,w,dw,dx)
        penalty=.25 if max(abs(np.asarray(finite['K'])))>CURVE+.03 else .04
        vx,vw,ci=step(s,coef,wtab,x,pack,penalty);row=dict(index=it,proposal=ci,accepted=False,prices=[])
        if vx is None:history.append(row);break
        def cost(rec):return rec['log']+penalty*max(0.,max(abs(np.asarray(rec['K'])))-CURVE,min(0.,rec['pos']-4*np.pi)*(-1))
        for alpha in (1.,.5,.25,.125,.0625,.03125,.015625):
            cc=coef.copy();cc[:,:D]+=alpha*vx;ww=wtab+alpha*vw
            if ww.min()<0 or abs(ww.sum(1)-1).max()>3e-8:raise ArithmeticError('lost positive weight partition')
            ww=ww/ww.sum(1)[:,None]
            train=measure(s,cc,ww,x)
            if cost(train)>=cost(now)-1e-7:row['prices'].append([alpha,'train',train]);continue
            hh=measure(hold,cc,ww,ph)
            if cost(hh)>=cost(finite)-1e-6 or hh['log']>finite['log']+.004 or hh['marks']<.3*phys.D_MAX+.003:
                row['prices'].append([alpha,'held',hh]);continue
            ge=geometry(hold,cc,(65,35))
            if min(ge['minimum'])<phys.R+1.5e-5 or ge['diameters'][0]>phys.D_MAX:
                row['prices'].append([alpha,'shape',ge]);continue
            coef=cc;wtab=ww;finite=hh;gg=ge;row['accepted']=True;row['prices'].append([alpha,'accepted',hh,ge]);break
        history.append(row);print('TRUE MIXTURE AND SIX',it,row['accepted'],finite,flush=True)
        np.savez_compressed('actual-periodic-physical-fields-and-spatial-phase-partition.npz',controls=coef,weights=wtab,shape=[NX,NY])
        Path('whole-mixture-curvature-and-world-history.json').write_text(json.dumps(history))
        if not row['accepted']:break
    full=[hold[j//2] if j%2==0 else film.State(mov,j/32) for j in range(33)]
    final=measure(full,coef,wtab,(phys.grid(101,55).reshape(-1,2)+[.13/101,.37/55])%1)
    geom=geometry(full,coef,(91,47));out=dict(accepted=sum(e['accepted'] for e in history),start=initial,
        held=finite,independent=final,geometry=geom,derivative_audit=audit,minimum_weight=float(wtab.min()),
        max_world_change=float(abs(coef[:,:D]-start[:,:D]).max()),whole_partition_sum_error=float(abs(wtab.sum(1)-1).max()),
        seconds=time.monotonic()-tic)
    Path('actual-intrinsic-curvature-and-all-time-world-tensors.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
