"""Use the saved complete physical geodesics to change the pole-to-rim distance function, metric and focal defects simultaneously."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.interpolate import BSpline,PchipInterpolator
from scipy.linalg import solve as linear_solve

from joined_material import member
from geodesic_complete_disk import World
from axial_lengths import extra
from green_mixed_parent import add,setgrid,adjust_jets,raddesign,price


class Changed(World):
    def __init__(self,data,parts=10,m=12):
        super().__init__(data,1.)
        kn=np.r_[np.zeros(3),np.linspace(0,1,parts+1),np.ones(3)]
        self.bf=BSpline(kn,np.eye(len(kn)-4),3)
        self.nrad=len(kn)-10
        self.mode=np.arange(1,m+1)
        self.na=2*m+1;self.count=self.nrad*self.na
        self.delta=np.zeros((self.count,3));self.rc={}
        self.breaks=np.unique(np.r_[self.breaks,np.linspace(0,1,parts+1)])

    def design(self,r,u):
        b=self.rc.get(r)
        if b is None:
            b=[self.bf(r,j)[3:-3] for j in range(3)]
            if len(self.rc)>16:self.rc.clear()
            self.rc[r]=b
        s=np.sin(np.outer(u,self.mode));c=np.cos(np.outer(u,self.mode))
        y=np.c_[np.ones(len(u)),c,s]
        dy=np.c_[np.zeros(len(u)),-s*self.mode,c*self.mode]
        ddy=np.c_[np.zeros(len(u)),-c*self.mode**2,-s*self.mode**2]
        def mat(rad,ang):
            return (rad[None,:,None]*ang[:,None,:]).reshape(len(u),self.count)
        return [mat(b[0],y),mat(b[1],y),mat(b[0]/r,dy),mat(b[2],y),
                mat(b[1]/r-b[0]/r**2,dy),mat(b[0]/r**2,ddy)+mat(b[1]/r,y)]

    def jets(self,r,u):
        F=super().jets(r,u)
        if not self.delta.any():
            return F
        D=self.design(r,u)
        return [f+d@self.delta for f,d in zip(F,D[1:])]

    def displacement_jets(self,r,u):
        return np.stack([b@self.delta for b in self.design(r,u)])


def periodic_register(a,v,angles):
    if np.any(np.diff(a)<=0) or a[0]+2*np.pi<=a[-1]:
        raise ArithmeticError('rim azimuth is not strictly ordered')
    grid=np.r_[a[-3:]-2*np.pi,a,a[:3]+2*np.pi]
    fun=PchipInterpolator(grid,np.concatenate([v[-3:],v,v[:3]]),axis=0)
    return fun((angles-a[0])%(2*np.pi)+a[0])


def radial_load(W,fields):
    r=fields['r'];ss=fields['geodesic_state'];r0=.8e-4*512/768
    u0=fields['angle'];u0s=np.stack([u0,u0,r0*np.linalg.norm(W.jets(r0,u0)[0],axis=1),np.zeros(len(u0)),np.ones(len(u0))],axis=1)
    r=np.r_[r0,r];ss=np.concatenate([u0s[None],ss])
    rows=np.zeros((len(u0),W.count,3));last=None
    for i,(rho,state) in enumerate(zip(r,ss)):
        u,phi=state[:,:2].T;ca=np.cos(phi-u);sa=np.sin(phi-u)
        R,H,*_=W.jets(rho,u);T=ca[:,None]*R+sa[:,None]*H
        T/=np.linalg.norm(T,axis=1)[:,None]
        _,dr,da,*_=W.design(rho,u)
        current=(dr+(sa/ca)[:,None]*da)[:,:,None]*T[:,None,:]
        if last is not None:rows+=(rho-r[i-1])*(current+last)/2
        last=current
    # At the fixed original rim-point label the endpoint positions do not move.
    # The derivative of the minimizing geodesic itself drops by stationarity.
    u=ss[-1,:,0]
    D=periodic_register(u,rows,u0)/W.target_length
    v=periodic_register(u,ss[-1,:,2],u0)/W.target_length-1
    return D.reshape(len(D),-1),v


def sphere_controls(W,data):
    ts=np.unique(np.r_[np.linspace(.001,1,72),1-np.geomspace(1e-5,.15,17)])
    n=128;u=2*np.pi*np.arange(n)/n
    h,kg,rh,f,_=raddesign(ts,W.shape,W.h)
    scale=W.shape[3]*f*np.exp(h/2)/rh
    peak=[];min_density=1.e10;penalty=np.full(W.count,.02)
    for i,r in enumerate(rh):
        R,H,rr,rhess,hh=W.jets(r,u)
        Q=np.stack([R,H],axis=2);N=np.cross(R,H);N/=np.linalg.norm(N,axis=1)[:,None]
        G=Q.swapaxes(1,2)@Q
        ev,vec=np.linalg.eigh(G)
        ih=(vec*ev[:,None,:]**-.5)@vec.swapaxes(1,2)
        II=np.stack([(N*d).sum(1) for d in (rr,rhess,rhess,hh)],axis=1).reshape(n,2,2)
        kv,kw=np.linalg.eigh(ih@II@ih);kw=ih@kw
        gv=np.log(ev/scale[i]**2)
        min_density=min(min_density,float(np.sqrt(np.prod(ev,axis=1)).min()))
        B=W.design(r,u)
        penalty=np.maximum(penalty,np.sqrt(sum((np.max(np.abs(z),axis=0))**2 for z in B[1:])))
        for j in range(n):
            for d in range(2):
                peak.append((abs(kv[j,d])*.955-0.975,'k',float(kv[j,d]),i,j,kw[j,:,d]))
                peak.append((abs(gv[j,d])-.16,'g',float(gv[j,d]),i,j,vec[j,:,d]))
    take=[]
    for kind in ('k','g'):
        relevant=sorted((row for row in peak if row[1]==kind and row[0]>0),key=lambda q:-q[0])
        # Keep extrema across the full angle-radius range without dense duplicates of one tiny maximum.
        bins=set()
        for row in relevant:
            key=(row[3]//2,row[4]//3,np.sign(row[2]))
            if key in bins:continue
            bins.add(key);take.append(row)
            if len(bins)==280:break
    groups={}
    for d in take:groups.setdefault(d[3],[]).append(d)
    output={'k':[],'g':[]};err={'k':[],'g':[]}
    for i,rows in groups.items():
        ids=np.array([q[4] for q in rows]);ang=u[ids]
        R,H,rr,rhess,hh=W.jets(rh[i],ang)
        B=W.design(rh[i],ang);normal=np.cross(R,H);normal/=np.linalg.norm(normal,axis=1)[:,None]
        for a,row in enumerate(rows):
            defect,kind,value,_,_,v=row
            P=np.stack([R[a],H[a]],axis=1);T=P@v
            if kind=='g':
                q=2*(v[0]*B[1][a]+v[1]*B[2][a])[:,None]*T/np.dot(T,T)
            else:
                D=v[0]**2*rr[a]+2*v[0]*v[1]*rhess[a]+v[1]**2*hh[a]
                christ=np.linalg.solve(P.T@P,P.T@D)
                z0=(B[3][a]*v[0]**2+2*B[4][a]*v[0]*v[1]+B[5][a]*v[1]**2
                    -christ[0]*B[1][a]-christ[1]*B[2][a])
                q=(z0[:,None]*normal[a]-2*value*(v[0]*B[1][a]+v[1]*B[2][a])[:,None]*T)*.955
            output[kind].append((np.sign(value)*q).ravel());err[kind].append(defect)
    return {k:np.array(v) for k,v in output.items()},{k:np.array(v) for k,v in err.items()},np.repeat(1/np.maximum(penalty,.1),3)


def physical_report(W,data,nfull):
    ts=data['radial_nodes'] if nfull==4096 else np.unique(np.r_[np.linspace(.0001,1,93),1-np.geomspace(.00001,.12,21)])
    C=data['parent_fourier'];co=data['added_bspline'];css=data['scale'];m=int(data['mmax']);parts=int(data['parts'])
    ori=float(data['orientation']);L=W.shape[3]
    b,K,rho,f,_=raddesign(ts,W.shape,W.h)
    weights=np.gradient(ts)*f*np.exp(b);weights/=weights.sum()*nfull
    stat=None;loss=0;u=2*np.pi*np.arange(nfull)/nfull
    # All old material indices and all new physical coefficients participate.
    for k in range(0,len(ts),8):
        a=slice(k,k+8);B,F,_,_=setgrid(C,W.shape,ts[a],4096,nfull,m,parts,css)
        F+=add(B,co,nfull)+extra(rho[a],ts[a],W.shape,nfull,data['axis_control_coefficients'])
        for j,(r,t) in enumerate(zip(rho[a],ts[a])):
            # The old target-orthonormal q-Hessian differs from the plane Hessian
            # by a tangent-valued connection term whose trace vanishes.
            q=W.displacement_jets(r,u);lam=L*f[k+j]/r
            fp=1-2*W.shape[0]*t*t+W.shape[0]*t**4
            X,dr,du,drr,dru,duu=q
            F[j,0]+=X;F[j,1]+=du/lam;F[j,2]+=dr/lam
            F[j,3]+=(duu+(fp-1)*dr/r)/lam**2
            F[j,4]+=(dru+(1-fp)*du/r)/lam**2
            F[j,5]+=(drr+(1-fp)*dr/r)/lam**2
        F=adjust_jets(F,b[a])
        J,_,z=price(F,K[a],ori,weights[a,None],.955,(.12,.18,3.),False,True)
        loss+=J
        stat=z if stat is None else [min(x,y) if j in (1,3,9) else max(x,y) for j,(x,y) in enumerate(zip(stat,z))]
    return dict(log=stat[0],gram=stat[1:3],area_min=stat[3],twice_radius=stat[6],curvature=stat[8],min_K=stat[9],poisson=stat[4],det=stat[5],energy=loss)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    with np.load(member(root/str(cfg['parent_archive']),cfg['parent_member'])) as z:data={k:z[k] for k in z}
    with np.load(member(root/str(cfg['ray_archive']),'actual-geodesic-rays-and-jacobi-fields-1-192.npz')) as z:fields={k:z[k] for k in z}
    W=Changed(data);D,res=radial_load(W,fields);A,v,sc=sphere_controls(W,data)
    original=physical_report(W,data,256)
    print('GEODESIC_AND_GEOMETRY_COMBINED_BASE',json.dumps(dict(original=original,length_peak=float(abs(res).max()),length_rms=float(np.mean(res**2)**.5),constraints=[len(res),len(v['k']),len(v['g'])])),flush=True)
    results=[];best=None
    for sw in (.75,2.5,8.):
        aa=[];bb=[]
        for J,e,wt in ((D,res,sw),(A['k'],v['k'],.65),(A['g'],v['g'],.65)):
            ww=wt/np.sqrt(len(e))
            aa.append(ww*J*sc);bb.extend(ww*e)
        M=np.vstack(aa);delta=(sc*linear_solve(M.T@M+.0001**2*np.eye(len(sc)),-M.T@bb,assume_a='pos')).reshape(-1,3)
        for factor in (1.,.5,.25,.125):
            W.delta=factor*delta
            ph=physical_report(W,data,256)
            if ph['area_min']<=.15 or ph['twice_radius']>9.65:continue
            rr,fs=W.trace(96,384)
            if rr['complete']!=96:continue
            L=periodic_register(fs['geodesic_state'][-1,:,0],fs['geodesic_state'][-1,:,2],fs['angle'])/W.target_length-1
            rp=float(abs(L).max());rms=float(np.mean(L*L)**.5)
            arr=dict(shape_weight=sw,factor=factor,physical=ph,rays=rr,length_peak=rp,length_rms=rms)
            results.append(arr)
            # Strict simultaneous improvement in the true physical peak and full-distance range.
            if (rp<abs(res).max() and rms<np.mean(res*res)**.5 and ph['curvature']<original['curvature']
                and ph['log']<original['log']):
                score=rp/abs(res).max()+rms/(np.mean(res*res)**.5)+ph['curvature']/original['curvature']
                if best is None or score<best[0]:
                    best=(score,W.delta.copy(),arr)
        W.delta.fill(0)
    print('ALL_NONLINEAR_GLOBAL_DISTANCE_AND_PHYSICAL_TRIALS',json.dumps(results),flush=True)
    if best is None:
        print('NO_TRIAL_PASSED_ALL_FOUR_SIMULTANEOUS_IMPROVEMENTS',flush=True)
    else:
        W.delta=best[1];ph=physical_report(W,data,4096);rr,fields=W.trace(192,768)
        print('NEW_COMPLETE_WORLD_DISK_AND_ALL_192_REGISTERED_GEODESIC_RAYS',json.dumps(dict(selected=best[2],full=ph,rays=rr)),flush=True)
        np.savez_compressed(out/'new-physical-disk-from-all-rim-distance-and-focal-loads.npz',**data,new_ray_world_coefficients=W.delta)
        np.savez_compressed(out/'new-physical-disk-complete-geodesic-jacobi-fields.npz',**fields)
    (out/'actual-geodesic-response-and-full-shape-step.json').write_text(json.dumps(results))


if __name__=='__main__':main()
