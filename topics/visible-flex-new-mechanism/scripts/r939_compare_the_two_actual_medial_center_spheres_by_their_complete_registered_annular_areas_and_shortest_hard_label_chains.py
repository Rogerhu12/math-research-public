"""Measure a re-registration-invariant area and test the two hard rims through actual sampled boundary-to-boundary paths."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.spatial import cKDTree
import r939_close_each_spatial_normal_of_the_inner_center_bridge_by_integrating_a_one_sided_signed_turn_between_its_two_actual_donors as model
import r939_build_five_physical_polar_spheres_from_their_two_true_inner_center_collars_and_measure_the_actual_outer_metric as old

def weak(W,r):
    N=np.cross(W[2],W[1]);N/=np.linalg.norm(N,axis=1)[:,None]
    return W[0,:,2]-r*N[:,2],np.linalg.norm(np.cross(W[1],W[2]),axis=1)

def hard_area(p,phi,qw):
    n=len(phi);r=p.r;lo=np.full(n,p.lower_material);hi=lo+.085
    low=weak(p.raw.left.raw(lo,phi),r)[0];high=weak(p.raw.left.raw(hi,phi),r)[0]
    if low.max()>p.lo+1e-10 or high.min()<p.lo:raise ValueError('The original shoulder does not enclose this center height')
    for j in range(42):
        m=(lo+hi)/2;v=weak(p.raw.left.raw(m,phi),r)[0];lo=np.where(v<p.lo,m,lo);hi=np.where(v>=p.lo,m,hi)
    end=(lo+hi)/2;s0=p.lower_material
    nodes,weights=qw;area0=sum(w*(end-s0)*weak(p.raw.left.raw(s0+t*(end-s0),phi),r)[1] for t,w in zip(nodes,weights))
    cap=p.raw.right
    def upper(t):
        si=np.sin(t)*np.cos(phi);ce=np.sqrt(1-si*si);ang=np.arctan2(np.sin(t)*np.sin(phi),np.cos(t))/cap.h
        z=cap.H-cap.b+(cap.b*ce-r*np.sqrt(1-cap.h**2*si**2))*np.cos(ang)
        return z
    lo=np.full(n,cap.alpha);hi=np.full(n,min(1.40,cap.h*np.pi/2-.002))
    if np.min(upper(lo))<p.hi-1e-10 or np.max(upper(hi))>p.hi:raise ValueError('The original cap fails the upper cut bracket')
    for j in range(47):
        m=(lo+hi)/2;v=upper(m);lo=np.where(v>p.hi,m,lo);hi=np.where(v<=p.hi,m,hi)
    theta=(lo+hi)/2;area1=cap.S**2*(np.cos(cap.alpha)-np.cos(theta))
    return 2*np.pi*area0.mean(),2*np.pi*area1.mean(),[end.min(),end.max(),theta.min(),theta.max()]

def area(W,nz,na,ng,shift):
    p=W.p;r=p.r;phi=2*np.pi*(np.arange(na)+shift)/na;nodes,weights=leggauss(ng);nodes=(1+nodes)/2;weights=weights/2
    Al,Ar,extent=hard_area(p,phi,(nodes,weights))
    sides=[];bounds=[]
    for z in (p.lo,p.hi):
        B=W.support(np.full_like(phi,z),phi);k,hz=B[5],B[1];v=hz/np.hypot(1,hz)
        sides.append(2*np.pi*np.mean(r*k*np.arctan(hz)+r*r*v))
    x=np.unique(np.r_[p.lo,p.hi,np.linspace(p.lo,p.hi,nz+1),W.m.lo+(W.m.hi-W.m.lo)*W.m.knots,
                      p.lo+np.array([.62,1.24])*p.reserve,p.hi-np.array([.009,.018])]);x=x[(x>=p.lo)&(x<=p.hi)]
    reduced=direct=absolute=derivative=0.;minimum=np.inf;radial=0.
    for a,b in zip(x[:-1],x[1:]):
        z=a+(b-a)*nodes;Z,U=np.meshgrid(z,phi,indexing='ij');H=W.support(Z.ravel(),U.ravel()).reshape(6,ng,na)
        h,pz,hzz,hp,m,rho=H;g=np.hypot(1,pz);aZ=(z-W.p.lo)/(W.p.hi-W.p.lo)
        sq=64*aZ**3*(1-aZ)**3;dsq=192*aZ**2*(1-aZ)**2*(1-2*aZ)/(W.p.hi-W.p.lo)
        # One smooth normal-angle shape direction, compact to second order at both real cuts.
        ang=1+.2*np.cos(4*phi);pang=1-3*np.cos(4*phi)
        dP=dsq[:,None]*ang;dR=sq[:,None]*pang
        bulk=g*rho+r*(1+pz*np.arctan(pz))
        fd=g*dR+(rho*pz/g+r*(np.arctan(pz)+pz/g**2))*dP
        density=g*rho+r*(1+(m*m-rho*hzz)/g**2)-r*r*hzz/g**3
        integ=lambda u:(b-a)*2*np.pi*np.sum(weights*np.mean(u,axis=1))
        reduced+=integ(bulk);direct+=integ(density);absolute+=integ(abs(density));derivative+=integ(fd)
        minimum=min(minimum,float(np.min(density)));eps=3e-6
        def delta(k):
            v=pz+k*dP;return np.hypot(1,v)*(rho+k*dR)+r*(1+v*np.arctan(v))
        radial+=integ((delta(eps)-delta(-eps))/(2*eps))
    correction=sides[0]-sides[1];v=reduced+correction
    return dict(layout=[nz,na,ng,shift],lower_hard=Al,upper_hard=Ar,hard_limits=extent,edge_correction=correction,
                reduced_band=v,direct_band=direct,absolute_band=absolute,min_signed_density=minimum,
                full_annulus=Al+v+Ar,full_absolute_annulus=Al+absolute+Ar,shape_derivative=derivative,fd=radial)

def load_graph(data,r,k):
    with np.load(data) as a:X=a['X'];N=a['N'];x=a['x'];u=a['u']
    n=len(x);dist,js=cKDTree(X).query(X,k=min(k+1,n))
    i=np.repeat(np.arange(n),dist.shape[1]);j=js.ravel();d=dist.ravel();mask=(i!=j)&(d<1.97*r)
    i=i[mask];j=j[mask];keys=np.unique(np.minimum(i,j).astype(np.int64)*n+np.maximum(i,j))
    i=keys//n;j=keys%n;d=np.linalg.norm(X[i]-X[j],axis=1);length=2*r*np.arcsin(d/(2*r))
    A=csr_matrix((np.r_[length,length],(np.r_[i,j],np.r_[j,i])),shape=(n,n))
    ends=np.flatnonzero((x==0)|(x==1));L,parents=dijkstra(A,directed=False,indices=ends,return_predecessors=True)
    return dict(X=X,N=N,x=x,u=u,ends=ends,length=L[:,ends],parents=parents)

def compare(i,j,r):
    s=i['ends'];t=j['ends'];X=j['X'][t];N=j['N'][t];D=X[None,:]-X[:,None];di=np.linalg.norm(D,axis=-1);e=D/np.maximum(di[:,:,None],1e-20)
    d0=np.arcsin(np.clip(abs(np.einsum('ijk,ik->ij',e,N)),0.,1.))
    d1=np.arcsin(np.clip(abs(np.einsum('ijk,jk->ij',e,N)),0.,1.))
    penalties=lambda angle,q:r*(angle-np.sin(angle)-np.maximum(angle-q/r,0)+np.sin(np.maximum(angle-q/r,0)))
    add=np.where(di>=r*(d0+d1),r*(d0-np.sin(d0)+d1-np.sin(d1)),penalties(d0,di/2)+penalties(d1,di/2))
    ratio=np.divide(di+add,i['length'],out=np.zeros_like(di),where=i['length']>0)
    side=i['x'][s];cross=side[:,None]!=side[None,:];result={}
    for name,mask in [('different_mouths',cross),('same_mouth',~cross)]:
        m=np.where(mask,ratio,-1);a,b=np.unravel_index(np.argmax(m),m.shape);path=[int(s[b])]
        if not np.isfinite(i['length'][a,b]):continue
        while path[-1]!=s[a]:
            q=int(i['parents'][a,path[-1]])
            if q<0:raise ValueError('A finite hard path has no predecessor')
            path.append(q)
        result[name]=dict(ratio=m[a,b],length=i['length'][a,b],chord=di[a,b],two_tangent_cost=add[a,b],
                       labels=[[side[a],i['u'][s[a]]],[side[b],i['u'][s[b]]]],chain_nodes=path)
    return result

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True);t0=time.perf_counter_ns()
    book=dict(status='started',areas=[],paths=[])
    def emit(k,r):print('CENTER_AREA_PATHS',k,json.dumps(r,default=old.old.convert,allow_nan=False),flush=True)
    def save():(out/'summary.json').write_text(json.dumps(book,default=old.old.convert,allow_nan=False)+'\n')
    for i in (0,4):
        with np.load(folder/cfg['hard_inputs'][i]['name']) as d:p=old.cm.center.Pair(d,i/4)
        W=model.Original(p,cfg['centers'],np.load(folder/cfg['parent_states'][i])['controls'])
        for con in cfg['area_grids']:
            q=area(W,*con);q['time']=i/4;book['areas'].append(q);emit('area',q);save()
    for layout,names in enumerate(cfg['fields']):
        G=[load_graph(folder/n,.36,cfg['neighbors']) for n in names]
        for source in (0,1):
            q=dict(layout=layout,from_time=source,to_time=1-source,tests=compare(G[source],G[1-source],.36))
            book['paths'].append(q);emit('paths',q);save()
    book.update(status='completed',inner_ns=time.perf_counter_ns()-t0);save();emit('complete',dict(inner_ns=book['inner_ns']))

if __name__=='__main__':main()
