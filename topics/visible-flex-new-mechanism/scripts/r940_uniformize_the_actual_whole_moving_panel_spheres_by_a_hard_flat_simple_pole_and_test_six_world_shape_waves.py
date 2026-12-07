"""Whole marked spheres via a meromorphic simple pole in a genuinely flat hard patch."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.special import sph_harm_y
from scipy.spatial import cKDTree


def log(key, value):
    print(key, json.dumps(value, allow_nan=False), flush=True)


def unit(a):
    return a / np.maximum(np.linalg.norm(a, axis=-1, keepdims=True), 1.e-300)


def periodic(x, period):
    return (x + .5 * period) % period - .5 * period


def moving_panel(w, normals, s, period, t):
    nr, na = w.shape[:2]
    out = w.copy()
    z = w[:, :, 0, 1]
    ell = periodic(s - (period / 4 - 2 + t), period)[None, :]
    u = 1 - (ell ** 2 + z ** 2) / 1.04 ** 2
    ok = u > 0
    if not np.any(ok):
        raise ValueError("The actual circular panel does not hit the retained sphere")
    ii, jj = np.nonzero(ok)
    ell, y, u = np.broadcast_to(ell, z.shape)[ok], z[ok], u[ok]
    raw = w[ok]
    ey = raw[:, :, 1]
    center_id = na // 4
    middle = nr // 2
    center = w[middle, center_id, 0] - 300 * normals[middle, center_id]
    plane = raw.copy()
    plane[:, 0] -= center
    plane[:, :, 1] = 0
    plane /= 300
    radius_error = float(np.max(abs(np.linalg.norm(plane[:, 0], axis=1) - 1)))
    if radius_error > 1e-8:
        raise ValueError(("Circular foot disagrees with material seat", radius_error))
    a2 = 1.04 ** 2
    h = -.055 * u ** 4
    xl = np.array([1., 0.])
    du = -2 * (ell[:, None] * xl + y[:, None] * ey[:, 1:3]) / a2
    dh = (-.22 * u ** 3)[:, None] * du
    add = np.zeros_like(raw)
    add[:, 0] = h[:, None] * plane[:, 0]
    for i in range(2):
        add[:, 1+i] = dh[:, i, None]*plane[:, 0] + h[:,None]*plane[:,1+i]
    for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
        ddu = -2*(xl[i]*xl[j] + ey[:,1+i]*ey[:,1+j] + y*ey[:,k])/a2
        ddh = -.66*u**2*du[:,i]*du[:,j]-.22*u**3*ddu
        add[:,k] = ddh[:,None]*plane[:,0]+dh[:,i,None]*plane[:,1+j]+dh[:,j,None]*plane[:,1+i]+h[:,None]*plane[:,k]
    out[ok] += add
    return out, dict(changed_cells=len(ii), circular_radius_relative_error=radius_error)


def triangles(nr, na):
    a = np.arange((nr-1)*na).reshape(nr-1,na)
    b = np.roll(a,-1,axis=1)
    top=np.arange(na); bottom=(nr-1)*na+top
    return np.concatenate([np.stack([a,b,a+na],axis=-1).reshape(-1,3),
                           np.stack([b,b+na,a+na],axis=-1).reshape(-1,3),
                           np.stack([np.full(na,nr*na),np.roll(top,-1),top],axis=-1),
                           np.stack([np.full(na,nr*na+1),bottom,np.roll(bottom,-1)],axis=-1)])


def physical(v, f):
    q=v[f]
    normal=np.cross(q[:,1]-q[:,0],q[:,2]-q[:,0])
    double=np.linalg.norm(normal,axis=1)
    if np.min(double)<=0:raise ValueError("Degenerate physical triangle")
    rows=[];cols=[];vals=[]
    for i in range(3):
        j=(i+1)%3;k=(i+2)%3
        c=np.sum((q[:,j]-q[:,i])*(q[:,k]-q[:,i]),axis=1)/(2*double)
        rows.extend([f[:,j],f[:,k],f[:,j],f[:,k]])
        cols.extend([f[:,j],f[:,k],f[:,k],f[:,j]])
        vals.extend([c,c,-c,-c])
    stiff=coo_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),shape=(len(v),len(v))).tocsc()
    return stiff,.5*double


def chi_parts(r):
    inner, outer=.26,.80
    u=np.clip((r-inner)/(outer-inner),0.,1.)
    # 1 minus the integrated beta(6,6) density
    c=1-(462*u**6-1980*u**7+3465*u**8-3080*u**9+1386*u**10-252*u**11)
    cp=-2772*u**5*(1-u)**5/(outer-inner)
    cpp=-13860*u**4*(1-u)**4*(1-2*u)/(outer-inner)**2
    return c,cp,cpp


class Surface:
    def __init__(self,w,pole,s,period,t,rs,angs):
        self.nr,self.na=len(rs),len(angs)
        closest=int(np.argmin(np.linalg.norm(pole[:,0]-w[rs[0],:,0].mean(axis=0),axis=1)))
        self.v=np.concatenate([w[rs][:,angs,0].reshape(-1,3),pole[[closest,1-closest],0]])
        self.f=triangles(self.nr,self.na)
        self.ss=np.tile(s[angs],len(rs)); self.period=period
        self.ww=w
        self.rows=rs;self.angs=angs
        self.lat=w[rs,0,0,1]
        self.src=period*.75-2+t
        self.s=s[angs]
        self.z=np.concatenate([periodic(self.ss-self.src,period)+1j*self.v[:-2,1],[20+20j,20+20j]])
        self.stiff,self.area=physical(self.v,self.f)
        mid=len(rs)//2
        # Only central-world flat-cylinder points carry the meromorphic source.
        self.flat=np.r_[np.repeat(np.abs(rs-(len(w)//2))<=np.max(abs(rs[np.abs(self.lat)<1.081]-len(w)//2)),self.na),[False,False]]
        self.boundrow=int(np.argmin(abs(self.lat-1.08)))
        self.verts=np.arange(self.nr*self.na).reshape(self.nr,self.na)

    def solve(self):
        z=self.z; f=self.f
        active=np.all(self.flat[f],axis=1)&(np.max(abs(z[f]),axis=1)<1.8)
        candidate=f[active]
        zc=z[candidate]
        mask=np.max(abs(zc[:,1:]-zc[:,:1]),axis=1)<1.4
        candidate=candidate[mask];zc=zc[mask]
        A=.5*abs(np.imag(np.conj(zc[:,1]-zc[:,0])*(zc[:,2]-zc[:,0])))
        rhs=np.zeros(len(z),complex)
        # Seven-point degree-five quadrature on true Euclidean material triangles.
        quad=[([1/3]*3,.225)]
        for a,b,wt in [(.059715871789770,.470142064105115,.132394152788506),
                       (.797426985353087,.101286507323456,.125939180544827)]:
            for k in range(3):
                h=np.full(3,b);h[k]=a;quad.append((h,wt))
        # Subtriangles also improve resolution of the cutoff on the coarse verification grid.
        e=np.eye(3);m01=(e[0]+e[1])/2;m12=(e[1]+e[2])/2;m20=(e[2]+e[0])/2
        parts=[np.array(v) for v in [(e[0],m01,m20),(m01,e[1],m12),(m20,m12,e[2]),(m01,m12,m20)]]
        for sub in parts:
            for bc,weight in quad:
                b=np.asarray(bc)@sub
                zz=zc@b;r=np.maximum(abs(zz),1e-15)
                _,cp,cpp=chi_parts(r)
                lap=(cpp-cp/r)*np.conj(zz)/r**2
                for k in range(3):
                    np.add.at(rhs,candidate[:,k],.25*A*weight*b[k]*lap)
        forcing_imbalance=abs(rhs.sum())
        mass=np.bincount(f.ravel(),np.repeat(self.area/3,3),minlength=len(z))
        rhs-=rhs.sum()*mass/mass.sum()
        lu=splu(self.stiff[:-1,:-1].tocsc());a=lu.solve(np.stack([rhs.real[:-1],rhs.imag[:-1]],axis=1))
        reg=np.r_[a[:,0]+1j*a[:,1],0j]
        c=chi_parts(abs(z))[0]*self.flat
        # Prescribe the complex tangent with a periodic trigonometric interpolant on the actual flat row.
        bd=self.verts[self.boundrow]; val=reg[bd].copy()
        near=c[bd]>0
        val[near]+=c[bd][near]/z[bd][near]
        freq=2*np.pi*np.fft.fftfreq(self.na,d=self.period/self.na)
        vhat=np.fft.fft(val)/self.na
        exp=np.exp(1j*freq*(self.src-self.s[0]))
        vp=np.sum(vhat*exp); vt=np.sum(1j*freq*vhat*exp)
        if abs(vt)<1e-9:raise ValueError("Vanishing normalized hard tangent")
        num=c+(reg-vp)*z
        den=vt*z
        ep=(abs(z)<1e-14)&(c>0)
        num[ep]=1;den[ep]=0
        den2=abs(num)**2+abs(den)**2
        Q=np.stack([2*np.real(num*np.conj(den)),2*np.imag(num*np.conj(den)),abs(num)**2-abs(den)**2],axis=1)/den2[:,None]
        a,b,d=Q[f[:,0]],Q[f[:,1]],Q[f[:,2]]
        signed=np.sum(a*np.cross(b,d),axis=1)
        orient=1 if signed.sum()>0 else -1
        deg=2*np.arctan2(signed,1+np.sum(a*b+b*d+d*a,axis=1)).sum()/(4*np.pi)
        diag=dict(physical_vertices=len(z),physical_faces=len(f),flat_source_load_defect=float(forcing_imbalance),hard_row_y=float(self.lat[self.boundrow]),
                  tangent_magnitude=float(abs(vt)),degree=float(deg),nonpositive_faces=int(np.sum(orient*signed<=0)),minimum_signed_determinant=float(np.min(orient*signed)),
                  conformal_pole_anchor=float(abs(self.src)))
        return Q,diag


def moments(q,faces,area,orders):
    qf=unit(np.sum(q[faces],axis=1))
    th=np.arccos(np.clip(qf[:,2],-1,1));ph=np.arctan2(qf[:,1],qf[:,0]);ys=[]
    for l in range(orders+1):
        for m in range(-l,l+1):
            if m<0: v=np.sqrt(2)*sph_harm_y(l,-m,th,ph).imag
            elif m>0:v=np.sqrt(2)*sph_harm_y(l,m,th,ph).real
            else:v=sph_harm_y(l,0,th,ph).real
            ys.append(v)
    H=np.stack(ys,axis=1)
    return area@H,H


def evaluate(w,pole,s,period,t,rs,angs,order,with_hemi=False):
    surf=Surface(w,pole,s,period,t,rs,angs)
    q,report=surf.solve()
    m,H=moments(q,surf.f,surf.area,order)
    return m,H,q,surf,report


def geometry(w,pole,nrml,d,r,mask_skip=None):
    V=np.concatenate([w.reshape(-1,6,3),pole]);X=V[:,0]
    T1,T2=V[:,1],V[:,2]
    n=unit(np.cross(T1,T2)); ref=np.concatenate([nrml.reshape(-1,3),n[-2:]])
    n*=np.where(np.sum(ref*n,axis=1)>=0,1.,-1.)[:,None]
    # At each polar point choose the outward hemisphere explicitly.
    for k in [-2,-1]:
        if n[k,1]*X[k,1]<0:n[k]*=-1
    B=np.einsum('ij,ikj->ik',n,V[:,3:])
    G=np.stack([np.sum(T1*T1,axis=1),np.sum(T1*T2,axis=1),np.sum(T2*T2,axis=1)],axis=1)
    det=G[:,0]*G[:,2]-G[:,1]**2
    center=X-r*n; delta=center.copy();delta[:,1]-=np.clip(center[:,1],-3.16,3.16)
    first=(B[:,0]*G[:,2]+B[:,2]*G[:,0]-2*B[:,1]*G[:,1])/det
    second=(B[:,0]*B[:,2]-B[:,1]**2)/det
    curvature=.5*(abs(first)+np.sqrt(np.maximum(0.,first**2-4*second)))
    use=np.ones(len(X),bool) if mask_skip is None else ~np.r_[mask_skip.ravel(),False,False]
    return dict(max_abs_curvature=float(max(curvature)),minimum_relative_focal=float(1-r*max(curvature)),
                minimum_det_g=float(np.min(det)),max_point_diameter_bound=float(2*max(np.linalg.norm(X,axis=1))),
                max_inner_diameter_bound=float(2*(max(np.linalg.norm(center,axis=1))+r)),
                minimum_support_on_bare_part=float(np.min(np.sum(n[use]*delta[use],axis=1))))


def wave(w,pole,c,R,n0,axis,k,sine):
    V=np.concatenate([w.reshape(-1,6,3),pole]);d=V[:,0]-c
    ids=np.flatnonzero(np.sum(d*d,axis=1)<R*R)
    F=V[ids];x=d[ids];b=1-np.sum(x*x,axis=1)/R**2
    e=np.eye(3)[axis];u=k*(x@e)
    tr=np.sin(u) if sine else np.cos(u);trp=np.cos(u) if sine else -np.sin(u)
    db=-2*x/R**2
    val=b**5*tr/k
    grad=5*b[:,None]**4*db*tr[:,None]/k+b[:,None]**5*trp[:,None]*e
    H=(20*b[:,None,None]**3*db[:,:,None]*db[:,None,:]-10*b[:,None,None]**4*np.eye(3)/R**2)*tr[:,None,None]/k
    H+=5*b[:,None,None]**4*trp[:,None,None]*(db[:,:,None]*e+e[:,None]*db[:,None,:])
    H-=k*b[:,None,None]**5*tr[:,None,None]*e[:,None]*e[None,:]
    scal=np.zeros((len(ids),6));scal[:,0]=val
    for i in [1,2]:scal[:,i]=np.sum(grad*F[:,i],axis=1)
    for a,i,j in [(3,1,1),(4,1,2),(5,2,2)]:scal[:,a]=np.einsum('ik,ikl,il->i',F[:,i],H,F[:,j])+np.sum(grad*F[:,a],axis=1)
    return ids,scal[:,:,None]*n0


def faces_check(w,pole,nn,faces):
    X=np.concatenate([w[:,:,0].reshape(-1,3),pole[:,0]])
    N=np.concatenate([nn.reshape(-1,3),unit(np.cross(pole[:,1],pole[:,2]))])
    for i in [-2,-1]:
        if N[i,1]*X[i,1]<0:N[i]*=-1
    val=[]
    for first in range(0,len(faces),50000):
        f=faces[first:first+50000];e=X[f[:,1]]-X[f[:,0]];g=X[f[:,2]]-X[f[:,0]]
        val.append(np.sum(np.cross(e,g)*np.sum(N[f],axis=1),axis=1))
    val=np.concatenate(val);direction=np.sign(np.sum(val))
    return dict(orientation=int(direction),nonpositive=int(np.sum(val*direction<=0)),min_actual_area_dot=float(np.min(val*direction)))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    with np.load(sys.argv[2]) as d:
        base=d['world_six_global_rows'];pole=d['pole_six'];nn=d['world_normal'];s=d['material_s'].reshape(-1);period=float(np.ravel(d['period'])[0]);allfaces=d['F'].astype(np.int32)
    nr,na=base.shape[:2];ts=cfg['times'];order=cfg['order'];diam=cfg['diameter'];r=.1*diam+.001
    print('RESTORED_RAW_PARENT',base.shape,pole.shape,nn.shape,s.shape,period,flush=True)
    assert len(s)==na and nr%2==1
    basegeo=geometry(base,pole,nn,diam,r);log('TRUE_BARE_BASELINE',basegeo)
    times=np.asarray(ts);wt=np.arange(order+1).repeat(2*np.arange(order+1)+1);weight=np.exp(-.09*wt**2)/(1+wt)**2
    for ir,(dr,ds) in enumerate(cfg['meshes']):
        rs=np.unique(np.r_[np.arange(0,nr,dr),nr-1,nr//2,np.argmin(abs(base[:,0,0,1]-1.08))]);angles=np.arange(0,na,ds)
        ms=[];diagnostics=[];scores=[]
        for ti,t in enumerate(ts):
            w,pan=moving_panel(base,nn,s,period,t)
            m,H,q,surf,j=evaluate(w,pole,s,period,t,rs,angles,order)
            j.update(pan);diagnostics.append(j);ms.append(m)
            if ir==0:
                active=np.linalg.norm(w[:,:,0]-base[:,:,0],axis=2)>0
                j['all_physical_faces']=faces_check(w,pole,nn,allfaces)
                j['full_decorated_geometry']=geometry(w,pole,nn,diam,r,active)
            np.savez_compressed(out/f'sphere-gauge-grid{ir}-time{ti}.npz',Q=q,moments=m,rows=rs,angles=angles,phase=t,faces=surf.f,world=surf.v)
            log('ACTUAL_WHOLE_SPHERE_PHASE',dict(grid=ir,time=t,**j))
        ms=np.array(ms);res=ms-ms.mean(axis=0);J=.5*np.mean((res**2*weight).sum(axis=1));log('WHOLE_SPHERICAL_AREA_VARIANCE',dict(grid=ir,J=J,orders=order,area=ms[:,0].tolist()))
        if ir==0:continue
        for ti in range(1,len(ts)-1):
            t=ts[ti];w,_=moving_panel(base,nn,s,period,t);m,H,q,surf,j=evaluate(w,pole,s,period,t,rs,angles,order)
            pressure=H@(weight*res[ti]);xx=surf.v[surf.f].mean(axis=1)
            # A whole world support above the hard cylinder and in the interior time range leaves both macro endpoints intact.
            eligible=(abs(xx[:,1])>1.65)&(np.linalg.norm(xx,axis=1)<4.65)
            pos=np.where(eligible,pressure,np.inf).argmin()
            scores.append((pressure[pos],ti,xx[pos].copy()))
        value,ti,c=min(scores,key=lambda rec:rec[0]);t=ts[ti];R=cfg['wave_radius'];k=cfg['frequency']
        w,pan=moving_panel(base,nn,s,period,t);alln=nn.reshape(-1,3);cw=base[:,:,0].reshape(-1,3);n0=alln[np.argmin(np.linalg.norm(cw-c,axis=1))]
        log('ACTUAL_NEGATIVE_SPHERICAL_PRESSURE',dict(value=float(value),time=t,center=c.tolist(),normal=n0.tolist(),radius=R,distance_from_hard_height=float(abs(c[1])-1.08-R)))
        best=None;trials=[]
        for axis in range(3):
            for sine in [False,True]:
                ids,D=wave(w,pole,c,R,n0,axis,k,sine)
                for sign in [-1,1]:
                    eps=sign*cfg['step']
                    W=np.concatenate([w.reshape(-1,6,3),pole]);W[ids]+=eps*D;wp=W[:-2].reshape(w.shape);pp=W[-2:]
                    m,H,q,surf,j=evaluate(wp,pp,s,period,t,rs,angles,order)
                    ml=ms.copy();ml[ti]=m;dres=ml-ml.mean(axis=0);newJ=.5*np.mean((dres**2*weight).sum(axis=1))
                    # Restore the inherited carrier on the panel before applying its capsule certificate condition. The true stationary patch uses the rolling-disk insertion lemma.
                    b=np.concatenate([base.reshape(-1,6,3),pole]);b[ids]+=eps*D
                    geo=geometry(b[:-2].reshape(base.shape),b[-2:],nn,diam,r)
                    ok=(geo['minimum_relative_focal']>=-2e-9 and geo['max_point_diameter_bound']<=diam+2e-9 and geo['max_inner_diameter_bound']<=diam+2e-9 and geo['minimum_support_on_bare_part']>=-2e-9 and geo['minimum_det_g']>0)
                    face_guard=faces_check(wp,pp,nn,allfaces);ok=ok and face_guard['nonpositive']==0
                    entry=dict(axis=axis,sine=sine,step=eps,full_actual_face_guard=face_guard,J=newJ,change=newJ-J,feasible_mesh=bool(ok),map=j,geometry=geo)
                    trials.append(entry);log('TRUE_WORLD_SPHERE_WAVE',entry)
                    if ok and j['nonpositive_faces']==0 and (best is None or newJ<best[0]):
                        best=(newJ,axis,sine,eps)
                        np.savez_compressed(out/'best-physical-world-wave.npz',changed_stations=ids,physical_six_increment=eps*D,global_closed_Q=q,center=c,frequency=k,normal=n0,radius=R,accepted_phase=t,world_moments=ml)
        report=dict(reference_diameter=diam,r=r,phases=ts,objective=J,moments=ms.tolist(),grids=cfg['meshes'],phase_charts=diagnostics,waves=trials,best=best,
                    true_closed_common_metric_certified=False)
        (out/'complete-phase-and-wave-receipt.json').write_text(json.dumps(report,indent=2)+'\n')


if __name__=='__main__':
    main()
