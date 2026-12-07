"""A whole doubly periodic Cartesian boundary-value fit. Both spatial periods are exact in the representation."""
import json,time
from pathlib import Path
import numpy as np
import scipy.sparse as sp
from scipy.spatial import cKDTree
import clarabel
import rolled as M

RR=.992
def angles(A,B):
    '''Angle and radius including their two derivatives in the actual material coordinates.'''
    a,b=A[:,0],B[:,0];r=np.hypot(a,b);D=r*r;at=np.empty_like(A);rt=np.empty_like(A)
    at[:,0]=np.arctan2(b,a);rt[:,0]=r
    for i in (1,2):
        at[:,i]=(a*B[:,i]-b*A[:,i])/D;rt[:,i]=(a*A[:,i]+b*B[:,i])/r
    for z,i,j in ((3,1,1),(4,1,2),(5,2,2)):
        at[:,z]=(a*B[:,z]-b*A[:,z]+A[:,j]*B[:,i]-B[:,j]*A[:,i]-at[:,i]*2*r*rt[:,j])/D
        rt[:,z]=(A[:,i]*A[:,j]+B[:,i]*B[:,j]+a*A[:,z]+b*B[:,z]-rt[:,i]*rt[:,j])/r
    return at,rt
def basis(W):
    ang,rad=angles(W[:,:,0],W[:,:,1]);rad[:,0]-=2.28
    mer,dist=angles(rad,W[:,:,2]);modes=[(k,m) for k in range(3) for m in range(-4,5) if k>0 or m>0]
    F=[];q0=np.zeros_like(ang);q0[:,0]=1.;F.append(q0)
    for k,m in modes:
        h=k*ang+m*mer;eta=(1+k*k+m*m)**-.5
        for typ in (0,1):
            V=np.empty_like(h);c=(np.cos if typ==0 else np.sin)(h[:,0]);d=(-np.sin(h[:,0]) if typ==0 else np.cos(h[:,0]))
            V[:,0]=c;V[:,1:3]=d[:,None]*h[:,1:3]
            for z,i,j in ((3,1,1),(4,1,2),(5,2,2)):V[:,z]=d*h[:,z]-c*h[:,i]*h[:,j]
            F.append(eta*V)
    bd=np.stack(F,axis=-1)
    assert min(dist[:,0])>.55
    return bd
def grid(n,m,shift):
    v,u=M.layout(n,m,shift);v1=np.unique(v);u1=np.unique(u)
    v1=np.unique(np.r_[v1,0.]);u1=np.unique(np.r_[u1,M.f.L/4,3*M.f.L/4])
    vv,uu=np.meshgrid(v1,u1,indexing='ij');W,N,s=M.f.whole_initial(vv,uu)
    def weight(x,per):return (np.mod(np.roll(x,-1)-x,per)+np.mod(x-np.roll(x,1),per))/2
    weight0=weight(v1,M.V)[:,None]*weight(u1,M.f.L)[None,:]*s;weight0/=weight0.mean()
    ids=np.arange(vv.size).reshape(vv.shape);mids=[ids[0,np.argmin(abs(u1-l))] for l in (M.f.L/4,3*M.f.L/4)]
    iv=np.unique([np.argmin(abs(v1-x)) for x in np.arange(n)*M.V/n]);iu=np.unique([np.argmin(abs(u1-x)) for x in np.arange(m)*M.f.L/m])
    cloud=ids[iv[:,None],iu[None,:]].ravel()
    return vv.ravel(),uu.ravel(),s.ravel(),weight0.ravel(),mids,cloud
def field(t,gr):
    v,u,s,w,mi,cl=gr;W,N=M.native(t,v,u);b=basis(W)
    return W,b
def dot(a,b):return np.sum(a*b,axis=-1)
def vecmat(a,b):return (a[:,:,None]*b[:,None,:]).reshape(len(a),-1)
def evalstate(t,gr,wb,co,jac=False):
    v,u,s,wt,marks,cl=gr;W,b=wb;Y=W+np.einsum('nsk,kd->nsd',b,co);x=Y[:,0]
    T=Y[:,1:3].copy();T[:,0]/=s[:,None]
    B=b[:,1:3].copy();B[:,0]/=s[:,None]
    HH=Y[:,3:].copy();HH[:,0]/=s[:,None]**2;HH[:,1]/=s[:,None]
    BH=b[:,3:].copy();BH[:,0]/=s[:,None]**2;BH[:,1]/=s[:,None]
    cr=-np.cross(T[:,0],T[:,1]);size=np.linalg.norm(cr,axis=1)
    if np.min(size)<1e-4:raise ArithmeticError('immersion')
    N=cr/size[:,None];G=T@T.swapaxes(-1,-2);ii=-np.einsum('ni,nji->nj',N,HH)
    II=ii[:,[0,1,1,2]].reshape(-1,2,2);ev,evec=np.linalg.eigh(G)
    if ev.min()<1e-8:raise ArithmeticError('small metric eigenvalue')
    log=np.log(ev);loss=float(np.sum(wt[:,None]*(log**2+.25*log**4))/(2*len(wt)))
    ig=np.linalg.inv(G);general=np.linalg.eigvals(ig@II).real
    data=dict(loss=loss,logpeak=float(abs(log).max()),gpeak=float(abs(ev-1).max()),spectrum=[float(ev.min()),float(ev.max())],kurv=float(abs(general).max()))
    Ab=[];bb=[];pen=[]
    def push(vals,rows,cap=None):
        vals=np.atleast_1d(vals);pen.append(float(np.min(vals)) if len(vals) else 1.)
        if not jac:return
        if rows is None or not len(rows):return
        Ab.append(rows);bb.extend(vals.tolist())
    if jac:
        weights=np.sqrt(wt[:,None]*(1+.5*log**2))
        U=np.einsum('nij,nik->njk',evec,T);V=np.einsum('nij,nik->njk',evec,B);J=[];rhs=[]
        for h in (0,1):
            J.append((2*weights[:,h]/ev[:,h])[:,None]*vecmat(V[:,h],U[:,h]));rhs.append(weights[:,h]*log[:,h])
        de=ev[:,1]-ev[:,0];di=np.divide(log[:,1]-log[:,0],de,out=1/ev[:,0],where=de>1e-10)
        J.append(np.sqrt(2*wt)[:,None]*di[:,None]*(vecmat(V[:,0],U[:,1])+vecmat(V[:,1],U[:,0])));rhs.append(np.zeros(len(s)))
        J=np.vstack(J);rhs=np.concatenate(rhs)
    for sign in (-1,1):
        e,vv=np.linalg.eigh(G+sign*RR*II);ix=np.flatnonzero(e[:,0]<.25)
        if len(ix)>235:ix=ix[np.argsort(e[ix,0])[:235]]
        rows=None
        if jac and len(ix):
            z=vv[ix,:,0];z1,z2=z.T
            tk=z1[:,None]*T[ix,0]+z2[:,None]*T[ix,1];bk=z1[:,None]*B[ix,0]+z2[:,None]*B[ix,1]
            c=np.stack([z1*z1,2*z1*z2,z2*z2],axis=-1);acc=np.einsum('ni,nij->nj',c,HH[ix]);ab=np.einsum('ni,nij->nj',c,BH[ix])
            ids=np.einsum('nij,njk,nk->ni',ig[ix],T[ix],acc)
            HB=np.einsum('ni,nij->nj',ids,B[ix])-ab
            rows=2*vecmat(bk,tk)+sign*RR*vecmat(HB,N[ix])
        push(e[ix,0],rows)
    def normal_derivative(i,d):
        v=np.einsum('nij,njk,nk->ni',ig[i],T[i],d)
        return -vecmat(np.einsum('ni,nik->nk',v,B[i]),N[i])
    # All points of the held cloud are tested against their nearby ordinary and opposing centers.
    tree=cKDTree(x[cl]);ball_min=1.
    for h in (-1,1,2):
        centers=x[cl]+(RR if h==2 else h*RR)*N[cl]
        tr=cKDTree(x[cl]-RR*N[cl]) if h==2 else tree
        _,js=tr.query(centers,k=6);ip=np.repeat(cl,js.shape[1]);iq=cl[js.ravel()]
        dd=x[iq]-x[ip];ls=dot(dd,dd);ok=ls>.06**2;ip=ip[ok];iq=iq[ok];ls=ls[ok];dd=dd[ok]
        if h==2:
            ray=dd-RR*(N[iq]+N[ip]);raw=dot(ray,ray)-4*RR**2
        else:
            ray=dd-h*RR*N[ip];raw=ls-2*h*RR*dot(N[ip],dd)
        val=raw/ls;ball_min=min(ball_min,float(np.min(val)))
        i=np.flatnonzero(val<.16)
        if len(i)>115:i=i[np.argsort(val[i])[:115]]
        rows=None
        if jac and len(i):
            q,p=iq[i],ip[i];rows=2*vecmat(b[q,0]-b[p,0],ray[i])
            if h==2:rows-=2*RR*(normal_derivative(p,ray[i])+normal_derivative(q,ray[i]))
            else:rows-=2*h*RR*normal_derivative(p,dd[i])
            rows/=ls[i,None]
        push(val[i],rows)
    dist=np.linalg.norm(x[marks[1]]-x[marks[0]]);data['pole_chord']=float(dist);data['ball_min']=ball_min
    if t==1.:
        mp,mq=marks;z=x[mq]-x[mp];mx=2*4.18765550-.6*9.90337
        push([mx-dist],-vecmat((b[mq,0]-b[mp,0])[None],(z/dist)[None]) if jac else None)
        direction=np.array([.73,0,.68345]);direction/=np.linalg.norm(direction)
        a=int(np.argmax(x@direction));c=int(np.argmin(x@direction));w0=float((x[a]-x[c])@direction)
        data['certified_direction_sample_width']=w0
        push([w0-10.20],vecmat((b[a,0]-b[c,0])[None],direction[None]) if jac else None)
    data['all_active_min']=min(pen)
    if jac:
        return data,J,rhs,np.vstack(Ab) if Ab else np.zeros((0,co.size)),np.array(bb)
    return data,Y,N

def qp(J,r,A,b,trust):
    h=J.T@J/len(r);g=J.T@r/len(r);n=len(g);h+=(.0008+trust*.0002)*np.eye(n)
    M=np.vstack([-A,np.eye(n),-np.eye(n)]);rhs=np.r_[np.maximum(b,0)*.95+1e-10,np.full(2*n,trust)]
    sett=clarabel.DefaultSettings();sett.verbose=False;sett.max_iter=130;sett.tol_feas=2e-8;sett.tol_gap_abs=1e-8;sett.tol_gap_rel=1e-8
    so=clarabel.DefaultSolver(sp.triu(sp.csc_matrix(h)).tocsc(),g,sp.csc_matrix(M),rhs,[clarabel.NonnegativeConeT(len(rhs))],sett).solve()
    if str(so.status) not in ('Solved','AlmostSolved'):return None,str(so.status),None
    z=np.asarray(so.x);return z,str(so.status),float(np.max(M@z-rhs))
def check_derivative(gr,wb,c):
    rng=np.random.default_rng(12570);d=rng.normal(size=c.shape);d/=np.linalg.norm(d)
    h=1e-6;t=.39
    base,J,r,A,b=evalstate(t,gr,wb,c,True)
    plus=evalstate(t,gr,wb,c+h*d)[0]['loss'];minus=evalstate(t,gr,wb,c-h*d)[0]['loss']
    exact=float(r@(J@d.ravel())/len(gr[0]));fd=float((plus-minus)/(2*h))
    assert abs(exact-fd)<1e-6,(exact,fd)
    return dict(exact=exact,centered=fd,absolute_error=abs(exact-fd))
def main():
    tic=time.monotonic();out=Path('result');out.mkdir(exist_ok=True)
    tr=grid(27,48,.37);hld=grid(51,83,.17);timebank=np.linspace(0,1,9)
    w0,b0=field(0.,tr);z0=np.zeros((b0.shape[-1],3));coef=[z0];reports=[]
    fd=check_derivative(tr,field(.39,tr),z0);print('REAL_METRIC_DIRECTION',fd,flush=True)
    for j,t in enumerate(timebank[1:],1):
        w=field(t,tr);c=np.zeros_like(z0);baseline=evalstate(t,tr,w,c)[0]
        warm=evalstate(t,tr,w,coef[-1])[0]
        if warm['all_active_min']>=-2e-7 and warm['loss']<baseline['loss']:c=coef[-1].copy()
        trace=[]
        for it in range(6):
            old,J,r,A,b=evalstate(t,tr,w,c,True)
            dz,status,raw=qp(J,r,A,b,.065 if it<3 else .09)
            took=0
            if dz is not None:
                for a in [1.,.65,.38,.22,.12,.06,.025,.01,.004]:
                    try:q=evalstate(t,tr,w,c+a*dz.reshape(c.shape))[0]
                    except ArithmeticError:continue
                    if q['all_active_min']>=-8e-7 and q['loss']<old['loss']-1e-9 and q['logpeak']<=old['logpeak']+.003:
                        took=a;c+=a*dz.reshape(c.shape);break
            trace.append(dict(iter=it,old=old,solver=status,linear_max_violation=raw,step=took))
            if not took:break
        coef.append(c);after=evalstate(t,tr,w,c)[0]
        reports.append(dict(t=float(t),train_before=baseline,train_after=after,trace=trace))
        print('PERIODIC_TORUS_NEWTON_STAGE',j,baseline,after,[(x['solver'],x['step']) for x in trace],flush=True)
    coef=np.array(coef);W=[];N=[];states=[]
    for j,t in enumerate(np.linspace(0,1,33)):
        ib=min(j//4,7);a=j/4-ib;h=a**3*(10-15*a+6*a*a);c=(1-h)*coef[ib]+h*coef[ib+1]
        w=field(t,hld);bb=evalstate(t,hld,w,z0)[0];q,Y,Nn=evalstate(t,hld,w,c)
        states.append(dict(t=float(t),baseline=bb,actual=q))
        if j%4==0:W.append(Y[::5]);N.append(Nn[::5])
    np.savez_compressed(out/'periodic-torus-actual-family-and-world-coefficients.npz',coefficients=coef,t=timebank,v=hld[0][::5],u=hld[1][::5],six=np.array(W),normal=np.array(N))
    rep=dict(derivative=fd,time=timebank.tolist(),training=reports,independent=states,runtime=time.monotonic()-tic,physical_radius=RR)
    (out/'summary.json').write_text(json.dumps(rep,indent=2)+'\n')
    print('ACTUAL_DOUBLY_PERIODIC_TORUS_COMMON_METRIC',json.dumps(dict(
        training_steps=sum(x['step']>0 for q in reports for x in q['trace']),
        independent_peak=[max(q[h]['gpeak'] for q in states) for h in ('baseline','actual')],
        independent_log_peak=[max(q[h]['logpeak'] for q in states) for h in ('baseline','actual')],
        independent_loss=[float(np.mean([q[h]['loss'] for q in states])) for h in ('baseline','actual')],
        independent_geometry_min=min(q['actual']['all_active_min'] for q in states),terminal=states[-1],
        runtime=rep['runtime'])),flush=True)
if __name__=='__main__':main()
