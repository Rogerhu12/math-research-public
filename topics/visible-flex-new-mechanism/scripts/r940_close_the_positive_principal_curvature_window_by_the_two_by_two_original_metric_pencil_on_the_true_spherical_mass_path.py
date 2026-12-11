"""Check the remaining inward focal constraint as a symmetric positive-definiteness test before eigenvalue extraction."""
import json,sys
from pathlib import Path
import numpy as np
from numba import njit
from flint import ctx
import r940_separate_the_two_principal_curvatures_from_the_star_support_on_the_actual_remaining_mass_addresses as parent
base,stage,sample,mass=parent.base,parent.stage,parent.sample,parent.mass
from r940_complete_the_signed_parallel_regularity_on_every_box_of_the_continuous_three_integral_sphere import sqrt_iv,reciprocal
from r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie import add,mul,sub,sq,scale

@njit
def lower(x,threshold):
    U,g,h,a,b,c=x[0],x[1],x[2],x[3],x[4],x[5]
    if U[0]<=0:return -1e9
    w=sqrt_iv(add(sq(U),add(sq(g),sq(h))))
    # The largest shape eigenvalue equals that of F A relative to I+(grad U)(grad U)^T/U^2.
    inv=reciprocal(U);gg=mul(g,inv);hh=mul(h,inv);F=mul(U,reciprocal(w))
    A=sub(scale(add((1.,1.),sq(gg)),threshold),mul(F,a))
    C=sub(scale(add((1.,1.),sq(hh)),threshold),mul(F,c))
    B=sub(scale(mul(gg,hh),threshold),mul(F,b))
    bl=max(abs(B[0]),abs(B[1]))
    # This lower comparison is exact over the box of all three matrix entries: use the worst off-diagonal modulus.
    lam=.5*((A[0]+C[0])-np.hypot(A[0]-C[0],2*bl))-1e-8
    return lam

@njit
def test(xx,tt,vv,idx,ms,ac,dt,bc,db,L,n):
    leftovers=[];small=1e9;q=1/max(1e-16,-L)-2e-8;h=np.pi/n
    if q<=0:return np.arange(len(idx)), -1e9
    for i in range(len(idx)):
        x=np.empty((6,2))
        for k in range(6):
            lo=1e9;hi=-1e9
            for pos in idx[i]:
                X=xx[pos,k];T=tt[pos,k];V=vv[pos,k]
                z=X+ac*T+bc*V;e=dt*abs(T)+db*abs(V)
                lo=min(lo,z-e);hi=max(hi,z+e)
            er=9*h*h*ms[k]+2.1e-9
            x[k,0]=lo-er;x[k,1]=hi+er
        z=lower(x,q);small=min(small,z)
        if z<=0:leftovers.append(i)
    return np.array(leftovers,dtype=np.int64),small

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    get=lambda s:np.load(next(root.rglob(s)))
    previous=get('lebesgue-controlled-continuous-normal-interval-on-the-genuine-mass-root.npz');rows=previous['open_angular_runs'];pars=previous['parameters'];R=float(previous['radius'])
    audit=get('separate-star-and-focal-bounds-over-the-remaining-mass-root-addresses.npz')
    # The two earlier constraints were strict. Verify their actual signed inequalities on every saved final parent.
    for j,i,n,_,_,_,_,_,_ in audit['completed']:
        rec=audit['records'];rr=rec[(rec[:,0]==j)&(rec[:,1]==i)&(rec[:,2]==n)][0]
        assert 1/max(1e-12,rr[14])-rr[8]>2e-8 and 1/max(1e-12,rr[15])+rr[7]>2e-8
    assert np.array_equal(np.unique(audit['completed'][:,1]),np.unique(rows[:,1]))
    source=get('complete-three-integral-contact-corrected-spherical-motion.npz');axes=get('analytic-reciprocal-sphere-6-0.npz')['axes']
    inp=mass.build_samples(axes,np.vstack((source['coeff'],source['donor'])));tiny=mass.WorldGrid.axes(None,192,False,False)
    V=inp[:,:,-1];mv=mass.bounds(mass.grid(V,tiny),96);levels=cfg['angular'];summary=[];remaining=[]
    for j in np.unique(rows[:,0]):
        sub=rows[rows[:,0]==j];idx=np.unique(sub[:,1]);X=inp[:,:,j];T=inp[:,:,j+1]-X
        mx,mt=[mass.bounds(mass.grid(Z,tiny),96) for Z in (X,T)];todo=[parent.parents(sub[sub[:,1]==i],levels[0]) for i in idx]
        for n in levels:
            if not len(idx):break
            if n>levels[0]:
                new=[]
                for cs in todo:
                    a=2*(cs//n);b=2*(cs%n);new.append(np.stack([(a+k)*2*n+b+l for k in (0,1) for l in (0,1)],axis=1).ravel())
                todo=new
            I=mass.WorldGrid.axes(None,2*n,False,False);allc=np.unique(np.concatenate(todo));a=allc//(2*n);b=allc%(2*n)
            cc=np.stack([(a+k)*2*n+(b+l)%(2*n) for k in (0,1) for l in (0,1)],axis=1)
            verts,iv=np.unique(cc.ravel(),return_inverse=True);iv=iv.reshape(-1,4)
            xx,tt,vv=[sample.sparse_grid(I,verts,v,n) for v in (X,T,V)]
            nexts=[];keep=[];marg=1e9;visit=sum(map(len,todo))
            for i,cs in zip(idx,todo):
                _,_,ac,dt,bc,db,L,H,E=pars[i];ids=iv[np.searchsorted(allc,cs)]
                f,low=test(xx,tt,vv,ids,mx+(abs(ac)+dt)*mt+(abs(bc)+db)*mv,ac,dt,bc,db,L,n)
                marg=min(marg,low)
                if len(f):nexts.append(i);keep.append(cs[f])
            idx=np.array(nexts,dtype=int);todo=keep;res=sum(map(len,todo));summary.append([j,n,visit,len(idx),res,marg])
            print('ORIGINAL METRIC PENCIL ON REMAINING TRUE SPHERES',summary[-1],flush=True)
        for i,cs in zip(idx,todo):
            cs=np.sort(cs);st=np.r_[0,np.flatnonzero(np.diff(cs)!=1)+1];ed=np.r_[st[1:],len(cs)]
            remaining.extend([j,i,n,int(cs[a]),int(b-a)] for a,b in zip(st,ed))
        np.savez_compressed(out/'original-metric-pencil-on-the-true-positive-mass-level.npz',history=summary,uncleared=remaining,radius=R)
    print('CONTINUOUS TRUE THREE-INTEGRAL SPHERICAL TUBE AT THE TASK RADIUS',R,len(np.unique(rows[:,1])),sum(z[-1] for z in remaining),flush=True)
if __name__=='__main__':main()
