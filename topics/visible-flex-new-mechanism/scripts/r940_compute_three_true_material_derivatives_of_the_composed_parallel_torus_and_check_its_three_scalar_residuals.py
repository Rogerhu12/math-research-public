"""Material jets of all actual physical layers and strong residuals in one chart.

Store bivariate Taylor coefficients through degree three to differentiate the
normal of the original world surface twice. The resulting offset tangential
second derivatives are essential in the divergence of its conductivity.
"""
from pathlib import Path
from fractions import Fraction
from math import factorial
import json,time
import numpy as np
from scipy.interpolate import BSpline
from flint import ctx
import r940_solve_the_curvature_flattening_equation_and_differentiate_entire_harmonic_area_fields_on_the_repaired_world_torus as curvature
par=curvature.par
import r940_prove_the_complete_compact_world_field_has_an_embedded_regular_constant_parallel_torus_on_every_time_interval as fixed
base=par.base
orders=[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2),(3,0),(2,1),(1,2),(0,3)]
index={q:i for i,q in enumerate(orders)}
products=[[(index[(i,j)],index[(a-i,b-j)]) for i in range(a+1) for j in range(b+1)] for a,b in orders]
SP=BSpline.basis_element(np.arange(7.),extrapolate=False)

def multiply(a,b):
    return np.stack([sum(a[:,i]*b[:,j] for i,j in pairs) for pairs in products],axis=1)
def dot(a,b):return multiply(a,b).sum(axis=-1,keepdims=True)
def const(a,b):
    out=a.copy();out[:,0]+=b
    return out
def exp(a):
    b=a.copy();b[:,0]=0.;bb=multiply(b,b)
    return np.exp(a[:,0:1])*const(b+bb/2+multiply(bb,b)/6,1.)
def invsqrt(a):
    norm=a[:,0:1];b=a/norm;b[:,0]=0.;bb=multiply(b,b)
    return const(-b/2+3*bb/8-5*multiply(bb,b)/16,1.)/np.sqrt(norm)
def fifth_positive(a):
    z=multiply(a,a);q=multiply(multiply(z,z),a)
    return np.where(a[:,0:1]>0,q,0.)
def tangent(a,k):
    out=np.zeros_like(a)
    for i,(s,u) in enumerate(orders[:6]):
        v=(s+int(k==0),u+int(k==1))
        out[:,i]=v[k]*a[:,index[v]]
    return out
def cross(a,b):
    return np.stack([sum(np.cross(a[:,i],b[:,j]) for i,j in pairs) for pairs in products],axis=1)

def raw(mp,p):
    n=np.array(mp.under.data.shape[:2]);s=p%1*n;h=s-np.floor(s);i,j=np.floor(s).T.astype(int)
    co=mp.under.data[i,j].astype(float)/mp.under.denom;out=[]
    for a,b in orders:
        coef=np.diff(np.diff(co,n=a,axis=1),n=b,axis=2)
        fac=(factorial(5)/factorial(5-a)/factorial(a))*n[0]**a*(factorial(5)/factorial(5-b)/factorial(b))*n[1]**b
        out.append(fac*np.einsum('pi,pj,pijc->pc',base.h.bernstein(h[:,0],5-a),base.h.bernstein(h[:,1],5-b),coef))
    return np.stack(out,axis=1)

def ambient_gaussians(w,src,iv,A):
    y=w@A.T
    for c,b,M in src:
        d=const(w,-c)
        y+=multiply(exp(-iv/2*dot(d,d)),const(d@M.T,b))
    return y

def first_layers(mp,p):
    one,two,last=base.h.pieces(mp)
    w=ambient_gaussians(raw(mp,p),one,float(mp.u1),base.h.numbers(mp.under.Aworld))
    w=ambient_gaussians(w,two,float(mp.u2),np.eye(3))*float(mp.s);y=w@base.h.numbers(mp.lin).T
    for c,n,k,iv in last:
        d=const(w,-c);t=d-(d@n)[:,:,None]*n
        y+=k*.5*multiply(exp(-iv/2*dot(d,d)),dot(t,t))*n
    return y

def all_jets(scene,t,p,offset):
    mp=base.h.dom.Map(scene.world,scene.repair['controls'],scene.repair['labels'],t)
    co=np.array([np.interp(float(t),scene.parent['time'],c) for c in scene.parent['coef'].T])
    anchors=first_layers(mp,scene.parent['labels'])
    an=np.cross(anchors[:,1],anchors[:,2]);an/=np.linalg.norm(an,axis=1)[:,None]
    Aff=np.eye(3)+np.einsum('a,aij->ij',co[:5],scene.parent['affine_basis'])
    j=min(int(16*t),15);d=float(16*t-j);out=[];original=[]
    for pp in np.array_split(p,(len(p)+1791)//1792):
        f=first_layers(mp,pp);r=f@Aff.T
        for v,n,a in zip(anchors[:,0],an,co[5:]):
            h=const(f,-v);r+=a*exp(-.5/base.SCALE**2*dot(h,h))*n
        z=r.copy()
        for k,theta in ((j,1-d),(j+1,d)):
            if not theta:continue
            for v,n,(b0,b2) in zip(scene.new['centers'][k],scene.new['normals'][k],scene.new['coef'][k].reshape(-1,2)):
                if b0==0. and b2==0.:continue
                n=n/np.linalg.norm(n);h=const(r,-v);s=dot(h,h)
                if b0:z+=theta*b0*fifth_positive(const(-s/par.restore.VALUE_WIDTH**2,1.))*n
                if b2:
                    g=h-(h@n)[:,:,None]*n
                    z+=theta*b2/2*multiply(dot(g,g),fifth_positive(const(-s/par.restore.CURVATURE_WIDTH**2,1.)))*n
        g=cross(tangent(z,0),tangent(z,1));N=multiply(g,invsqrt(dot(g,g)))*scene.outward
        q=z[:,:6].copy()+offset*N[:,:6];q[:,[3,5]]*=2
        o=z[:,:6].copy();o[:,[3,5]]*=2;out.append(q);original.append(o)
    return np.concatenate(out),np.concatenate(original)

def spline_all(p,n,m):
    from scipy import sparse
    indices=[];weights=[]
    for ax,sz in enumerate((n,m)):
        v=(p[:,ax]%1)*sz;j=np.floor(v).astype(int)[:,None]+np.arange(-2,4)
        indices.append(j%sz);weights.append([np.nan_to_num(SP(v[:,None]-j+3,nu=a),nan=0.)*sz**a for a in (0,1,2)])
    col=(indices[0][:,:,None]*m+indices[1][:,None,:]).ravel()
    return [sparse.csr_matrix(((weights[0][a][:,:,None]*weights[1][b][:,None,:]).ravel(),col,36*np.arange(len(p)+1)),shape=(len(p),n*m)) for a,b in orders[:6]]

def scalar_residuals(W,controls,b):
    V,X,Y,S,T,Z=b;tan=W[:,1:3];n=np.cross(tan[:,0],tan[:,1]);J=np.linalg.norm(n,axis=1);n/=J[:,None]
    G=tan@tan.swapaxes(1,2);inv=np.linalg.inv(G);C=J[:,None,None]*inv
    II=np.einsum('pij,pj->pi',W[:,3:],n)[:,[0,1,1,2]].reshape(G.shape);mu=np.linalg.det(II)/J
    derivs=[]
    for i in (0,1):
        dT=W[:,[3+i,4+i]]
        dG=dT@tan.swapaxes(1,2)+tan@dT.swapaxes(1,2)
        derivs.append(.5*np.einsum('pij,pji->p',inv,dG)[:,None,None]*C-C@dG@inv)
    div=derivs[0][:,0]+derivs[1][:,1]
    gx=X@controls;gy=Y@controls;gx[:,:2]+=[1,0];gy[:,:2]+=[0,1]
    r=(C[:,0,0,None]*(S@controls)+2*C[:,0,1,None]*(T@controls)+C[:,1,1,None]*(Z@controls)
       +div[:,0,None]*gx+div[:,1,None]*gy)
    r[:,2]-=mu
    return [float(np.linalg.eigvalsh(C).min()),np.max(abs(r),axis=0).tolist(),np.sqrt(np.mean(r*r,axis=0)).tolist()]

def main():
    tic=time.monotonic();ctx.prec=120;scene=par.ActualWorld()
    cfg=fixed.parameters()
    src=np.load(next(Path('flattening').rglob('three-actual-weak-flattening-potentials-and-curvature-moment-responses.npz')))
    p=base.h.grid(139,77,(.319,.229))
    raw=scene.six(Fraction(0),p);F0=par.fundamental(raw);scene.outward=F0['sign']
    area=F0['area']+cfg['offset'][0]*F0['slope'];rows=[]
    sparse=spline_all(p,48,26)
    for j,t in enumerate((Fraction(0),Fraction(7,8),Fraction(1))):
        off=np.interp(float(t),cfg['time'],cfg['offset']);W,B=all_jets(scene,t,p,off);w0=scene.six(t,p)
        P=par.fundamental(w0,scene.outward);scale=np.sqrt(area/(P['area']+off*P['slope']))
        rawerr=float(abs(B-w0).max());firsterr=float(abs(W[:,1:3]-(P['T']+off*P['Nt'])).max())
        if rawerr>2e-8 or firsterr>3e-8:raise ArithmeticError((rawerr,firsterr))
        cs=np.column_stack((src[f'marked_periodic_lifts_{j}'],src[f'scalar_potential_{j}']))
        rr=scalar_residuals(W*scale,cs,sparse)
        row=dict(time=str(t),complete_raw_six_check=rawerr,offset_first_check=firsterr,conductivity_and_three_strong_residuals=rr)
        rows.append(row);print('TRUE PHYSICAL RESIDUALS',row,flush=True)
    out=dict(held_points=len(p),phases=rows,seconds=time.monotonic()-tic)
    Path('three-entire-strong-material-residual-samples-on-the-parallel-torus.json').write_text(json.dumps(out))
    print('RESULT '+json.dumps(out,separators=(',',':')),flush=True)
if __name__=='__main__':main()
