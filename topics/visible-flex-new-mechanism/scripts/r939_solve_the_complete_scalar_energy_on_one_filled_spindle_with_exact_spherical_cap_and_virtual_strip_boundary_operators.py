"""Conforming disk energy and independent stream trials after adjoining an exact spherical cap and flat outer strip."""
import numpy as np
from scipy import sparse
from scipy.linalg import circulant
from scipy.sparse.linalg import splu
from scipy.special import zeta

TAU=2*np.pi

def cap_weights(n):
    j=np.arange(1,n,dtype=float);t=j/n
    w=TAU*n*(np.sin(np.pi*t)/np.pi)**4*(zeta(3,t)+zeta(3,1-t))
    return np.r_[0.,w]

def strip_weights(n,width):
    # Relative to the cap symbol use the exponentially decaying correction:
    # coth(x)-1=2exp(-2x)/(1-exp(-2x)), tanh(x)-1=-2exp(-2x)/(1+exp(-2x)).
    # The tiny discarded Fourier tail is recorded separately; it must be enclosed in an oriented proof.
    j=np.arange(1,n,dtype=float);c=TAU*(n*np.sin(np.pi*j/n)/np.pi)**4
    w=cap_weights(n)[1:];dirichlet=w.copy();neumann=w.copy()
    depth=int(np.ceil(28/(n*width)))+2
    for k in range(-depth,depth+1):
        m=np.abs(j+n*k);exp=np.exp(-2*m*width);square=c/m**3
        dirichlet+=square*2*exp/(-np.expm1(-2*m*width))
        neumann-=square*2*exp/(1+exp)
    min_m=depth*n
    factor=4*TAU*(n/np.pi)**4/(min_m**3)
    tail=factor*np.exp(-2*min_m*width)/((-np.expm1(-2*n*width))*(-np.expm1(-2*min_m*width)))
    return np.r_[TAU/width,dirichlet],np.r_[0.,neumann],tail

def toeplitz(weights):
    # A normalized DFT gives a nodal matrix with eigenvalues w_k/N.
    g=np.fft.ifft((weights+weights[(-np.arange(len(weights)))%len(weights)])/2).real/len(weights)
    return circulant(g)

def stiffness(raw,metric):
    tri,grad,wt=raw['triangle'],raw['gradient'],raw['weights']
    count=int(tri.max()+1);area=np.sqrt(np.linalg.det(metric));op=wt[:,None,None]*area[:,None,None]*np.linalg.inv(metric)
    op=op.reshape(len(tri),-1,2,2).sum(axis=1)
    local=np.einsum('nki,nij,nlj->nkl',grad,op,grad,optimize=True)
    ix=np.broadcast_to(tri[:,:,None],local.shape);jx=np.broadcast_to(tri[:,None,:],local.shape)
    return sparse.coo_matrix((local.ravel(),(ix.ravel(),jx.ravel())),shape=(count,count)).tocsc()

def boundary_update(matrix,ids,block):
    n=len(ids)
    return matrix+sparse.coo_matrix((block.ravel(),(np.repeat(ids,n),np.tile(ids,n))),shape=matrix.shape).tocsc()

def solve_disk(raw,metric,na,width):
    K=stiffness(raw,metric);num=K.shape[0];bottom=np.arange(na);top=np.arange(num-na,num)
    K=boundary_update(K,top,toeplitz(cap_weights(na)))
    wd,wn,tail=strip_weights(na,width);D=boundary_update(K,bottom,toeplitz(wd));N=boundary_update(K,bottom,toeplitz(wn))
    u=TAU*np.arange(na)/na;freq=np.array([1,1,2,2]);a=np.stack([np.cos(u),np.sin(u),np.cos(2*u),np.sin(2*u)],axis=1)
    # g is d_theta p for outward bottom flux -psi_theta. The strip loads are exact integrals of a P1 edge against one Fourier mode.
    g=np.stack([-np.sin(u),np.cos(u),-2*np.sin(2*u),2*np.cos(2*u)],axis=1)
    factor=TAU/na*np.sinc(freq/na)**2;pd=a*(factor*freq/np.sinh(width*freq));pg=g*(factor/np.cosh(width*freq))
    dr=np.zeros((num,4));nr=dr.copy();dr[bottom]=pd;nr[bottom]=pg
    pot=splu(D).solve(dr);stream=np.zeros_like(pot);rest=np.arange(1,num)
    stream[rest]=splu(N[rest][:,rest].tocsc()).solve(nr[rest])
    # Retain the actual quadratic values of these trials even when the sparse solutions have residual error.
    upper=np.diag(np.pi*freq/np.tanh(width*freq))+pot.T@(D@pot)-dr.T@pot-pot.T@dr
    lower=np.diag(np.pi*freq*np.tanh(width*freq))+nr.T@stream+stream.T@nr-stream.T@(N@stream)
    check=dict(primal_residual=float(abs(D@pot-dr).max()),stream_residual=float(abs(N@stream-nr).max()),
               constant_stream_mode_residual=float(abs(nr.sum(axis=0)).max()),maximum_strip_symbol_truncation=float(tail),
               vertices=num,triangles=len(raw['triangle']),new_pde_systems=2,columns_per_system=4)
    return (upper+upper.T)/2,(lower+lower.T)/2,pot,stream,check

def terminal_stress(raw,metric,pot,stream,matrices,report):
    """Envelope for the current simple ordered Rayleigh branches; the stationary potentials are frozen."""
    U0,L0,U1,L1=matrices
    weights=np.repeat(np.asarray(report['weights']),2);ids=np.flatnonzero(weights>0)
    w=weights[ids];branch=report['side'];j=report['order'];delta=report['boundary_error']
    def eig(M):return np.linalg.eigh(w[:,None]*M[np.ix_(ids,ids)]*w)
    if branch==0:
        base,_=eig(U0);e,v=eig(L1)
        factor=-1/(np.sqrt(base[j])+delta)**2;field=stream
    else:
        e,v=eig(U1);base,_=eig(L0)
        factor=-float(report['required'])/e[j];field=pot
    trace=np.zeros(4);trace[ids]=w*v[:,j]
    g=np.einsum('tki,tk->ti',raw['gradient'],(field@trace)[raw['triangle']])
    g=np.repeat(g,len(metric)//len(g),axis=0)
    inv=np.linalg.inv(metric);vec=np.einsum('nij,nj->ni',inv,g)
    scalar=np.einsum('ni,ni->n',g,vec)
    mult=factor*np.sqrt(np.linalg.det(metric))*raw['weights']
    Q=mult[:,None,None]*(scalar[:,None,None]*inv/2-vec[:,:,None]*vec[:,None,:])
    # A conformal variation leaves this two-dimensional diagnostic invariant.
    null=float(abs(np.einsum('nij,nij->n',Q,metric)).max())
    return Q,trace,dict(side=int(branch),factor=float(factor),spectrum=e.tolist(),eigen_index=int(j),
                        pointwise_conformal_residual=null)

def main():
    import sys,time,json
    from pathlib import Path
    from r939_fill_the_true_upper_spindle_disk_and_compare_only_the_registered_lower_circle_using_retained_annular_trial_fields import orders
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);book=[];start=time.perf_counter()
    k=np.sqrt((1+1.e-6)/(1-1.e-6));count=0
    def emit(kind,**fields):
        rec=dict(kind=kind,seconds=time.perf_counter()-start,**fields);book.append(rec)
        (out/'summary.json').write_text(json.dumps(book,allow_nan=False))
        print('REGISTERED_FULL_CAP_DISK',kind,json.dumps(rec),flush=True)
    for level in cfg['full_disk']['levels']:
        with np.load(folder/f'bounded-reference-{level}-mesh-0.npz') as f:
            raw={key:f[key] for key in ('triangle','gradient','weights','hard_trace')};G0=f['G']
        with np.load(folder/f'ordered-terminal-energy-{level}.npz') as f:G1=f['G']
        na=len(raw['hard_trace'])//2
        for width in cfg['full_disk']['widths']:
            up,lo,p0,s0,c0=solve_disk(raw,G0,na,width)
            U,L,p1,s1,c1=solve_disk(raw,G1,na,width);count+=4
            form=(up,lo,U,L);rec=orders(form,width,k);best=max(rec,key=lambda v:v['required'])
            Q,v,sr=terminal_stress(raw,G1,p1,s1,form,best)
            if max(c0['primal_residual'],c1['primal_residual'],c0['stream_residual'],c1['stream_residual'])>5e-8:
                raise ArithmeticError(('Stationarity residual',c0,c1))
            if np.linalg.eigvalsh(up-lo)[0]<-1e-8 or np.linalg.eigvalsh(U-L)[0]<-1e-8:
                raise ArithmeticError('The feasible upper/lower pairs are out of order')
            name=f'complete-filled-disk-{level}-{width}.npz'
            np.savez_compressed(out/name,U0=up,L0=lo,U1=U,L1=L,potential0=p0,stream0=s0,
                                potential1=p1,stream1=s1,terminal_stress=Q,terminal_trace=v)
            emit('full_disk',level=level,width=width,initial=c0,terminal=c1,weights=rec,best=best,stress=sr,
                 breaks_upper_correspondence=True,upper_seam_unknowns=na,energy_gap_min=[float(np.linalg.eigvalsh(up-lo)[0]),float(np.linalg.eigvalsh(U-L)[0])],saved=name)
    emit('complete',new_physical_reads=0,previous_annular_systems_repeated=0,new_filled_systems=count)
if __name__=='__main__':main()
