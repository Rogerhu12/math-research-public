"""Reallocate the positive horizontal support acceleration at distinct material heights, fixing its terminal value exactly."""
import json, sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix, hstack, vstack, csr_matrix
from broad_profile import H,R,eta,meridian,expansion,RoundedReleasedDisk,const,row,lift,mul,inverse_sqrt
from convex_distributions import POLYS,KNOTS,ring_basis,atom
from cubic_projected_rolling import contraction,ellipse_growth,annular_levels
from signed_support_pressure import LOW,HIGH,DEG,MODES,basis,physical_coarea_adjoint
from true_two_ends import solve
from joined_material import member

DEN=100_000_000

def cells():
    ids=[];layers=[]
    for i in range(8,73):
        v=i/80;j=np.searchsorted(KNOTS,v,side="right")-1
        if v-1/160 <= KNOTS[j]+.04/2.14 or v+1/160 >= (list(KNOTS)+[1.])[j+1]:
            continue
        ids.append(i);layers.append(j)
    return np.array(ids),np.array(layers)

def psi_primitives(x):
    u=np.clip(x,0.,1.);a=np.maximum(x-1.,0.)
    return np.array([u**5*(.5-.5*u+u*u/7)+.5*a*(1+a),
                     u**4*(2.5-3*u+u*u)+a,
                     u**3*(10+u*(-15+6*u)),
                     30*u**2*(1-u)**2])

def bank(q,L,ids):
    w=L/80; edge=w/10;center=L*ids/80
    v=psi_primitives((q-center+w/2)/edge)-psi_primitives((q-center-w/2+edge)/edge)
    v*=np.array([edge**2,edge,1.,1/edge])[:,None]*.53
    after=q>=center+w/2
    mass=.53*w*.9
    v[0,after]=mass*(q-center[after]);v[1,after]=mass;v[2:,after]=0.
    return v

def world_works(waist,W,regs,ts,L,ids,keys,loads):
    out=np.zeros((len(loads),len(ids),len(keys)))
    for i,(A,t,s) in enumerate(zip(W,ts,regs)):
        q=meridian(np.array([t]),L)[1][0][0]-H
        D=bank(q,L,ids)
        if not np.any(D[1]): continue
        z,nj=waist.waist_complex(s);n=nj[:,0]
        nrm=np.cross(A[:,1],A[:,2]);nrm/=np.linalg.norm(nrm,axis=1)[:,None]
        ref=(nrm[:,0]*n.real+nrm[:,2]*n.imag).sum()
        if ref<0:nrm*=-1
        nh=np.hypot(nrm[:,0],nrm[:,2])
        for ix,key in enumerate(keys):
            h,Z=atom(nj,int(key));h=h[:,0];Z=Z[:,0]
            for it,G in enumerate(loads):
                g=G[i];gh=g[:,0]+1j*g[:,2];gn=(gh*np.conj(n)).real
                gy=R*nh**2*(nrm[:,1]*gn-nh*g[:,1])
                out[it,:,ix]+=D[0]*(gh*np.conj(Z)).real.sum()+D[1]*(gy*h).sum()
    return out

def exchange(mix,ids,layers,keys,works):
    m=mix[layers][:,keys]
    n,k=m.shape
    cents=80-ids
    pairs=[];slopes=[];rr=[];cc=[];vv=[]
    for i in range(n):
        for j in range(i+1,n):
            a,b=int(cents[j]),int(cents[i])
            for ki in np.flatnonzero(m[i]>1e-7):
                for kj in np.flatnonzero(m[j]>1e-7):
                    if ki==kj:continue
                    s=a*(works[:,i,kj]-works[:,i,ki])+b*(works[:,j,ki]-works[:,j,kj])
                    if np.min(s)>=0:continue
                    col=len(pairs);pairs.append((i,j,ki,kj,a,b));slopes.append(s)
                    rr.extend([i*k+ki,j*k+kj]);cc.extend([col,col]);vv.extend([a,b])
    if not pairs:return np.zeros(m.shape,dtype='int64'),dict(no_supported_circulations=True)
    costs=np.stack(slopes,axis=1);M=coo_matrix((vv,(rr,cc)),shape=(n*k,len(pairs))).tocsr()
    lhs=vstack((hstack((M,csr_matrix((n*k,1)))),csr_matrix(np.c_[costs,-np.ones(2)]))).tocsr()
    rhs=np.r_[np.maximum(0.,m.ravel()-3/ DEN),[0.,0.]]
    op=linprog(np.r_[np.zeros(len(pairs)),1.],A_ub=lhs,b_ub=rhs,bounds=[(0,None)]*len(pairs)+[(None,None)],method='highs')
    if not op.success: raise ArithmeticError(op.message)
    res=np.zeros(m.shape,dtype='int64')
    for a,(i,j,ki,kj,x,y) in zip(np.floor(np.maximum(op.x[:-1],0)*DEN).astype('int64'),pairs):
        if a:res[i,ki]-=a*x;res[i,kj]+=a*x;res[j,ki]+=a*y;res[j,kj]-=a*y
    if np.any(res.sum(axis=1)) or np.any(cents@res) or np.min(m+res/DEN)<-2e-15:
        raise ArithmeticError('exact transport or incoming-mass gate')
    return res,dict(active=int(np.count_nonzero(op.x[:-1]>1/DEN)),directions=len(pairs),
                    objective=float(op.fun),actual_works=np.einsum("tik,ik->t",works,res/DEN).tolist(),
                    maximum_probability_change=float(np.max(np.abs(res))/DEN),
                    minimum_probability=float(np.min(m+res/DEN)),integer_terminal_moment=(cents@res).tolist())

def reprice_world(V,W,strip,regs,ts,waist,L,mix,C0,axial,ids,keys,move):
    side=W.copy()
    for i,(s,t) in enumerate(zip(regs,ts)):
        q=meridian(np.array([t]),L)[1][0][0]-H;D=bank(q,L,ids)
        if not np.any(D[1]):continue
        z,n=waist.waist_complex(s);core=z-R*n
        a,y,wb=ring_basis(np.full(len(s),t),L)
        aa=contraction(a);yy=row(y);yp=row(y[1:]);hs=mul(core.real,n.real)+mul(core.imag,n.imag)
        center=mul(row(aa),core);slope=const(0.,len(s))
        for j,key in enumerate(keys):
            h,E=atom(n,int(key))
            weights=sum(w*c for w,c in zip(wb,mix[:,key]) if c>0)+(D@move[:,j])[:,None]
            v,v1,v2,v3=weights
            center+=mul(lift(yy,v,v1,v2),E);slope+=mul(lift(yy,v1,v2,v3),h)
        hE,El=atom(n,2);v,v1,v2,v3=ellipse_growth(y[0])
        center+=mul(lift(yy,v,v1,v2),El);slope+=mul(lift(yy,v1,v2,v3),hE)
        arg=mul(n.imag,n.imag)
        B,A=basis(np.array([q]),arg[:,0]);Bd=B[:,:,0].T
        for key in range(MODES):
            v,v1,v2,v3=np.repeat((Bd@C0[:,key])[:,None],len(s),axis=1)
            h=lift(arg,*A[key,:3]);hp=2*mul(mul(n.real,n.imag),lift(arg,*A[key,1:]))
            E=mul(n,h)+1j*mul(n,hp)
            center+=mul(lift(yy,v,v1,v2),E);slope+=mul(lift(yy,v1,v2,v3),h)
        for coeff,h,E in ((axial[0],hs,core),(axial[1],hE,El)):
            v,v1,v2,v3=np.repeat((Bd@coeff)[:,None],len(s),axis=1)
            center+=mul(lift(yy,v,v1,v2),E);slope+=mul(lift(yy,v1,v2,v3),h)
        nh=mul(yp,n);nv=-mul(row(aa[1:]),hs)-mul(yp,slope)
        inv=inverse_sqrt(mul(nh.real,nh.real)+mul(nh.imag,nh.imag)+mul(nv,nv))
        Z=center+R*mul(nh,inv);S=np.stack((Z.real,yy+R*mul(nv,inv),Z.imag),axis=-1)
        S[:,0,1]+=.030;side[i]=S
    if np.max(np.abs(side[-1,:,0]-W[-1,:,0]))>3e-11:
        raise ArithmeticError('terminal support escaped')
    X=V.copy();base=len(strip)*regs.shape[1]
    X[base:base+side.size//18]=side[:,:,0].reshape(-1,3)
    return X,side

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    ids,layers=cells()
    for j in range(2):
        with np.load(member(root,f'actual-compensated-axial-bracket-inside-the-rolling-cone-{j}.npz')) as d:
            V,F,W,strip,cap=d['V'],d['F'],d['side_six'],d['strip_six'],d['polar_six']
            regs,ts,s=d['registered_s'],d['t'],d['s'];L=float(d['L']);ax=d['axes'];n=len(s)
            C0=d['previous_C'];mix=d['mixture'];POLYS[:]=list(d['polynomial_supports'])
            aa,bb,xi=d['a'],d['b'],float(d['xi']);axial=((1-xi)*aa+xi*bb)/DEN
            u,GT,T,I,lev,left,right=d['u'],d['G'],float(d['T']),float(d['I']),d['levels'],d['left'],d['right']
        keys=np.flatnonzero(mix.sum(axis=0)>0);P=n*(s[1]-s[0]);height=2*np.pi*H/P;waist=RoundedReleasedDisk(root,P,cfg)
        GI,adj,rhs,rep=physical_coarea_adjoint(V,F,u,lev,left,right,n,I,height)
        sl=slice(len(strip)*n,(len(strip)+len(W))*n)
        works=world_works(waist,W,regs,ts,L,ids,keys,[GT[sl].reshape(len(W),n,3)/T,GI[sl].reshape(len(W),n,3)/I])
        if j==0:move,report=exchange(mix,ids,layers,keys,works)
        np.savez_compressed(out/f'both-actual-world-loads-and-exact-terminal-section-circulations-{j}.npz',
                            G=GI,adj=adj,rhs=rhs,works=works,move=move,ids=ids,keys=keys,report=json.dumps(report))
        print('EXACT_FIXED_TOP_CURVATURE_FLOW',j,json.dumps(dict(**report,grid_work=np.einsum('tij,ij->t',works,move/DEN).tolist(),
              cell_ids=ids.tolist(),atom_ids=keys.tolist(),source_acceleration=mix[:,keys].tolist())),flush=True)
        if not np.any(move):continue
        rows=[]
        for fac in ([1.,.5,.25,.125] if j==0 else [selected]):
            if fac<=0:continue
            X,side=reprice_world(V,W,strip,regs,ts,waist,L,mix,C0,axial,ids,keys,fac*move/DEN)
            val,tr,nu,na,NG=solve(X,F,n,height);levels,ll,rr,irep=annular_levels(X,F,nu);nI=irep['exact_PL_positive_price']
            rows.append([fac,val,nI,tr['wall_m2_abs'],tr['m2_abs']])
            if val<T and nI<I:
                if j==0:selected=fac
                np.savez_compressed(out/f'complete-shape-and-two-green-costs-after-conservative-curvature-transport-{j}.npz',
                    V=X,F=F,side_six=side,strip_six=strip,polar_six=cap,registered_s=regs,s=s,t=ts,L=L,a=aa,b=bb,xi=xi,
                    previous_C=C0,mixture=mix,axes=ax,polynomial_supports=np.asarray(POLYS),ids=ids,keys=keys,move=move,step=fac,
                    T=val,I=nI,u=nu,adj=na,G=NG,levels=levels,left=ll,right=rr)
                break
        else:
            if j==0:selected=0.
        print('WHOLE_REACHED_BODY_FLAG_AND_BOTH_ACTUAL_PRESSURES',j,json.dumps(rows),flush=True)
if __name__=='__main__':main()
