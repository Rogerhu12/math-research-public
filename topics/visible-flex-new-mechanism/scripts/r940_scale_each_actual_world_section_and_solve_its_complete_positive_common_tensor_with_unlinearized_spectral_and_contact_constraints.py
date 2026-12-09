"""Actual time-dependent world scales and one complete positive common tensor.

For fixed relative tolerance, squared section scales and all material
tensor coefficients enter both spectral inequalities affinely. A sampled
inverse cut radius k of the unscaled physical family gives a linear lower
bound s(t)^2 >= (D0 k / 10)^2. No old metric certificate is transported.
"""
from pathlib import Path
import numpy as np
from fractions import Fraction
from scipy.optimize import linprog
from scipy.spatial import ConvexHull,distance
from scipy.sparse import csr_matrix,vstack
from flint import arb,ctx
from geometry import Basis
from registered_harmonic_balanced import points,mix
from direct_positive_harmonic_torus import SH,DEN,direct_diameter,sparse_weights
from certify_complete_areas_and_material_motion import at,quadratic
from constant_area_parallel_repair import report
from joint_after_post_parallel import compiled
TAR=(11,13);NC=int(np.prod(TAR))
def timebasis(knots,t):
    i=np.clip(np.searchsorted(knots,t,side='right')-1,0,len(knots)-2)
    h=(t-knots[i])/(knots[i+1]-knots[i]);h=h*h*(3-2*h)
    return int(i),np.array([1.-h,h])
def endpoints(K,wr,shift,n,D,den=2**32):
    sc=(arb(int(n))/den).sqrt();grid=points((25,29))
    X,Y=[Basis(z,*SH,0).jets(k.astype(float)/DEN)[:,0] for z,k in ((grid,K[0]),(grid+shift,K[-1]))]
    out=[]
    for sg,w in zip((1,-1),wr):
        weights=sparse_weights(X,np.sqrt(n/den)*Y,w);ids=np.flatnonzero(weights>1e-13)
        z=grid[ids];y=z+shift
        A=[at(K[0],q,DEN) for q in z];B=[[sc*b for b in at(K[-1],q,DEN)] for q in y]
        a,b,c=quadratic(A,B,dict(labels=list(range(len(ids))),weights=weights[ids].tolist(),sign=sg))
        e=max(sum(abs(Fraction(float(y[i,j]))-Fraction(float(z[i,j]))-Fraction(float(shift[j]))) for j in range(2)) for i in range(len(ids)))
        L=3*sum(SH[i]*int(abs(np.roll(K[-1],-1,axis=i)-K[-1]).max()) for i in range(2))
        out.append(float((((a+b-2*c).sqrt()-sc*L*e.numerator/(e.denominator*DEN))/D).lower()))
    cloud=points((57,67),.213);yy=Basis(cloud,*SH,0).jets(K[-1].astype(float)/DEN)[:,0]
    hull=ConvexHull(yy).vertices;e=distance.cdist(yy[hull],yy[hull]);i,j=np.unravel_index(e.argmax(),e.shape)
    aa=at(K[-1],cloud[hull[i]],DEN);bb=at(K[-1],cloud[hull[j]],DEN)
    gap=(sc*sum((u-v)**2 for u,v in zip(aa,bb)).sqrt()-D)/2
    return [*out,float(gap.lower())]
def evaluate_world(K,ts,t,q,bt,f,fun,r):
    W=bt.jets(mix(ts,t,K)/DEN);X=W[:,0];T=W[:,1:3]
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None];g=T@T.swapaxes(1,2)
    H=(W[:,3:]@N[:,:,None])[:,:,0][:,[0,1,1,2]].reshape(-1,2,2)
    A=np.linalg.inv(np.linalg.cholesky(g));k=np.linalg.eigvalsh(A@H@A.swapaxes(1,2))
    e=np.empty_like(k);ids=np.empty(k.shape,np.int32);fun(len(q),np.ascontiguousarray(X),np.ascontiguousarray(N),e,ids)
    z=(q-mix(f['shift_time'],t,f['registered_shift']))%1.
    dens=np.exp(Basis(z,21,25,0).jets(f['rho'])[:,0,0])
    P=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(f['H0'])))
    Z=(P@T)/np.sqrt(dens)[:,None,None]
    return Z@Z.swapaxes(1,2),r*np.max(abs(k)),r*np.max(abs(e)),Basis(z,*TAR,0).b[0]
def spectrum(S,B,u,c):
    C=(B@c.reshape(NC,3))[:,[0,1,1,2]].reshape(-1,2,2)+np.eye(2)
    V=np.linalg.inv(np.linalg.cholesky(C));e,d=np.linalg.eigh(u*(V@S@V.swapaxes(1,2)))
    return e,V.swapaxes(1,2)@d
def price(stages,x):
    sc=x[:-3*NC];C=x[-3*NC:];values=[];dirs=[]
    for S,B,it,w,geo in stages:
        u=1+w@sc[it:it+2];ev,d=spectrum(S,B,u,C)
        values.append(ev);dirs.append(d)
    return values,dirs
def actual_eps(values):return max(max(1.-v[:,0].min(),v[:,1].max()-1.) for v in values)
def specrow(stages,j,i,s,v,eps,nt):
    S,B,jt,w,_=stages[j];v=v/np.linalg.norm(v);vr=np.array([v[0]**2,2*v[0]*v[1],v[1]**2])
    n=v@S[i]@v
    b=B.getrow(i)
    fac=1+s*eps
    # upper s=+1: n lambda <= (1+eps)(I+C)
    # lower s=-1: (1-eps)(I+C) <= n lambda.
    idx=np.r_[jt,jt+1,(nt+3*b.indices[:,None]+np.arange(3)).ravel()]
    a=np.r_[s*n*w,(-s*fac*b.data[:,None]*vr).ravel()]
    return csr_matrix((a,(np.zeros(len(a),int),idx)),shape=(1,nt+3*NC)),s*(fac-n)
def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    f=np.load(p/'all_pair_compatible_physical_torus_and_one_material_translation_path_with_positive_density.npz')
    old=np.load(p/'whole_harmonic_material_atlas_and_positive_common_density_on_the_balanced_parallel.npz')
    K=f['world'];ts=f['time'];nD,dD=direct_diameter(K[0]);r=nD/(10*dD);fun=compiled()
    known=f['independent_time'];contact=f['values'][:,2:].max(1)
    tbank=np.unique(np.r_[ts[::6],f['section_time'],(np.arange(67)+.456)/67,1.,0.])
    tk=np.unique(np.r_[known,tbank,ts[::4],1.]);nt=len(tk)
    q=np.vstack((points((31,37),.219),np.unique(f['feet'][::4].reshape(-1,2),axis=0)))
    # The previous directed active feet are exact material parameters of
    # the older direct net; retain them as additional test directions.
    import json
    hot=json.loads((p/'between_site_true_contact_prices_at_the_actual_new_initial_chord.json').read_text())
    extra=[]
    for c in hot['cases']:
        for typ,row in enumerate(c['material_fraction_and_ray']):
            extra.append(row[2:4])
            if typ==1:extra.append(row[4:6])
    q=np.vstack((q,extra));b=Basis(q,*SH,2);stage=[];geom={}
    for t,k in zip(known,contact):geom[float(t)]=float(k)
    for t in tbank:
        S,k,e,B=evaluate_world(K,ts,t,q,b,f,fun,r)
        j,w=timebasis(tk,t);stage.append((S,B,j,w,(k,e)))
        geom[float(t)]=max(geom.get(float(t),0.),k,e)
    initial=geom[0.]
    gprice=max(.994,initial*1.00001)
    rows=[];rhs=[]
    def add(i,a,c):
        rows.append(csr_matrix((a,(np.zeros(len(i),int),i)),shape=(1,nt+3*NC)));rhs.append(float(c))
    for t,k in geom.items():
        j,w=timebasis(tk,t);add([j,j+1],-w,1.-(k/gprice)**2)
    for j in range(1,nt):
        for sg in (1.,-1.):add([j-1,j],[-sg,sg],.018+4.*(tk[j]-tk[j-1]))
    # Initial scale remains exactly one; terminal scale stays close enough
    # for direct signed-motion recertification with both original weights.
    bounds=[(0.,0.)]+[(0.,.24)]*(nt-2)+[(0.,.085)]+[(-.17,.17)]*(3*NC)
    objective=np.r_[np.ones(nt)/nt,np.zeros(3*NC)]
    def lp(R,H):
        return linprog(objective,A_ub=vstack(R,format='csr'),b_ub=np.asarray(H),bounds=bounds,method='highs')
    initialsol=lp(rows,rhs)
    if not initialsol.success:raise ArithmeticError('initial-only geometry row failed '+str(initialsol.message))
    best=initialsol.x;best[-3*NC:]=0.
    bestval=actual_eps(price(stage,best)[0]);lo=.0
    cuts=[];keys=set();history=[]
    def insert(rows,directions,x,tol,nworst):
        count=0
        for j,(ev,d) in enumerate(zip(rows,directions)):
            for col,sg in ((0,-1),(1,1)):
                bad=sg*(ev[:,col]-1.)-tol
                for i in np.argsort(-bad)[:nworst]:
                    if bad[i]<=1e-7:break
                    v=d[i,:,col];v=v/np.linalg.norm(v)
                    if v[0]<0:v=-v
                    key=(j,int(i),sg,int(np.round(v[0]*10000)),int(np.round(v[1]*10000)))
                    if key in keys:continue
                    keys.add(key);cuts.append((j,int(i),sg,v));count+=1
        return count
    current,d=price(stage,best);insert(current,d,best,.2,3)
    for outer in range(8):
        eps=(bestval+lo)/2;status='iteration limit'
        rr=list(rows);hh=list(rhs)
        for j,i,sg,v in cuts:
            A,H=specrow(stage,j,i,sg,v,eps,nt);rr.append(A);hh.append(H)
        for inner in range(10):
            s=lp(rr,hh)
            if not s.success:
                if s.status==2:lo=eps;status='infeasible restricted rows'
                else:status=f'LP status {s.status}'
                break
            vals,vec=price(stage,s.x);true=actual_eps(vals)
            if true<bestval:
                bestval=true;best=s.x.copy()
            if true<=eps+2e-6:status='verified real working spectrum';break
            n=insert(vals,vec,s.x,eps,2)
            if not n:break
            for j,i,sg,v in cuts[-n:]:
                A,H=specrow(stage,j,i,sg,v,eps,nt);rr.append(A);hh.append(H)
        history.append([eps,status,bestval,lo,len(cuts)])
        print('scaled whole-world spectral level',history[-1],flush=True)
        if bestval-lo<.001:break
        if status=='iteration limit':break
    scale=np.rint((1+best[:nt])*2**32).astype(np.int64);scale[0]=2**32
    C=np.rint(best[nt:].reshape(*TAR,3)*2**32).astype(np.int64)
    hq=np.vstack((points((52,61),.347),extra,np.unique(f['feet'][::6].reshape(-1,2),axis=0)))
    hb=Basis(hq,*SH,2)
    xt=np.unique(np.r_[tk[::4],ts[::5],(np.arange(181)+.623)/181,1.,0.])
    vv=[[],[],[]];motions=[];geommax=[];worst=[]
    for t in xt:
        S,k,e,B=evaluate_world(K,ts,t,hq,hb,f,fun,r);j,w=timebasis(tk,t)
        ru=float(w@scale[j:j+2]/2**32)
        record=[]
        for vi,amp in enumerate((0.,.5,1.)):
            u=1+amp*(ru-1);ev,_=spectrum(S,B,u,amp*C.astype(float)/2**32)
            vv[vi].append([ev[:,0].min(),ev[:,1].max(),k/np.sqrt(u),e/np.sqrt(u)])
            record.append(hq[[ev[:,0].argmin(),ev[:,1].argmax()]])
        worst.append(record)
    for vi,a in enumerate((0.,.5,1.)):
        sn=(2-vi)*2**32+vi*int(scale[-1])
        m=endpoints(K,old['motion_weights'],f['registered_shift'][-1],sn,arb(nD)/dD,2**33)
        v=np.array(vv[vi]);row=[v[:,0].min(),v[:,1].max(),v[:,2].max(),v[:,3].max()]
        print('true direct world scale and one full positive tensor',a,[nD,dD],m,row,
              'initial geometry',v[0,2:].tolist(),'scale range',scale.min()/2**32,scale.max()/2**32,flush=True)
        geommax.append(row);motions.append(m)
    np.savez_compressed(o/'actual_world_scale_path_and_complete_shared_positive_torus_tensor.npz',
            scale_time=tk,squared_scale=scale,scale_denominator=2**32,tensor=C,tensor_denominator=2**32,
            check_time=xt,values=vv,feet=worst,motion=motions,D=[nD,dD])
    report(o,'exact_spectral_affine_world_scale_cone_with_true_endpoints_and_independent_contact_tests.json',
            dict(spatial_controls=3*NC,scale_knots=nt,initial_contact=initial,geometry_work_target=gprice,
            spectrum_history=history,full_independent=geommax,signed_motion=motions,uniform_tensor_floor=.66))
if __name__=='__main__':main()
