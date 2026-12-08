"""Recover the true log-density by a scalar curvature Poisson solve.

Both physical ways of differentiating the signed curvature measure are used.
The normal-map flux uses only first variations of the world tangents. The
second-form calculation and an actual nonrigid central difference are independent.
"""
from pathlib import Path
from fractions import Fraction
import json,time
import numpy as np
from scipy.sparse.linalg import splu
from flint import ctx
import r940_balance_both_signed_normal_radii_of_the_repaired_torus_by_true_parallel_surfaces_at_one_common_area as par
import r940_prove_the_complete_compact_world_field_has_an_embedded_regular_constant_parallel_torus_on_every_time_interval as fixed
base=par.base
MODES=np.array([[1,0],[0,1],[1,1],[2,-1],[2,2],[3,1],[4,-2],[0,4]])

def solve(factor,load):
    nm=len(load);shape=(nm,)+load.shape[1:];z=np.zeros(shape)
    z[1:]=factor.solve(np.asarray(load[1:]))
    return z-z.mean(0)

def form(X,Y,C):
    return (X.T@(X.multiply(C[:,0,0,None])+Y.multiply(C[:,0,1,None]))+
            Y.T@(X.multiply(C[:,0,1,None])+Y.multiply(C[:,1,1,None])))

def poisson(T,N,B,p,L):
    X,Y,V=L;G=T@T.swapaxes(1,2);inv=np.linalg.inv(G)
    J=np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1);C=J[:,None,None]*inv
    mu=np.linalg.det(B)/J
    A=form(X,Y,C)
    fac=splu(A[1:,1:].tocsc())
    P=solve(fac,-(X.T@C[:,0]+Y.T@C[:,1]))
    D=np.stack((X@P+[1,0],Y@P+[0,1]),axis=1)
    U=p+V@P
    v=solve(fac,-(V.T@(mu-mu.mean())))
    vel=np.stack([X@v,Y@v],axis=1);raw=V@v
    flat=J*np.exp(2*raw);ell=-2*raw+np.log(flat.mean())
    det=np.linalg.det(D)
    if det.min()<=0:raise ArithmeticError('folded sampled harmonic atlas')
    ld=np.log(J/det)
    H=np.einsum('pij,pia,pjb->ab',C,D,D,optimize=True)/len(p)
    H=H/np.sqrt(np.linalg.det(H))
    test=np.exp(-2j*np.pi*(U@MODES.T))
    Lk=2*np.pi**2*np.einsum('ki,ij,kj->k',MODES,H,MODES)
    moments=np.mean(test*mu[:,None],axis=0)
    hat=moments/Lk;measured=np.mean((test*det[:,None])*ld[:,None],axis=0)
    vals=dict(area=float(J.mean()),GB=float(mu.mean()),min_det=float(det.min()),
              elliptic_density_rms=float(np.sqrt(np.mean(det*(ell-ld)**2))),
              elliptic_density_peak=float(np.max(abs(ell-ld))),
              max_curvature_mode_discrepancy=float(np.max(abs(hat-measured))),
              discrete_chart_area=float(det.mean()),period=H.tolist())
    return dict(locals())

def bump(X,T,N,B,center,direction,e):
    d=X-center;iv=1/1.45**2;q=np.exp(-.5*iv*np.einsum('pi,pi->p',d,d))
    g=-iv*q[:,None]*d;gT=np.einsum('pi,pai->pa',g,T)
    dT=gT[:,:,None]*direction
    projection=np.einsum('pi,pai->pa',d,T)
    hes=q[:,None,None]*(iv**2*projection[:,:,None]*projection[:,None,:]-iv*T@T.swapaxes(1,2))
    # Use geodesic second coordinates at the material point. The omitted
    # terms are tangent also after applying the ambient map.
    bdir=hes+np.einsum('pi,pi->p',g,N)[:,None,None]*B
    S=T+e*dT;cr=np.cross(S[:,0],S[:,1]);nn=cr/np.linalg.norm(cr,axis=1)[:,None]
    bb=np.einsum('pi,pi->p',nn,N)[:,None,None]*B+e*(nn@direction)[:,None,None]*bdir
    return S,nn,bb,dT,(N@direction)[:,None,None]*bdir

def compare(original,p,L,center,direction):
    o=original;X,Y,V=L;T=o['T'];N=o['N'];B=o['B'];G=o['G'];inv=o['inv'];C=o['C'];J=o['J'];mu=o['mu']
    _,_,_,dT,dB=bump(o['world'],T,N,B,center,direction,0.)
    dG=dT@T.swapaxes(1,2)+T@dT.swapaxes(1,2);j=.5*np.einsum('pij,pji->p',inv,dG)
    dC=j[:,None,None]*C-C@dG@inv
    D=o['D'];v=o['vel'];fac=o['fac'];test=o['test'];k=MODES
    rhs=X.T@np.einsum('pi,pij->pj',dC[:,0],D)+Y.T@np.einsum('pi,pij->pj',dC[:,1],D)
    dP=solve(fac,-rhs);dtest=-2j*np.pi*test*((V@dP)@k.T)
    dnormal=-np.einsum('pai,pab,pb->pi',T,inv,np.einsum('pai,pi->pa',dT,N))
    normals=-B@inv@T
    flux=np.einsum('pi,pai->pa',N,np.cross(dnormal[:,None,:],normals))
    source=-(X.T@(dC[:,0]*v).sum(1)+Y.T@(dC[:,1]*v).sum(1))
    dv=solve(fac,source+X.T@flux[:,1]-Y.T@flux[:,0])
    mul=(dB[:,0,0]*B[:,1,1]+B[:,0,0]*dB[:,1,1]-2*B[:,0,1]*dB[:,0,1])/J-mu*j
    dv2=solve(fac,source-V.T@(mul-mul.mean()))
    flat=o['flat']
    def normalize(d):return -2*d+np.mean(flat*(2*d+j))/np.mean(flat)
    dl=normalize(V@dv);dl2=normalize(V@dv2)
    ds=-2j*np.pi*test*(D[:,0]@k.T);du=-2j*np.pi*test*(D[:,1]@k.T)
    dm=np.mean(dtest*mu[:,None]-ds*flux[:,1,None]+du*flux[:,0,None],axis=0)
    dm2=np.mean(dtest*mu[:,None]+test*mul[:,None],axis=0)
    eps=4e-5;obj=[]
    for e in (-eps,eps):
        t,n,b,_,_=bump(o['world'],T,N,B,center,direction,e)
        obj.append(poisson(t,n,b,p,L))
    fd=(obj[1]['ell']-obj[0]['ell'])/(2*eps);fm=(obj[1]['moments']-obj[0]['moments'])/(2*eps)
    return dict(weak_vs_direct_density=float(np.max(abs(dl-dl2))),direct_FD=float(np.max(abs(dl2-fd))),
                weak_FD=float(np.max(abs(dl-fd))),weak_mode_FD=float(abs(dm-fm).max()),
                direct_mode_FD=float(abs(dm2-fm).max()),mean_GB_derivative=float(mul.mean()),
                flattening_response=float(np.max(abs(dl))),curvature_mode_response=float(np.max(abs(dm))))

def main():
    start=time.monotonic();ctx.prec=120;scene=par.ActualWorld()
    cfg=fixed.parameters()
    q=base.h.grid(181,93,(.127,.383));initial=par.fundamental(scene.six(Fraction(0),q))
    A0=initial['area']+cfg['offset'][0]*initial['slope']
    rows=[];arrays={}
    for lay,(nx,ny,sx,sy) in enumerate(((97,53,26,14),(145,79,36,20),(195,105,48,26))):
        p=base.h.grid(nx,ny,(.455,.291));L=base.primitives(p,sx,sy)
        for j,t in enumerate((Fraction(0),Fraction(7,8),Fraction(1))):
            W=scene.six(t,p);D=par.fundamental(W,initial['sign']);n=D['N'];T=D['T'];J=D['J'];N=initial['sign']*n
            B=np.einsum('pij,pj->pi',W[:,3:],n)[:,[0,1,1,2]].reshape(-1,2,2)
            d=float(np.interp(float(t),cfg['time'],cfg['offset']));sf=np.sqrt(A0/(D['area']+d*D['slope']))
            zz=sf*(D['X']+d*n);tt=sf*(T+d*D['Nt'])
            bb=initial['sign']*sf*(B-d*B@np.linalg.solve(T@T.swapaxes(1,2),B))
            o=poisson(tt,N,bb,p,L);o['world']=zz
            derivative=compare(o,p,L,zz[nx//2],np.array([3.,-4.,2.])/np.sqrt(29))
            row=dict(layout=[nx,ny,sx,sy],phase=str(t),state=o['vals'],derivative=derivative)
            print('ACTUAL FOURIER CURVATURE AND FLATTENING',row,flush=True);rows.append(row)
            arrays[f'modes_{lay}_{j}']=o['hat'];arrays[f'period_{lay}_{j}']=o['H']
            if lay==2:
                arrays[f'scalar_potential_{j}']=o['v']
                arrays[f'marked_periodic_lifts_{j}']=o['P']
    out=dict(layouts=3,phases=[0,.875,1],finest=rows[-3:],seconds=time.monotonic()-start)
    np.savez_compressed('three-actual-weak-flattening-potentials-and-curvature-moment-responses.npz',**arrays)
    Path('checked-signed-curvature-fluxes-harmonic-moments-and-the-entire-flattening-field.json').write_text(json.dumps(dict(summary=out,all=rows)))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
