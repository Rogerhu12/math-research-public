"""Evaluate the full registered strain at both true Gauss preimages and vary a shared physical Hessian."""
from pathlib import Path
import json,sys
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree,ConvexHull
from scipy.spatial.transform import Rotation
import r940_locate_two_unexposed_physical_gauss_sheets_on_the_sixth_degree_sphere_and_move_them_on_the_same_linear_area_level as paired
base=paired.base
core,joint,free,power=base.core,base.joint,base.free,base.power
clock,normal_frame,transpose=base.clock,base.normal_frame,base.transpose
BASIS=power.BASIS

def support_jets(normals,n0,delta):
    E=normal_frame(n0[None])[0];G=normal_frame(normals)
    d=normals@n0;v=(normals@E)/d[:,None];s=np.sum(v*v,axis=1)
    chi=np.maximum(0.,1-s/delta**2);cut=chi**6;dc=-6*chi**5/delta**2;dd=30*chi**4/delta**4
    dv=(E.T[None]@G-v[:,:,None]*(n0[None,None]@G))/d[:,None,None]
    normal=(n0[None,None]@G)[:,0,:]/d[:,None]
    I=np.eye(2);values=[];forms=[];moves=[]
    for j in range(4):
        if j<3:
            dg=v@BASIS[j];val=.5*np.sum(v*dg,axis=1);hs=BASIS[j]+np.zeros((len(v),2,2))
        else:
            val=s*s/delta**2;dg=4*s[:,None]*v/delta**2
            hs=(8*v[:,:,None]*v[:,None,:]+4*s[:,None,None]*I)/delta**2
        h=val*cut;der=dg*cut[:,None]+2*v*dc[:,None]*val[:,None]
        hh=hs*cut[:,None,None]+2*dc[:,None,None]*(v[:,:,None]*dg[:,None,:]+dg[:,:,None]*v[:,None,:])
        hh+=val[:,None,None]*(4*dd[:,None,None]*v[:,:,None]*v[:,None,:]+2*dc[:,None,None]*I)
        coord=np.einsum('nij,ni->nj',dv,der);H=transpose(dv)@hh@dv-coord[:,:,None]*normal[:,None,:]-normal[:,:,None]*coord[:,None,:]
        forms.append(H+h[:,None,None]*I);values.append(h)
        moves.append(h[:,None]*normals+np.einsum('nij,nj->ni',G,coord))
    return np.stack(values,axis=1),np.stack(forms,axis=1),np.stack(moves,axis=1)

def inverse_material(mapping,target,initial):
    n=initial.copy()
    for _ in range(14):
        q,_=mapping(n);error=np.max(np.linalg.norm(q-target,axis=1))
        if error<4e-12:break
        E=normal_frame(n);G=normal_frame(target);eps=1e-6
        cols=[]
        for j in (0,1):
            vp=mapping(core.normalize(n+eps*E[:,:,j]))[0]
            vm=mapping(core.normalize(n-eps*E[:,:,j]))[0]
            cols.append((vp-vm)/(2*eps))
        J=transpose(G)@np.stack(cols,axis=2);rhs=np.einsum('nxi,nx->ni',G,q-target)
        d=np.linalg.solve(J,rhs[...,None])[:,:,0]
        n=core.normalize(n-np.einsum('nxi,ni->nx',E,d)*np.minimum(1.,.18/np.maximum(1e-13,np.linalg.norm(d,axis=1)))[:,None])
    if np.max(np.linalg.norm(mapping(n)[0]-target,axis=1))>1e-8:raise ArithmeticError('inverse material')
    return n

def actual_prices(J,JN,Z,W,h):
    V=J+np.einsum('nkij,k->nij',Z,h)@JN
    G=V.transpose(0,2,1)@V
    val,U=np.linalg.eigh(W@G@W.transpose(0,2,1));logs=np.log(val)
    return logs,V,U,val

def full_metric_step(J,JN,Z,W,trust):
    h=np.zeros(3);history=[]
    for step in range(5):
        logs,V,U,val=actual_prices(J,JN,Z,W,h);peak=float(np.max(abs(logs)));ZV=Z@JN[:,None]
        d=transpose(V)[:,None]@ZV+transpose(ZV)@V[:,None]
        D=(transpose(U)@W)[:,None]@d@(transpose(W)@U)[:,None]
        slopes=np.diagonal(D,axis1=-2,axis2=-1).transpose(0,2,1)/val[:,:,None]
        slopes=slopes.reshape(-1,3);current=logs.ravel()
        A=np.r_[np.c_[slopes,-np.ones(len(slopes))],np.c_[-slopes,-np.ones(len(slopes))]]
        lp=linprog([0,0,0,1],A_ub=A,b_ub=np.r_[-current,current],bounds=[(-trust-h[i],trust-h[i]) for i in range(3)]+[(0,None)],method='highs')
        if not lp.success:break
        accepted=False
        for a in (1,.5,.25,.125,.0625):
            trial=h+a*lp.x[:3];y=actual_prices(J,JN,Z,W,trial)[0];pk=float(np.max(abs(y)))
            if pk<peak-1e-9:h=trial;history.append([peak,pk,a]);accepted=True;break
        if not accepted:break
    return h,history

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(root.rglob(name)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    saved=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    axes=seed['axes'];P=seed['physical'];rawfield=seed['field'];mat=seed['material']
    L=int(np.sqrt(rawfield.shape[1]))-1
    def coefficients(t):
        a=(1-t)*rawfield[0]+t*rawfield[1]+t*(1-t)*np.einsum('j,jab->ab',np.cos(np.arange(len(rawfield)-2)*np.arccos(2*t-1)),rawfield[2:])
        a[:mat.shape[1]]+=np.einsum('j,jab->ab',clock(t)[1:],mat)
        return a
    def material(t,n):
        a=coefficients(t);H,X,Y=core.smooth.basis(n,L);v=H@a;z=np.linalg.norm(v,axis=1);ray=v/z[:,None]
        F=np.stack((X@a,Y@a),axis=2)
        return ray,(F-ray[:,:,None]*np.einsum('ni,nij->nj',ray,F)[:,None,:])/z[:,None,None]
    model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    pts,ws=joint.quad(cfg['quad']);tab=model.tab(pts);raw=free.first.last.RawGeometry(axes,pts)
    ref=raw.B@old['coeff'][0];don=old['donor']
    _,_,A0,M0,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@don,ws,0.,0.,True)
    off=float(bal['offset'])+float(saved['offset'])
    def section(c):return free.prev.Section(model,c,off,tab,ws,don,[M0,M0*M0-4*np.pi*A0])
    working=list(seed['times']);sections={}
    def physical(t):
        if t not in sections:sections[t]=section(clock(t)@P)
        return sections[t]
    def material_jets(t,n):
        ray,F=material(t,n);X,N,V,D,E=base.surface(free.first.last.RawGeometry(axes,ray),ray,physical(t))
        C=transpose(normal_frame(N));dr=transpose(E)@F
        return X,N,C@V@dr,C@D@dr,ray
    def fixed_tensor(n):
        gg=[]
        for t in working:
            J=material_jets(t,n)[2];gg.append(transpose(J)@J)
        return np.linalg.inv(np.linalg.cholesky(power.solve(np.stack(gg,axis=1),(2,8,32,64),5e-15)[0]))
    nmat=joint.sphere(cfg['material_level'])[0]@Rotation.from_rotvec([-.051,.093,.017]).as_matrix()
    wh=np.concatenate([fixed_tensor(a) for a in np.array_split(nmat,max(1,len(nmat)//128))])
    georays=joint.sphere(cfg['inverse_level'])[0]@Rotation.from_rotvec([.052,-.029,.066]).as_matrix()
    rec=get('actual-opposite-unexposed-gauss-sheets-and-the-linear-area-rows.npz')['domains']
    bank=[];details=[];logs=[]
    for t in cfg['times']:
        sc=physical(t);X,N,J,JN,ray=material_jets(t,nmat)
        full=np.log(np.linalg.eigvalsh(wh@(transpose(J)@J)@transpose(wh)));pks=np.max(abs(full),axis=1)
        gp,gN,gJ,gJN,gS,_=paired.jets(sc,axes,georays);ks=np.linalg.eigvalsh((gS+transpose(gS))/2);det=ks[:,0]*ks[:,1]
        eq=ConvexHull(gp).equations;clear=paired.interior(gp,eq)
        realmap=material(t,nmat)[0];lookup=cKDTree(realmap);known=[]
        for sign in (-1,1):known.append(np.flatnonzero((sign*det>0)&(clear>.003)&(np.min(abs(ks),axis=1)>.015)))
        active=[]
        for ix in np.argsort(-pks)[:cfg['extrema_checked']]:
            if paired.interior(X[ix:ix+1],eq)[0]<.002:continue
            shape=JN[ix]@np.linalg.inv(J[ix]);positive=np.linalg.det(shape)>0
            other=known[0 if positive else 1]
            if not len(other):continue
            kk=np.argsort(np.linalg.norm(gN[other]-N[ix],axis=1))[:7]
            for oi in other[kk]:
                if np.dot(ray[ix],georays[oi])>.978:continue
                try:
                    zz,xx,R,err=paired.invert(sc,axes,N[ix],georays[oi],N[ix][None])
                    if np.linalg.det(R[0])*np.linalg.det(shape)>=0 or paired.interior(xx,eq)[0]<.002:continue
                    if any(np.dot(N[ix],q[1])>.998 for q in active):break
                    aa=[georays[oi],ray[ix]] if positive else [ray[ix],georays[oi]]
                    active.append((pks[ix],N[ix],aa));break
                except (ArithmeticError,np.linalg.LinAlgError):continue
            if len(active)>=cfg['active_disks']:break
        for row in rec[rec[:,0]==t]:
            if not any(row[2:5]@q[1]>.999 for q in active):active.append((None,row[2:5],[row[5:8],row[8:11]]))
        print('ACTUAL FULL REGISTERED SPATIAL EXTREMA AND OPPOSITE INTERIOR BRANCHES',t,float(pks.max()),[(v,nn.tolist()) for v,nn,sd in active],flush=True)
        for active_price,n0,starts in active:
            for delta in cfg['normal_halfwidths']:
                try:
                    def sites(nr,na):
                        cel,w=paired.disk(n0,float(np.arctan(delta)),nr,na);normal=np.vstack((n0,cel));w=np.r_[0,w]
                        f,Z,V=support_jets(normal,n0,delta);J0=[];N0=[];G0=[];inv=[];radii=[];clear0=[]
                        for xp in starts:
                            rays,x,R,err=paired.invert(sc,axes,n0,xp,normal)
                            rr=inverse_material(lambda n:material(t,n),rays,nmat[lookup.query(rays)[1]])
                            x2,n2,jv,jn,_=material_jets(t,rr)
                            if np.max(np.linalg.norm(n2-normal,axis=1))>2e-8:raise ArithmeticError('normal/material composition')
                            J0.append(jv);N0.append(jn);inv.append(rr);radii.append(jv@np.linalg.inv(jn));G0.append(fixed_tensor(rr));clear0.append(paired.interior(x,eq))
                        if np.max(np.linalg.det(radii[0]))>=0 or np.min(np.linalg.det(radii[1]))<=0:raise ArithmeticError('two Gauss signs')
                        if np.min(clear0)<.0002:raise ArithmeticError('convex hull')
                        wtrue=np.trace(radii[1]-radii[0],axis1=1,axis2=2)
                        if np.min(wtrue)*np.max(wtrue)<=0:raise ArithmeticError('area correction')
                        row=(w*wtrue)@f
                        if abs(row[3])<1e-15:raise ArithmeticError('area donor')
                        adj=row[:3]/row[3];q=Z[:,:3]-Z[:,3,None]*adj[None,:,None,None]
                        return np.concatenate(J0),np.concatenate(N0),np.concatenate(G0),np.tile(q,(2,1,1,1)),inv,wtrue,row,radii,Z,V,clear0
                    J0,N0,W0,Z0,inv,ww,row,R,Z,V,cr=sites(cfg['radial'],cfg['azimuth'])
                    h,history=full_metric_step(J0,N0,Z0,W0,cfg['trust'])
                    if not history:continue
                    Ja,Na,Wa,Za,rr,wo,row2,R,Z,V,cr=sites(cfg['audit_radial'],cfg['audit_azimuth'])
                    coeff=np.r_[h,-np.dot(row2[:3],h)/row2[3]]
                    after=actual_prices(Ja,Na,Za,Wa,h)[0];before=actual_prices(Ja,Na,Za,Wa,np.zeros(3))[0];m=len(after)//2
                    dR=np.einsum('nkij,k->nij',Z,coeff);shift=np.einsum('nki,k->ni',V,coeff);debit=np.max(np.linalg.norm(shift,axis=1))
                    radi=min(np.min(abs(np.linalg.eigvalsh(z+dR))) for z in R)
                    clearance=np.min(cr)-debit
                    stats=dict(clock=t,active=active_price,delta=delta,normal=n0.tolist(),rays=[a.tolist() for a in starts],q=h.tolist(),
                        compensator=coeff[-1],quadrature_row_error=float(abs(row@coeff)),focal_radius=float(radi),hull_clearance=float(clearance),
                        before=float(np.max(abs(before))),after=float(np.max(abs(after))),center_before=before[[0,m]].tolist(),
                        center_after=after[[0,m]].tolist(),max_world_movement=float(debit),accepted_world_steps=history,
                        full_untouched_spatial_peak=float(pks.max()))
                    details.append(stats);print('CHANGED ACTUAL TWO-SHEET REGISTERED METRICS',json.dumps(stats),flush=True)
                    if radi>cfg['required_radius'] and clearance>0 and stats['after']<stats['before']:bank.append(stats)
                    break
                except (ArithmeticError,np.linalg.LinAlgError,AssertionError) as e:
                    print('REJECT ACTUAL PAIRED DISK',t,delta,str(e),flush=True)
        (out/'two-sheet-physical-metric-directions-on-the-real-active-material-fibers.json').write_text(json.dumps(dict(all=details,selected=bank)))
if __name__=='__main__':main()
