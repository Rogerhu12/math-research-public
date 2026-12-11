"""Bound every short-chord detour with full angular footprints and integer upper paths on the two fixed physical endpoints."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from flint import arb,ctx
from numba import njit
import r940_enclose_the_implicit_positive_gauss_mass_parameter_over_the_complete_spherical_movie as mass

@njit
def speed_cells(G,V,M,Mv,n,s,d,db):
    loss=np.empty(2*n*n);h=np.pi/n
    for i in range(n):
        for j in range(2*n):
            _,x,_,_=mass.cell(G,i,j,M,h,False);_,v,_,_=mass.cell(V,i,j,Mv,h,False)
            for k in range(6):
                z=db*max(abs(v[k,0]),abs(v[k,1]))+1e-9;x[k,0]-=z;x[k,1]+=z
            lo=x[0,0];assert lo>.09
            a=np.maximum(np.abs(x[:,0]),np.abs(x[:,1]));W=np.sqrt(a[:3]@a[:3])
            curv=max(a[3],a[5])+a[4]
            # Every straight coordinate path from the cell center stays in the cell, with spherical length <= h/sqrt(2).
            loss[i*2*n+j]=(s*W/lo**2+d*curv/lo)*h/np.sqrt(2)*(1+1e-11)+3e-8
    return loss

def bank(X,V,n,blo,bhi,slo,shi,dlo,dhi):
    b=(blo+bhi)/2;db=(bhi-blo)/2+1e-11;s=(slo+shi)/2;d=(dlo+dhi)/2
    I=mass.WorldGrid.axes(None,2*n,False,False);G=mass.grid(X+b*V,I);D=mass.grid(V,I);M=mass.bounds(G,n);Mv=mass.bounds(D,n)
    eta=speed_cells(G,D,M,Mv,n,shi+1e-10,max(abs(dlo),abs(dhi))+1e-10,db)
    I=mass.WorldGrid.axes(None,4*n,False,False);G=mass.grid(X+b*V,I)[:,1:2*n:2,1::2].reshape(6,-1);D=mass.grid(V,I)[:,1:2*n:2,1::2].reshape(6,-1)
    sk=np.array([float((arb.pi()*(2*k+1)/(2*n)).sin().mid()) for k in range(2*n)]);ck=np.array([float((arb.pi()*(2*k+1)/(2*n)).cos().mid()) for k in range(2*n)])
    v=np.stack(np.broadcast_arrays(sk[:n,None]*ck[None],sk[:n,None]*sk[None],ck[:n,None]+np.zeros((1,2*n))),-1).reshape(-1,3)
    ee=np.stack(np.broadcast_arrays(ck[:n,None]*ck[None],ck[:n,None]*sk[None],-sk[:n,None]+np.zeros((1,2*n))),-1).reshape(-1,3)
    ff=np.stack(np.broadcast_arrays(-sk[None]+np.zeros((n,1)),ck[None]+np.zeros((n,1)),np.zeros((n,2*n))),-1).reshape(-1,3)
    U,g,h=G[:3];w=np.sqrt(U*U+g*g+h*h);dy=db*np.abs(D[:3])+2e-9
    ul=U-dy[0];assert min(ul)>.09
    pos=s*v/U[:,None]+d*(U[:,None]*v+g[:,None]*ee+h[:,None]*ff)/w[:,None]
    er=((shi-slo)/2+2e-10)/ul+abs(s)*dy[0]/(ul*U)+(dhi-dlo)/2+2*abs(d)*np.linalg.norm(dy,axis=0)/w+2e-7
    return v,ee,ff,pos,er,eta

def upper_arc(c):
    # Twenty-five positive Maclaurin terms. The next-term ratio is <=x^2, so the final geometric tail bounds all omitted terms.
    R=.815286;x=c/(2*R);assert np.max(x)<.94
    t=x.copy();z=x.copy()
    for k in range(25):
        t=t*(2*k+1)**2*x**2/(2*(k+1)*(2*k+3));z+=t
    return 2*R*(z+t*x*x/(1-x*x))+2e-7

def upper_graph(v,e,f,x,er,n):
    N=len(x);idx=np.arange(N);ii=idx//(2*n);jj=idx%(2*n);pairs=[]
    for a in (-1,0,1):
        for b in (-1,0,1):pairs.append(np.clip(ii+a,0,n-1)*2*n+(jj+b)%(2*n))
    for shift in (.09,.18,.28,.38):
        for u in np.arange(20)*2*np.pi/20:
            z=np.cos(shift)*v+np.sin(shift)*(np.cos(u)*e+np.sin(u)*f)
            a=np.clip((n*np.arccos(np.clip(z[:,2],-1,1))/np.pi).astype(int),0,n-1)
            b=((n*np.mod(np.arctan2(z[:,1],z[:,0]),2*np.pi)/np.pi).astype(int))%(2*n);pairs.append(a*2*n+b)
    t=np.stack(pairs,1).ravel();a=np.repeat(idx,len(pairs));i=np.minimum(a,t);j=np.maximum(a,t);z=np.unique(i*N+j);i=z//N;j=z%N
    ds=np.linalg.norm(x[i]-x[j],axis=1)+er[i]+er[j]+2e-8;valid=(i<j)&(ds<1.5);i,j,ds=i[valid],j[valid],ds[valid]
    length=np.ceil(upper_arc(ds)*1e6+1).astype(np.int64)
    return coo_matrix((np.r_[length,length],(np.r_[i,j],np.r_[j,i])),shape=(N,N)).tocsr(),len(i)

def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=144
    get=lambda name:np.load(next(root.rglob(name)));cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');ax=get('analytic-reciprocal-sphere-6-0.npz')['axes']
    coeff=np.vstack((cur['coeff'][[0,-1]],cur['donor']));inp=mass.build_samples(ax,coeff);K=1.000001000002
    areas=[];best=[];R=.815286;cut=.6*8.141-1e-8
    for endpoint in range(2):
        B=np.array(q['beta'][endpoint],float);S=np.array(q['scale'][endpoint],float);D=np.array(q['offset'][endpoint],float)
        # Upper diameter of the opposite endpoint; the final bound follows from the directed diameter separation.
        diameter=[7.88485118,8.15285089][endpoint]
        for n in q['grids']:
            v,e,f,x,er,eta=bank(inp[:,:,endpoint],inp[:,:,-1],n,*B,*S,*D);G,edges=upper_graph(v,e,f,x,er,n)
            top=0.;witness=None;ring=np.full(10,-1.);N=len(x)
            for rows in np.array_split(np.arange(N),max(1,(N+95)//96)):
                d=dijkstra(G,directed=False,indices=rows)
                # Every path sum of these nonnegative integral edge lengths is exactly representable in binary64.
                assert np.isfinite(d).all() and d.max()<2**48 and np.array_equal(d,np.rint(d))
                ds=np.linalg.norm(x[rows,None]-x[None],axis=2);h=eta[rows,None]+eta[None];rad=er[rows,None]+er[None]
                lo=np.maximum(0.,ds-rad-h-1e-7);hi=ds+rad+h+1e-7
                # Chords below 2R cost at most pi R. For the longer chords impose the two graph/range bounds.
                long=np.minimum(K*(d/1e6+h+1e-7),diameter)-np.maximum(lo,2*R)+1e-7;long[hi<2*R]=-1.
                z=float(long.max())
                if z>top:
                    a,b=np.unravel_index(np.argmax(long),long.shape);top=z;witness=[int(rows[a]),int(b),float(lo[a,b]),float(hi[a,b]),float(d[a,b]/1e6),float(h[a,b])]
                for k in range(10):
                    low=2*R+.25*k;high=low+.25;val=(lo<high)&(hi>=low)
                    if val.any():ring[k]=max(ring[k],float((np.minimum(K*(d/1e6+h+1e-7),diameter)-np.maximum(low,lo)+1e-7)[val].max()))
            top=max(top,K*np.pi*R+1e-7);areas.append([endpoint,n,edges,eta.max(),er.max(),top,*witness]);best.append(top)
            print('ALL SURFACE PAIRS UNDER ANY ONE-PPM REGISTRATION',areas[-1],ring,cut,flush=True)
            np.savez_compressed(out/'all-short-side-geodesic-detours-against-an-arbitrary-two-mark-registration.npz',history=areas,last_long_chord_bins=ring,required=cut)
            if top<cut:break
if __name__=='__main__':main()
