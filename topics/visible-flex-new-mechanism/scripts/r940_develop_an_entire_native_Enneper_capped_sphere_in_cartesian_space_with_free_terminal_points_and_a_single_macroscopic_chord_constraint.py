"""Global Cartesian phase and strain on a specific closed initial sphere with its whole hard donor."""
import json,math,subprocess,time
from fractions import Fraction
from pathlib import Path
import numpy as np
from scipy import sparse
from scipy.sparse.linalg import lsmr
from scipy.spatial import cKDTree
import core
import finer
Q=25*2**18
R=.435
D=4.346151


def norm(a):
    return np.linalg.norm(a,axis=-1)


def register(out):
    bank=np.load(next(Path('source').rglob('true-new-physical-source-integers.npz')))
    surf=np.load(next(Path('stations').rglob('complete-post-insertion-actual-cap.npz')))['surface']
    if surf.ndim!=2 or surf.shape[1]!=3:raise ValueError('wrong saved physical surface')
    with open('sites','w') as f:
        f.write(f"{len(bank['A'])} {int(bank['nh'])} {Q} {Q//2} {int(bank['e'])} {int(bank['v'])} {int(bank['eta'])}\n")
        np.savetxt(f,bank['A'],fmt='%d')
    fine=finer.makefine(Fraction(43,40)+Fraction(1,10**9),int(bank['eta']),352,1024)
    names=np.arange(len(surf))
    with open('queries','w') as f:
        f.write(str(len(surf))+'\n');np.savetxt(f,np.c_[names,np.rint(surf*Q).astype(np.int64)],fmt='%d')
    subprocess.run(['./whole','sites','fine-reflected-hard.txt','queries',str(out/'all-material-brackets.txt')],check=True)
    row=np.loadtxt(out/'all-material-brackets.txt',dtype=np.int64)
    if len(row)!=len(surf):raise ArithmeticError('lost a surface registration')
    x=row[:,1:4]/Q;n=row[:,4:7].astype(float);ln=norm(n);n/=ln[:,None]
    dx=row[:,7]/Q;dn=2*row[:,8]/np.maximum(1,row[:,9])
    return x,n,dx,dn


def stats(Y,T):
    g=T@T.transpose(0,2,1);e=np.linalg.eigvalsh(g);err=np.max(abs(e-1),axis=1)
    normal=np.cross(T[:,0],T[:,1]);area=norm(normal);normal/=np.maximum(area,1e-30)[:,None]
    return dict(maximum=float(err.max()),rms=float(np.sqrt(np.mean(err**2))),p95=float(np.quantile(err,.95)),
                minimum_area=float(area.min()),maximum_area=float(area.max()),worst=int(err.argmax())),normal,err


def sparse_data(grad):
    n=len(grad);i,j=np.where(np.max(np.abs(grad),axis=1)>1e-15)
    return i,j,grad[i,:,j]


def rows(T,du,index,ds,weights):
    a,b=T[:,0],T[:,1];i,j=index
    values=(ds[:,0,None]*a[i],(ds[:,0,None]*b[i]+ds[:,1,None]*a[i])/np.sqrt(2),ds[:,1,None]*b[i])
    col=3*j[:,None]+np.arange(3);nr=len(T)
    blocks=[]
    for v in values:
        blocks.append(sparse.csr_matrix(((v*weights[i,None]).ravel(),(np.repeat(i,3),col.ravel())),shape=(nr,du*3)))
    return sparse.vstack(blocks,format='csr')


def fit(B,grad,base,bt,initial,goal,world_targets,tag):
    i,j,ds=sparse_data(grad);nc=B.shape[1];N=len(B);c=initial.copy();records=[]
    def eval(c):
        y=base+B@c;t=bt+np.einsum('nik,kj->nij',grad,c)
        g=t@t.transpose(0,2,1);res=np.stack((.5*(g[:,0,0]-1),g[:,0,1]/np.sqrt(2),.5*(g[:,1,1]-1)),axis=1)
        dist=norm(y[-1]-y[-2]);ex=max(0.,dist-goal)
        # The initial two marks can move in all six world directions. The
        # objective only strongly penalizes failure of a single terminal chord.
        energy=float(np.mean(np.sum(res**2,axis=1))+6*ex**2)
        return y,t,res,dist,energy
    for it in range(15):
        y,t,res,d,energy=eval(c);size=norm(res)
        w=np.ones(N)/np.sqrt(N)
        M=rows(t,nc,(i,j),ds,w)
        rhs=-(res*w[:,None]).T.ravel()
        unit=(y[-1]-y[-2])/max(d,1e-12)
        if d>goal-1e-4:
            ca=np.sqrt(6.)*((B[-1]-B[-2])[:,None]*unit[None,:]).ravel()[None,:]
            M=sparse.vstack([M,sparse.csr_matrix(ca)],format='csr');rhs=np.r_[rhs,-np.sqrt(6.)*max(0.,d-goal)]
        # Two initial steps may use tiny soft position guidance. No normal,
        # absolute endpoint coordinate, or rim velocity outside the true hard
        # donor is fixed by the solve.
        if it<2 and world_targets is not None:
            weak=.00015
            G=sparse.kron(sparse.csr_matrix(B[-2:]),sparse.eye(3,format='csr'),format='csr')
            M=sparse.vstack([M,weak*G],format='csr');rhs=np.r_[rhs,weak*(world_targets-y[-2:]).ravel()]
        diag=np.sqrt(np.asarray(M.multiply(M).sum(axis=0)).ravel()+2e-8)
        fit=lsmr(M@sparse.diags(1/diag),rhs,damp=.014,atol=2e-7,btol=2e-7,maxiter=145)
        direction=(fit[0]/diag).reshape(nc,3);ratio=1.;accepted=False
        for cap in range(14):
            cc=c+ratio*direction;yyy,tt,rr,dd,en=eval(cc)
            if en<energy-1e-14:
                c=cc;accepted=True;break
            ratio*=.5
        records.append([it,energy,float(d),float(np.max(size)),ratio,int(fit[2]),bool(accepted)])
        if not accepted:break
    y,t,rr,dd,ee=eval(c);print('COMPLETE_FREE_GN',tag,'steps',len(records),'energy',ee,'distance',dd,flush=True)
    return c,records


def rolling(y,n):
    st={}
    for sign in [-1,1]:
        x=y+sign*R*n
        dist,ix=cKDTree(y).query(x)
        st['ordinary_'+str(sign)]=float(dist.min()-R)
    dd,_=cKDTree(y-R*n).query(y+R*n);st['opposed']=float(dd.min()-2*R)
    return st


def main():
    tic=time.perf_counter();out=Path('out');out.mkdir(exist_ok=True)
    x,n,dx,dn=register(out)
    trow=np.loadtxt(next(Path('normals').rglob('sharper-initial-four.txt')),dtype=np.int64)
    trow={int(s[0]):s for s in trow}
    idx=int(json.loads(Path('input.json').read_text())['group'])
    recorded=json.loads(next(Path(f'pair{idx}').rglob(f'released-complete-surface-mark-track-{idx}.json')).read_text())
    ids=recorded['pair'];tra=recorded['track'];xk=np.stack([trow[i][1:4]/Q for i in ids]);nk=np.stack([trow[i][4:7] for i in ids]).astype(float);nk/=norm(nk)[:,None]
    x=np.r_[x,xk];n=np.r_[n,nk];dx=np.r_[dx,[trow[i][10]/Q for i in ids]];dn=np.r_[dn,[2*trow[i][11]/trow[i][12] for i in ids]]
    frm=core.tangent_frame(n)
    mc=core.normal_coordinates(x);train=np.r_[np.arange(0,len(x)-2,7),len(x)-2,len(x)-1]
    select=np.zeros(len(x),dtype=bool);select[train]=True;held=np.flatnonzero(~select)
    print('TRUE_INITIAL_REFERENCE_REGISTERS',len(x),int(np.sum(dx>=0)),np.quantile(dx,[.5,.95,1]),np.quantile(dn,[.5,.95,1]),flush=True)
    records=[];prev=np.empty((0,3));prevc=np.empty((0,3));initial_dist=float(norm(xk[1]-xk[0]));last=None
    # Physical centers in the initial material embedding remain common to all phases.
    C=core.choose_centers(x[:-2],mc['free'][:-2],175)
    coarse=core.choose_centers(x[:-2],mc['free'][:-2],46)
    centers=np.r_[C,coarse];radius=np.r_[np.full(len(C),1.05),np.full(len(coarse),1.80)]
    Bgrp=[];Ggrp=[]
    for j in range(0,len(x),800):
        bb,db=core.radial_basis(x[j:j+800],mc['free'][j:j+800],mc['dfree'][j:j+800],centers,radius)
        Bgrp.append(bb);Ggrp.append(np.einsum('nij,nkj->nik',frm[j:j+800],db))
    B=np.concatenate(Bgrp);grad=np.concatenate(Ggrp);del Bgrp,Ggrp
    base_v,Jv=core.whole_velocity(x,mc);t0=frm@Jv.transpose(0,2,1)
    ii,jj,ss=sparse_data(grad[train]);nw=len(train)
    M0=rows(frm[train],len(centers),(ii,jj),ss,np.ones(nw)/np.sqrt(nw))
    h0=np.stack((np.einsum('ni,ni->n',frm[:,0],t0[:,0]),
                 (np.einsum('ni,ni->n',frm[:,1],t0[:,0])+np.einsum('ni,ni->n',frm[:,0],t0[:,1]))/np.sqrt(2),
                 np.einsum('ni,ni->n',frm[:,1],t0[:,1])),axis=1)
    diag=np.sqrt(np.asarray(M0.multiply(M0).sum(axis=0)).ravel()+1e-10)
    fit0=lsmr(M0@sparse.diags(1/diag),-h0[train].T.ravel()/np.sqrt(nw),damp=.001,atol=1e-9,btol=1e-9,maxiter=620)
    c0=(fit0[0]/diag).reshape(len(centers),3)
    # Remove the global infinitesimal rotation to recover the requested world convention.
    axis=np.array([0.,0.,1.]);vel=base_v+B@c0-np.cross(axis,x)
    der=t0+np.einsum('nik,kj->nij',grad,c0)-np.cross(axis,frm)
    gv=der@frm.transpose(0,2,1);gv=gv+gv.transpose(0,2,1)
    price=np.max(abs(np.linalg.eigvalsh(gv)),axis=1)
    direction=(x[-1]-x[-2])/initial_dist
    print('NO_ASSUMED_EARLY_MARK_MOTION_TRUE_HARD_INFINITESIMAL',float(price.max()),float(np.sqrt(np.mean(price**2))),
          float(price[held].max()),float(np.quantile(price[held],.95)),float(direction@(vel[-1]-vel[-2])),flush=True)
    np.savez_compressed(out/'complete-actual-initial-velocity.npz',velocity=vel,derivative_on_tangent=der,
                strain_rate=gv,controls=c0,reference_tangents=frm)
    ph,uh=np.meshgrid(np.linspace(0,1.075000001,18),2*np.pi*np.arange(80)/80,indexing='ij')
    ha=(ph*np.cos(uh)).ravel();hb=(ph*np.sin(uh)).ravel();hh=core.native(ha,hb,np.zeros(len(ha)))
    hn=core.matrix(ha,hb,np.zeros(len(ha)))[:,:,2];hf=core.tangent_frame(hn);hc=core.normal_coordinates(hh)
    hB,hD=core.radial_basis(hh,hc['free'],hc['dfree'],centers,radius)
    hg=np.einsum('nij,nkj->nik',hf,hD)
    cp=np.zeros((len(centers),3));last_t=0.;prev_t=0.
    for k,t in enumerate([0.,.003,.012,.035,.070,.12,.18,.24,.30]):
        base,J=core.whole_base(x,mc,t);bt=frm@J.transpose(0,2,1)
        # Normalize the final spatial frame by the common Rz(-t) only after
        # the solve. It has no effect on the Gram tensor or the free chord.
        s=t/.30;goal=initial_dist-2*(.3*D+.006)*(3*s*s-2*s**3)
        j=min(5,int(math.floor(t*20)));f=t*20-j
        desired=(1-f)*np.asarray(tra[j]['positions'])+f*np.asarray(tra[j+1]['positions'])
        co=np.cos(t);sn=np.sin(t);rot=np.array([[co,-sn,0],[sn,co,0],[0,0,1.]])
        pred=cp.copy() if last_t>0 else t*c0
        if t>0 and last_t>prev_t:pred=cp+min(1.8,(t-last_t)/(last_t-prev_t))*(cp-last)
        if t==0:c=cp;hist=[]
        else:c,hist=fit(B[train],grad[train],base[train],bt[train],pred,goal,desired@rot.T,t)
        X=(base+B@c)@rot;T=(bt+np.einsum('nik,kj->nij',grad,c))@rot
        full,N,error=stats(X,T);working,_,_=stats(X[train],T[train]);independent,_,_=stats(X[held],T[held])
        distance=float(norm(X[-1]-X[-2]));bound=(initial_dist-distance)/2
        hy,hJ=core.whole_base(hh,hc,t);hT=hf@hJ.transpose(0,2,1)+np.einsum('nik,kj->nij',hg,c)
        hstats,_,_=stats(hy+hB@c,hT)
        real=core.native(ha*np.cos(t)-hb*np.sin(t),ha*np.sin(t)+hb*np.cos(t),np.zeros(len(ha)))
        hardpos=float(np.max(norm(hy+hB@c-real)))
        record=dict(t=t,analytic_hard_sample_gram=hstats['maximum'],analytic_hard_sample_position=hardpos,full=full,working=working,held=independent,nominal_chord=distance,nominal_marked=bound,
                    rolling=rolling(X,N),accepted_steps=len([a for a in hist if a[-1]]),gn=hist)
        print('WHOLE_NATIVE_ENNEPER_FIXED_HARD_REAL_CARTESIAN',json.dumps({k:v for k,v in record.items() if k!='gn'}),flush=True)
        np.savez_compressed(out/f'actual-full-embedding-{k}.npz',X=X,N=N,material_tangents=T,gram_error=error,controls=c,t=t,marked_ids=ids)
        records.append(record);(out/'complete-physical-series.json').write_text(json.dumps(records,indent=2))
        last=cp.copy();cp=c;prev_t=last_t;last_t=t
    np.savez_compressed(out/'entire-material-reference-and-basis.npz',x=x,n=n,e=frm,source_position_error=dx,source_normal_error=dn,
        centers=centers,support=radius,work=train,held=held,mark_ids=ids)
    print('FULL_FAMILY_FINISHED',time.perf_counter()-tic,flush=True)
if __name__=='__main__':main()
