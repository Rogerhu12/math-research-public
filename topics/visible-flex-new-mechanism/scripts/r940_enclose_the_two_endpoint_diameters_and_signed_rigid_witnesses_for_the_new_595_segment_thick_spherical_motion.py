"""Enclose both diameters and both signed correspondence witnesses on the new explicit thick sphere."""
import json,sys
from pathlib import Path
import numpy as np
from numba import njit
from flint import arb,ctx
import r940_select_three_actual_spherical_marks_for_an_exactly_conformal_normalization_and_price_the_remaining_scalar_density as sph
e=sph.end;m=e.mom;mass=e.mass;dy=e.dy

@njit
def local_hessian(G,M,n):
    result=0.;h=np.pi/n
    for i in range(n):
        for j in range(2*n):
            _,box,_,_=mass.cell(G,i,j,M,h,False)
            lo=box[0,0];hi=box[0,1];assert lo>.1
            vals=np.maximum(np.abs(box[:,0]),np.abs(box[:,1]))
            g=np.hypot(vals[1],vals[2]);A=max(vals[3],vals[5])+vals[4]
            v=1/lo+(2*g+A+hi)/(lo*lo)+2*g*g/(lo**3)
            result=max(result,v)
    return result*(1+1e-12)+2e-7

def raw_diam(X,n):
    I=mass.WorldGrid.axes(None,384,False,False);Z=mass.grid(X,I);H=local_hessian(Z,mass.bounds(Z,192),192)
    I=mass.WorldGrid.axes(None,2*n,False,False);zz=mass.grid(X,I)[0,:n+1]
    a=np.pi*np.arange(2*n)/n;st=np.sin(a);ct=np.cos(a)
    x=np.stack(np.broadcast_arrays(st[:n+1,None]*ct[None],st[:n+1,None]*st[None],ct[:n+1,None]+np.zeros((1,2*n))),-1)/zz[:,:,None]
    hi,lo,_,_=e.diam_grid(x.reshape(-1,3));rad=dy(H)*arb.pi()**2/(2*n*n)
    return (lo-arb('1e-7')).union(hi+rad+arb('1e-7')),H

def true_moments(X):
    low,W,A=m.limits(X,96)
    assert low>.1 and W<1.5 and A<4
    best=None
    for h in np.arange(.010,.055,.001):
        z=6*h;u=low-W*(np.cosh(z)-1);v=u*u-(W*np.sinh(z))**2
        if min(u,v)<=.002:continue
        b=(W*np.exp(z));mx=max(b/u**3,A*np.exp(z)*(2+b*b/v)/(2*u*u))
        n=16*int(np.ceil(np.log(4*np.pi*8*mx/(1-np.exp(-h))/2e-7)/h/16))
        if best is None or n<best[0]:best=n,h
    n,h=best;assert n<=4000
    z=6*dy(h);u=dy(low)-dy(W)*(z.cosh()-1);v=u**2-(dy(W)*z.sinh())**2;assert u>0 and v>0
    b=dy(W)*z.exp();mx=max(b/u**3,dy(A)*z.exp()*(2+b*b/v)/(2*u*u))
    limb=4*arb.pi()*8*mx*(-n*dy(h)).exp()/(1-(-dy(h)).exp())
    lip=max(np.sqrt(3)/low**3+3*W/low**4,(2+W**2/low**2)/low**2+(2+W**2/low**2)*A/low**3+2*np.sqrt(3)*A*(W/low**4+W**3/low**6))
    base=max(W/low**3,A*(2+W*W/low**2)/(2*low**2))
    rd=4*np.pi*(3e-12*lip+(5e-15*n+1e-12)*base)+3e-8
    G=m.fields(X,n);v=m.integrate(G,G,G,np.array([0.]),np.array([0.]),m.fejer(n))[0,0]
    return [dy(x)+arb(0,1)*(limb+dy(rd)) for x in v],n,float((limb+dy(rd)).upper())

def signed(X,Y,weights,sgn):
    ids=np.flatnonzero(weights>0);w=[dy(weights[i]) for i in ids];sw=sum(w);w=[v/sw for v in w];arrays=[];errs=[]
    for mesh in (X,Y):
        vals=[];res=arb(0)
        for i,a in zip(ids,w):
            pt=[dy(float(x.mid())) for x in mesh[i]]
            res+=a*sum(max(abs((x-y).lower()),abs((x-y).upper()))**2 for x,y in zip(mesh[i],pt))
            vals.append(pt)
        arrays.append(vals);errs.append(res.sqrt())
    x,y=arrays
    if sgn<0:y=[[-z[0],z[1],z[2]] for z in y]
    def center(z):
        v=[sum(a*p[j] for a,p in zip(w,z)) for j in range(3)]
        return [[b-c for b,c in zip(row,v)] for row in z]
    x,y=center(x),center(y)
    C=[[sum(a*p[i]*q[j] for a,p,q in zip(w,x,y)) for j in range(3)] for i in range(3)]
    en=sum(a*sum(v*v for v in p+q) for a,p,q in zip(w,x,y))
    tr=sum(C[i][i] for i in range(3));r=[C[1][2]-C[2][1],C[2][0]-C[0][2],C[0][1]-C[1][0]]
    K=[[tr]+r]+[[r[i]]+[C[i][j]+C[j][i]-(tr if i==j else 0) for j in range(3)] for i in range(3)]
    z=np.linalg.eigvalsh([[float(a.mid()) for a in row] for row in K])[-1]
    for k in range(12):
        upper=dy(float(z+1e-10*2**k));M=[[upper*int(i==j)-K[i][j] for j in range(4)] for i in range(4)]
        for j in range(4):
            if not M[j][j]>0:break
            for i in range(j+1,4):
                for h in range(j+1,4):M[i][h]-=M[i][j]*M[j][h]/M[j][j]
        else:break
    else:raise ValueError('No positive quaternion upper matrix')
    return (en-2*upper).sqrt()-sum(errs)

def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=192
    get=lambda s:np.load(next(root.rglob(s)));sec=get('explicit-596-physical-rows-for-the-new-affine-segments.npz');proved=get('both-principal-form-pencils-on-the-connected-physical-sphere-motion.npz');assert not len(proved['remaining']) and float(proved['radius'])==.82483
    dat=get('analytic-reciprocal-sphere-6-0.npz');ax=dat['axes'];geo=get('whole-sphere-motion-along-the-geometrically-connected-physical-level-set.npz')
    wt=geo['weights'];ids=np.flatnonzero(np.max(wt,axis=0)>1e-9);wt=wt[:,ids];a=sph.unit(geo['material'][ids])
    getmap=lambda s:get(s)
    par=get('changed-complete-registered-three-integral-movie.npz');cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    donor=get('new-terminal-physical-sphere-and-registered-clock.npz');old=get('complete-sampled-physical-bridge-and-new-material-layers.npz')
    p,J=e.jointpath.maps(par,cur,bal,a,1.);p,J=e.joint.fixed_layers(p,J,old['centers'],old['layer_32'],1.);p,J=e.joint.fixed_layers(p,J,donor['centers'],donor['steps'],1.);b=sph.unit(p)
    assert len(ids)>=2 and np.min(np.linalg.norm((a[:,None]-a[None])+np.eye(len(a))[:,:,None]*2,axis=2))>.00001 and np.min(np.linalg.norm((b[:,None]-b[None])+np.eye(len(a))[:,:,None]*2,axis=2))>.00001
    coeff=sec['coeff'][[0,-1]];inputs=mass.build_samples(ax,coeff);axes=[[dy(x) for x in row] for row in ax]
    ref=[dy(x) for x in sec['reference']];delta=dy(float(sec['offset']));ends=[];details=[];diams=[]
    for i,dirs in enumerate((a,b)):
        X=inputs[:,:,i];(A,M),n,err=true_moments(X);s=(ref[1]/(M*M-4*arb.pi()*A)).sqrt();d=delta+(ref[0]-s*M)/(4*arb.pi())
        di,H=raw_diam(X,q['diameter']);D=s*di+2*d;diams.append(D);C=[dy(x) for x in coeff[i]];Y=[]
        for v in dirs:
            z=e.unit([dy(x) for x in v]);U,g=e.sphere_field(z,axes,C);w=(U*U+sum(x*x for x in g)).sqrt()
            Y.append([s*z[k]/U+d*(U*z[k]+g[k])/w for k in range(3)])
        ends.append(Y);details.append([str(D),str(s),str(d),n,err,H]);print('DIRECTED EXPLICIT THICK SPHERICAL ENDPOINT',i,details[-1],flush=True)
    good=[signed(*ends,wt[k],1-2*k) for k in range(2)];need=3*diams[0].upper()/10;haus=(diams[0].lower()-diams[1].upper())/2
    print('COMPLETE 595-SEGMENT SPHERE TUBE DIAMETER AND TWO MARKED SIGNS',.82483,str(diams[0]),str(need),[str(q) for q in good],str(haus),'marks',len(a),flush=True)
    np.savez_compressed(out/'two-new-thick-sphere-endpoints-with-signed-mark-bounds-and-physical-radii.npz',initial=a,terminal=b,weights=wt,details=np.array(details,dtype=str),lower=np.array([str(v) for v in good]),delta_E=str(haus))
if __name__=='__main__':main()
