"""Whole-sphere fine-grid, local registration and the two real physical Poisson adjoints."""
import json
import sys
import math
from pathlib import Path

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.spatial import cKDTree
from scipy.special import sph_harm_y
from static_two_poles import StaticArea, symmetric_columns

from moving_whole_parent import Surface, chi_parts, physical, moving_panel, unit, faces_check, geometry, log


def triple(a,b): return np.einsum('ij,ij->i',a,b)


def trace_basis(P,na,x):
    fr=2*np.pi*np.fft.fftfreq(na,d=P/na)
    v=np.exp(1j*fr*x)
    return np.fft.fft(v)/na,np.fft.fft(1j*fr*v)/na


def refine_charts(q,faces,ids_forbidden):
    """A single moved vertex enters each incident target determinant linearly."""
    q=q.copy()
    ref=q.copy();nf=len(faces)
    inc=coo_matrix((np.ones(nf*3),(faces.ravel(),np.repeat(np.arange(nf),3))),shape=(len(q),nf)).tocsr()
    flat=lambda f: triple(q[f[:,0]],np.cross(q[f[:,1]],q[f[:,2]]))
    ori=1 if flat(faces).sum()>0 else -1
    initial=ori*flat(faces)
    bad=np.flatnonzero(initial<=0)
    trace=[]
    for j in range(60):
        if not len(bad):break
        affected=np.unique(faces[bad])
        best=None
        for id in affected:
            if ids_forbidden[id]:continue
            incf=inc.indices[inc.indptr[id]:inc.indptr[id+1]]
            fs=faces[incf];col=np.argmax(fs==id,axis=1); ii=np.arange(len(fs))
            edges=ori*np.cross(q[fs[ii,(col+1)%3]],q[fs[ii,(col+2)%3]])
            val=edges@q[id];v0=float(val.min())
            if v0>0:continue
            ax=np.eye(3)[np.argmin(abs(q[id]))];e=unit(np.cross(q[id:id+1],ax)[0]);d=np.cross(q[id],e)
            H=np.stack([edges@e,edges@d],axis=1)
            need=1e-13-val
            cand=[(need[k]/max(H[k]@H[k],1e-50))*H[k] for k in range(len(H))]
            for k in range(len(H)):
                for l in range(k):
                    mat=H[[k,l]]
                    if abs(np.linalg.det(mat))>1e-20:cand.append(np.linalg.solve(mat,need[[k,l]]))
            for u in cand:
                if np.linalg.norm(u)>.015:continue
                vals=val+H@u
                if vals.min()<4e-15:continue
                proposal=unit(q[id]+u[0]*e+u[1]*d)
                score=(int(np.sum(val<=0)),-np.linalg.norm(u))
                if best is None or score>best[0]: best=(score,id,proposal)
        if best is None:break
        _,id,new=best;q[id]=new;trace.append(int(id))
        bad=np.flatnonzero(ori*flat(faces)<=0)
    final=ori*flat(faces)
    return q,dict(orientation=ori,raw_bad=int(np.sum(initial<=0)),raw_min=float(initial.min()),
                  repaired_bad=int(np.sum(final<=0)),repaired_min=float(final.min()),changed_vertices=trace,
                  max_correction=float(np.max(np.linalg.norm(q-ref,axis=1))))


class Fine(Surface):
    def solve(self):
        z,f=self.z,self.f
        use=np.all(self.flat[f],axis=1)&(np.max(abs(z[f]),axis=1)<1.6)
        cf=f[use];zc=z[cf];fine=np.max(abs(zc-zc[:,:1]),axis=1)<1.2;cf=cf[fine];zc=zc[fine]
        det=np.imag(np.conj(zc[:,1]-zc[:,0])*(zc[:,2]-zc[:,0]))
        usable=abs(det)>1e-17;cf=cf[usable];zc=zc[usable];det=det[usable]
        A=.5*abs(det)
        edges=np.stack([zc[:,2]-zc[:,1],zc[:,0]-zc[:,2],zc[:,1]-zc[:,0]],axis=1)
        grad=1j*edges/det[:,None]
        rhs=np.zeros(len(z),complex)
        quad=[(np.ones(3)/3,.225)]
        for a,b,wt in [(.059715871789770,.470142064105115,.132394152788506),(.797426985353087,.101286507323456,.125939180544827)]:
            for k in range(3):
                h=np.full(3,b);h[k]=a;quad.append((h,wt))
        parts=[np.eye(3)]
        for _ in range(2):
            finer=[]
            for a,b,c in parts:
                ab=(a+b)/2;bc=(b+c)/2;ca=(c+a)/2
                finer.extend([(a,ab,ca),(ab,b,bc),(ca,bc,c),(ab,bc,ca)])
            parts=[np.asarray(v) for v in finer]
        for sub in parts:
            for bc,ww in quad:
                zv=zc@(bc@sub);rad=np.maximum(abs(zv),1e-30);e=zv/rad
                _,cp,cpp=chi_parts(rad)
                # The compact vector flux has angular component i exp(-i theta)(chi''-chi'/r).
                vec=1j*np.conj(e)*(cpp-cp/rad);t=np.stack([-e.imag,e.real],axis=1)
                for j in range(3):
                    deriv=grad[:,j].real*t[:,0]+grad[:,j].imag*t[:,1]
                    np.add.at(rhs,cf[:,j],(-.0625*ww*A)*deriv*vec)
        self.balance=float(abs(rhs.sum()))
        rhs[-1]-=rhs.sum()
        self.assembled_compact_flux_rhs=rhs.copy()
        self.lu=splu(self.stiff[:-1,:-1].tocsc())
        reg=self.lu.solve(np.stack([rhs.real[:-1],rhs.imag[:-1]],axis=1))
        self.reg=reg=np.r_[reg[:,0]+1j*reg[:,1],0j]
        self.c=c=chi_parts(abs(z))[0]*self.flat
        self.bd=bd=self.verts[self.boundrow]
        self.b0,self.b1=trace_basis(self.period,self.na,self.src-self.s[0])
        val=reg[bd].copy();near=c[bd]>0;val[near]+=c[bd][near]/z[bd][near]
        self.vp=vp=self.b0@val;self.vt=vt=self.b1@val
        self.num=num=c+(reg-vp)*z;self.den=den=vt*z
        ep=(abs(z)<1e-16)&(c>0);num[ep]=1;den[ep]=0
        self.qq=tot=abs(num)**2+abs(den)**2
        self.qraw=q=np.stack([2*np.real(num*np.conj(den)),2*np.imag(num*np.conj(den)),abs(num)**2-abs(den)**2],axis=1)/tot[:,None]
        forb=np.zeros(len(z),bool);forb[bd]=True
        # Values at the actual pole are exact even when its station falls between vertices.
        forb|=abs(z)<1e-8
        self.q,self.report=refine_charts(q,f,forb)
        self.report.update(vertices=len(q),faces=len(f),imbalance=self.balance,hard_tangent_abs=float(abs(vt)),
                           degree=float((2*np.arctan2(triple(self.q[f[:,0]],np.cross(self.q[f[:,1]],self.q[f[:,2]])),1+triple(self.q[f[:,0]],self.q[f[:,1]])+triple(self.q[f[:,1]],self.q[f[:,2]])+triple(self.q[f[:,2]],self.q[f[:,0]]))).sum()/(4*np.pi)))
        return self.q,self.report


def harmonics(x,L,derivative):
    """Real orthonormal harmonics and their Cartesian polynomial derivatives on the unit sphere."""
    xy=x[:,0]+1j*x[:,1];z=x[:,2];one=np.ones(len(x),complex);zero=np.zeros(len(x),complex)
    diagonal=one;diag_xy=zero;diag_z=zero
    for m in range(L+1):
        if m:
            c=-(2*m-1)
            diag_xy=c*(diagonal+xy*diag_xy) if derivative else zero
            diagonal=c*xy*diagonal
        last=last_xy=last_z=zero;cur=diagonal;dx=diag_xy;dz=diag_z
        for l in range(m,L+1):
            if l>m:
                aa=(2*l-1)/(l-m);bb=(l+m-1)/(l-m)
                if derivative:
                    yx=aa*z*dx-bb*last_xy;yz=aa*(cur+z*dz)-bb*last_z
                    last_xy,dx=dx,yx;last_z,dz=dz,yz
                last,cur=cur,aa*z*cur-bb*last
            k=math.sqrt((2*l+1)/(4*np.pi)*math.factorial(l-m)/math.factorial(l+m))
            if m:k*=np.sqrt(2.)
            for sign in ([1,-1] if m else [1]):
                ind=l*l+l+m*sign;component=np.real if sign>0 else np.imag
                yield ind,k*component(cur),((k*component(dx),k*component(1j*dx),k*component(dz)) if derivative else None)


def harmonic_audit(L):
    x=unit(np.random.default_rng(4197).normal(size=(37,3)))
    th=np.arccos(x[:,2]);ph=np.arctan2(x[:,1],x[:,0])
    et=np.stack([np.cos(th)*np.cos(ph),np.cos(th)*np.sin(ph),-np.sin(th)],axis=1)
    ef=np.stack([-np.sin(ph),np.cos(ph),np.zeros_like(ph)],axis=1)
    errs=np.zeros(3)
    for ind,val,grad in harmonics(x,L,True):
        l=math.isqrt(ind);m=ind-l*l-l
        y,dy=sph_harm_y(l,abs(m),th,ph,diff_n=1)
        cc=lambda z:(np.sqrt(2.) if m else 1.)*(z.imag if m<0 else z.real)
        v=np.stack(grad,axis=1)
        errs=np.maximum(errs,[np.max(abs(val-cc(y))),np.max(abs(triple(v,et)-cc(dy[:,0]))),
                              np.max(abs(triple(v,ef)-cc(dy[:,1])/np.sin(th)))])
    if max(errs)>1e-10:raise ArithmeticError(('Cartesian spherical-harmonic audit',errs))
    log('INDEPENDENT_SPHERICAL_HARMONIC_VALUE_AND_GRADIENT_AUDIT',errs.tolist())


def bulk(q,faces,areas,L,adj=None):
    nout=(L+1)**2;out=np.zeros(nout)
    load=np.zeros_like(q) if adj is not None else None
    pressure=np.empty(len(faces)) if adj is not None else None
    for st in range(0,len(faces),16000):
        sl=slice(st,st+16000);f=faces[sl];A=areas[sl]
        v=q[f].sum(axis=1);length=np.linalg.norm(v,axis=1);x=v/length[:,None]
        if adj is not None: potential=np.zeros(len(f));dpotential=np.zeros_like(x)
        for ind,Y,gr in harmonics(x,L,adj is not None):
            out[ind]+=np.sum(A*Y)
            if adj is not None:
                potential+=adj[ind]*Y
                for axis in range(3):dpotential[:,axis]+=adj[ind]*gr[axis]
        if adj is not None:
            pressure[sl]=potential
            dpotential-=x*triple(x,dpotential)[:,None]
            gp=dpotential*(A/length)[:,None]
            for j in range(3):np.add.at(load,f[:,j],gp)
    return out,load,pressure

def adjoint(S,co,L):
    x=S.v;f=S.f;q=S.qraw
    _,gq,pressure=bulk(q,f,S.area,L,co)
    num,den,z,qq=S.num,S.den,S.z,S.qq
    def variation(dn,dd):
        prod=dn*np.conj(den)+num*np.conj(dd)
        delta=np.stack([2*prod.real,2*prod.imag,2*np.real(np.conj(num)*dn-np.conj(den)*dd)],axis=1)
        delta-=q*(2*np.real(np.conj(num)*dn+np.conj(den)*dd))[:,None]
        return np.einsum('ij,ij->i',gq,delta)/qq
    rload=variation(z,0)+1j*variation(1j*z,0);gp=-rload.sum()
    gt=(variation(0,z)+1j*variation(0,1j*z)).sum()
    rload[S.bd]+=gp*np.conj(S.b0)+gt*np.conj(S.b1)
    return physical_load(S,rload,pressure)


def physical_load(S,rload,pressure):
    x=S.v;f=S.f
    dual=S.lu.solve(np.stack([rload[:-1].real,rload[:-1].imag],axis=1),trans='T')
    dual=np.vstack([dual,np.zeros(2)])
    a=np.stack([S.reg.real,S.reg.imag],axis=1); grad=np.zeros_like(x)
    for st in range(0,len(f),18000):
        sl=slice(st,st+18000);ff=f[sl];p=x[ff];A=S.area[sl]
        n=unit(np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0]))
        D=np.cross(n[:,None,:],np.roll(p,-2,axis=1)-np.roll(p,-1,axis=1))/(2*A[:,None,None])
        gc=np.einsum('mij,mib->mbj',D,a[ff]);gl=np.einsum('mij,mib->mbj',D,dual[ff])
        trace=np.einsum('mbj,mbj->m',gc,gl)
        for j in range(3):
            d=D[:,j,:]
            dg=(pressure[sl]-trace)[:,None]*d+np.einsum('mb,mbj->mj',np.einsum('mbj,mj->mb',gl,d),gc)+np.einsum('mb,mbj->mj',np.einsum('mbj,mj->mb',gc,d),gl)
            np.add.at(grad,ff[:,j],A[:,None]*dg)
    return grad,pressure


def weights(L):
    l=np.arange(L+1).repeat(2*np.arange(L+1)+1)
    return np.exp(-.09*l**2)/(1+l)**2


def objective(m,w):
    a=m-m.mean(axis=0)
    return .5*np.mean(np.sum(w*a*a,axis=1))


def smooth_columns(x,grad,bad,radii):
    tree=cKDTree(x);avoid=cKDTree(bad)
    candidates=np.arange(0,len(x)-2,17)
    clearance=avoid.query(x[candidates])[0]
    columns=[]
    for R in radii:
        centers=candidates[clearance>1.09*R]
        for i in centers:
            ids=tree.query_ball_point(x[i],R)
            dx=x[ids]-x[i];w=np.maximum(0,1-np.sum(dx*dx,axis=1)/R**2)**5
            b=w@grad[ids];norm=np.linalg.norm(b)
            if norm>1e-12:columns.append((norm*R**2,x[i].copy(),R,-b/norm,norm))
    selected=[]
    for score,c,R,v,b in sorted(columns,key=lambda c:-c[0]):
        if any(np.linalg.norm(c-cc)<R+rr for cc,rr,*_ in selected):continue
        selected.append((c,R,v,b))
        if len(selected)>=24:break
    if not selected:raise ValueError("No open world support separated from active geometry")
    return selected


def deformation(w,col):
    out=np.zeros_like(w)
    for c,R,v,b in col:
        x=w[:,0]-c;idx=np.where(np.sum(x*x,axis=1)<R*R)[0]
        d=x[idx];p=w[idx];u=1-np.sum(d*d,axis=1)/R**2;D=-2*d/R**2
        a=np.empty((len(idx),6));a[:,0]=u**5
        gr=5*u[:,None]**4*D
        H=20*u[:,None,None]**3*D[:,:,None]*D[:,None,:]-10*u[:,None,None]**4*np.eye(3)/R**2
        for j in (1,2):a[:,j]=triple(gr,p[:,j])
        for k,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):a[:,k]=np.einsum('ni,nij,nj->n',p[:,i],H,p[:,j])+triple(gr,p[:,k])
        out[idx]+=(R**2)*a[:,:,None]*v
    return out


def twist_columns(x,g,bad,radii):
    tree=cKDTree(x);avoid=cKDTree(bad)
    cand=np.arange(0,len(x)-2,19)
    cand=cand[x[cand,1]>1.3]
    clearance=np.minimum(avoid.query(x[cand])[0],avoid.query(-x[cand])[0])
    out=[]
    for R in radii:
        for i in cand[clearance>1.09*R]:
            c=x[i];axis=unit(c);work=0.
            for center in [c,-c]:
                ids=np.array(tree.query_ball_point(center,R),int)
                dx=x[ids]-center;beta=np.maximum(0.,1-np.sum(dx*dx,axis=1)/R**2)**5
                work+=np.sum(beta*triple(g[ids],np.cross(axis,x[ids])))
            if abs(work)>1e-12:
                out.append((abs(work)*R**2,c.copy(),R,-np.sign(work)*axis,abs(work)))
    selected=[]
    for score,c,R,a,b in sorted(out,key=lambda t:-t[0]):
        if any(min(np.linalg.norm(c-cc),np.linalg.norm(c+cc))<R+rr for cc,rr,*_ in selected):continue
        selected.append((c,R,a,b))
        if len(selected)>=18:break
    if not selected:raise ValueError("No paired endpoint inertia-preserving twist")
    return selected


def actual_shape(w,col,alpha,twist):
    if not twist:return w+alpha*deformation(w,col)
    moved=w.copy()
    for c,R,a,work in col:
        for center in [c,-c]:
            x=w[:,0]-center;ids=np.flatnonzero(np.sum(x*x,axis=1)<R*R)
            if not len(ids):continue
            dx=x[ids];F=w[ids];u=1-np.sum(dx*dx,axis=1)/R**2
            du=-2*dx/R**2;grad=5*u[:,None]**4*du
            H=20*u[:,None,None]**3*du[:,:,None]*du[:,None,:]-10*u[:,None,None]**4*np.eye(3)/R**2
            mult=alpha*R**2;angle=mult*u**5;ss=np.sin(angle)[:,None];cc=2*np.sin(angle/2)[:,None]**2
            def rot(v):return v+ss*np.cross(a,v)+cc*np.cross(a,np.cross(a,v))
            av=np.stack([mult*triple(grad,F[:,i]) for i in [1,2]],axis=1)
            bv=np.cross(a,F[:,0]);bb=np.cross(a,bv);moved[ids,0]=rot(F[:,0])
            for i in [0,1]:
                moved[ids,i+1]=rot(F[:,i+1]+av[:,i,None]*bv)
            for k,(i,j) in enumerate(((0,0),(0,1),(1,1)),3):
                avv=mult*(np.einsum('ni,nij,nj->n',F[:,i+1],H,F[:,j+1])+triple(grad,F[:,k]))
                moved[ids,k]=rot(F[:,k]+av[:,i,None]*np.cross(a,F[:,j+1])+av[:,j,None]*np.cross(a,F[:,i+1])+avv[:,None]*bv+(av[:,i]*av[:,j])[:,None]*bb)
    return moved


def raw_mom(w,pole,s,period,t,rs,angs,L):
    S=Fine(w,pole,s,period,t,rs,angs);S.solve()
    m=bulk(S.q,S.f,S.area,L)[0]
    raw=bulk(S.qraw,S.f,S.area,L)[0] if S.report['changed_vertices'] else m.copy()
    return S,m,raw


def bad_world(base,pole,norm,d,r):
    W=np.concatenate([base.reshape(-1,6,3),pole]);x=W[:,0]
    n=np.vstack([norm.reshape(-1,3),unit(np.cross(pole[:,1],pole[:,2]))])
    for k in [-2,-1]:
        if n[k,1]*x[k,1]<0:n[k]*=-1
    a,b=W[:,1],W[:,2];g=triple(a,a);h=triple(a,b);l=triple(b,b);det=g*l-h*h
    i=triple(n,W[:,3]);j=triple(n,W[:,4]);k=triple(n,W[:,5]);tr=(i*l+k*g-2*j*h)/det
    kap=.5*(abs(tr)+np.sqrt(np.maximum(0,tr**2-4*(i*k-j*j)/det)))
    cx=x-r*n;v=cx.copy();v[:,1]-=np.clip(cx[:,1],-3.16,3.16)
    forbidden=(abs(x[:,1])<1.10)|(1-r*kap<.018)|(d/2-np.linalg.norm(x,axis=1)<.009)|(d/2-r-np.linalg.norm(cx,axis=1)<.009)|(triple(n,v)<.04)
    return x[forbidden]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[3]);out.mkdir(exist_ok=True)
    folder=Path(sys.argv[2]); source=next(folder.rglob(cfg['parent_member'])) if folder.is_dir() else folder
    if folder.is_dir():
        old=json.loads(next(folder.rglob('complete-phase-and-wave-receipt.json')).read_text())
        log('RESTORED_OLD_CHART_AND_WAVE_DIAGNOSTICS',dict(objective=old['objective'],previous_meshes=old['grids'],old_accepted=old['best'],new_meshes=cfg['meshes']))
    with np.load(source) as q:
        base=q['world_six_global_rows'];pole=q['pole_six'];normal=q['world_normal'];s=q['material_s'].ravel();P=float(q['period'].item());faces=q['F']
    nr,na=base.shape[:2];ts=cfg['times'];L=cfg['order'];d=cfg['diameter'];r=d*.1+.001;wt=weights(L)
    harmonic_audit(L)
    bad=bad_world(base,pole,normal,d,r)
    # Independent single STATIC physical sphere test: the compensating pole has residue one.
    # A genuine material s-Killing flow forces the entire hard-band meromorphic trace to be c0+k cot(kz).
    dr,da=cfg['meshes'][0]
    sr=np.unique(np.r_[np.arange(0,nr,dr),nr-1,nr//2,np.argmin(abs(base[:,0,0,1]-1.08))]);sa=np.arange(0,na,da)
    stat=Fine(base,pole,s,P,2,sr,sa);stat.solve();kap=np.pi/P;zz=stat.z
    take=stat.flat&(np.abs(stat.v[:,1])<=1.0)&(abs(zz)>1.e-6)
    exact=kap/np.tan(kap*zz[take])
    diff=stat.reg[take]+stat.c[take]/zz[take]-exact
    c0=np.mean(diff)
    loc=stat.flat&(abs(zz)<.23)
    V=np.stack([zz[loc]**j for j in range(5)],axis=1)
    cf=np.linalg.lstsq(V,stat.reg[loc],rcond=None)[0]
    num=stat.c+(stat.reg-c0+1j*kap)*zz
    den=stat.c+(stat.reg-c0-1j*kap)*zz
    prod=num*np.conj(den);ww=abs(num)**2+abs(den)**2
    Qk=np.stack([2*prod.real,2*prod.imag,abs(num)**2-abs(den)**2],axis=1)/ww[:,None]
    mm=bulk(Qk,stat.f,stat.area,L)[0]
    nonax=np.array([m!=0 for l in range(L+1) for m in range(-l,l+1)])
    sg=dict(waist_samples=int(take.sum()),hard_cot_after_best_constant_rms=float(np.sqrt(np.mean(abs(diff-c0)**2))),
            hard_cot_sup=float(np.max(abs(diff-c0))),fitted_pole_c1=[float(cf[1].real),float(cf[1].imag)],required_c1=-kap**2/3,
            lte6_max_nonaxis_moment=float(np.max(abs(mm[nonax]))),raw_chart=stat.report)
    log('STATIC_TWENTY_STEP_TRUE_MEROMORPHIC_CLOCK',sg)
    np.savez_compressed(out/'new-static-bare-Killing-registration-and-complete-moments.npz',sphere=Qk,moments=mm,fit_c0=c0,fit_local=cf,physical_vertices=stat.v,material_rows=sr,material_angles=sa,clock_trace_error=diff-c0)
    static=StaticArea(stat,L,bulk,physical_load,refine_charts)
    force=static.nodal_gradient();near=np.linalg.norm(stat.v[stat.f].mean(axis=1)-stat.v[static.pn],axis=1)<.58
    pres=dict(J=static.value,raw_J=static.raw_value,target_antipode_initial=[float(static.paired.real),float(static.paired.imag)],
              true_polar_samples=int(near.sum()),polar_pressure_min=float(static.pressure[near].min()),polar_pressure_max=float(static.pressure[near].max()),chart=static.chart)
    log('STATIC_TRUE_TWO_POLE_PHYSICAL_OBJECTIVE',pres)
    static.save(out/'static-complete-two-pole-Poisson-model-and-exact-discrete-world-load.npz')
    static_cols,static_work=symmetric_columns(stat.v,force,bad,cfg['radii'])
    fullref=np.concatenate([base.reshape(-1,6,3),pole]);SD=deformation(fullref,static_cols);original_stat=static.value
    ij=np.r_[(sr[:,None]*na+sa[None,:]).ravel(),[nr*na,nr*na+1]]
    if np.linalg.norm(stat.v[-2]-pole[1,0])<np.linalg.norm(stat.v[-2]-pole[0,0]):ij[-2:]=ij[-2:][::-1]
    sjvp=static.jvp(SD[ij,0])
    np.savez_compressed(out/'reusable-mirror-orbit-static-world-columns.npz',centers=np.stack([c for c,R,v,b in static_cols]),
                        radii=[R for c,R,v,b in static_cols],world_directions=np.stack([v for c,R,v,b in static_cols]),predicted_work=static_work,
                        exact_nodal_work=sjvp,nonzero_full_ids=np.flatnonzero(np.any(SD!=0,axis=(1,2))),normalized_step=.02)
    log('STATIC_MIRROR_ORBIT_PREDICTED_WORK',dict(orbit_images=len(static_cols),work=static_work,independent_nodal_pairing=sjvp))
    del static,stat,force
    # Price both complete baselines. These resolutions have never been used on this physical five-phase family.
    history=[]
    for level,(dr,da) in enumerate(cfg['meshes']):
        rs=np.unique(np.r_[np.arange(0,nr,dr),nr-1,nr//2,np.argmin(abs(base[:,0,0,1]-1.08))])
        ang=np.arange(0,na,da);M=[];Ma=[];reports=[]
        for j,t in enumerate(ts):
            w,_=moving_panel(base,normal,s,P,t);S,m,raw=raw_mom(w,pole,s,P,t,rs,ang,L)
            M.append(m);Ma.append(raw);reports.append(S.report)
            np.savez_compressed(out/f'new-fine-complete-map-{level}-{j}.npz',registered_Q=S.q,raw_Q=S.qraw,material_rows=rs,material_angle_ids=ang,moments=m,raw_moments=raw,source_regular_part=S.reg)
            log('NEW_COMPLETE_POISSON_CHART',dict(level=level,time=t,**S.report))
        M=np.array(M);Ma=np.array(Ma)
        history.append((M,Ma,rs,ang,reports))
        log('NEW_COMPLETE_SPHERICAL_OBJECTIVE',dict(level=level,mass_variance=objective(M,wt),raw_variance=objective(Ma,wt)))
    # The stationary sphere is a distinct objective. All these physical perturbations preserve each world reflection.
    held_static=None;stat_trials=[];static_audit_rel=1e100
    for li,(_,_,rr,aa,_) in enumerate(history):
        vals=[];raws=[];zero=None
        for alpha in ([0.,-2e-5,2e-5,.004,.02,.07] if li==0 else [0.,.004,.02,.07]):
            if alpha==0 and li==0:
                vals.append(original_stat);raws.append(pres['raw_J']);zero=original_stat;continue
            W=fullref+alpha*SD
            stat=Fine(W[:-2].reshape(base.shape),W[-2:],s,P,2,rr,aa);stat.solve()
            model=StaticArea(stat,L,bulk,physical_load,refine_charts)
            if alpha==0:zero=model.value
            assert zero is not None
            sg=geometry(W[:-2].reshape(base.shape),W[-2:],normal,d,r)
            ff=faces_check(W[:-2].reshape(base.shape),W[-2:],normal,faces)
            st_ok=(sg['minimum_relative_focal']>=0 and sg['max_point_diameter_bound']<=d+1e-9 and sg['max_inner_diameter_bound']<=d+1e-9 and sg['minimum_support_on_bare_part']>0 and ff['nonpositive']==0 and model.chart['repaired_bad']==0)
            entry=dict(grid=li,alpha=alpha,J=model.value,rawJ=model.raw_value,change=model.value-zero,all_finite_guards=bool(st_ok),geometry=sg,face_check=ff,chart=model.chart)
            log('TRUE_SYMMETRIC_STATIC_WHOLE_SPHERE_STEP',entry);stat_trials.append(entry)
            vals.append(model.value);raws.append(model.raw_value)
            if li==1 and alpha==0:
                model.save(out/'independent-finer-static-carrier-and-physical-world-load.npz');held_static=zero
            if li==1 and alpha>0 and static_audit_rel<.002 and pres['chart']['repaired_bad']==0 and st_ok and vals[-1]<zero and any(a['grid']==0 and a['alpha']==alpha and a['all_finite_guards'] and a['change']<0 for a in stat_trials):
                np.savez_compressed(out/'retained-two-grid-decreasing-static-world-state.npz',alpha=alpha,material_rows=rr,material_angle_ids=aa,
                                    spherical_chart=model.q,moments=model.moments,geometry_and_density=np.array([model.value,sg['minimum_relative_focal']]))
            del stat,model
        if li==0:
            measured=(raws[2]-raws[1])/4e-5
            static_audit_rel=abs(measured-static_work)/max(abs(static_work),1e-12)
            log('STATIC_INDEPENDENT_FULL_ADJOINT_VERIFICATION',dict(work=static_work,jvp=sjvp,measured=measured,relative=static_audit_rel))
    (out/'static-real-area-descent-and-original-world-JVP-check.json').write_text(json.dumps(dict(baselines=[original_stat,held_static],predicted=static_work,trials=stat_trials),indent=2)+'\n')
    # Use the first, already resolved grid for the exact discrete adjoint and a separate finer grid to accept.
    M,Ma,rs,ang,reports=history[0]
    gradops={};cost=[]
    for j in range(len(ts)):
        w,_=moving_panel(base,normal,s,P,ts[j]);S,m,raw=raw_mom(w,pole,s,P,ts[j],rs,ang,L)
        co=wt*(Ma[j]-Ma.mean(axis=0))/len(ts)
        g,pressure=adjoint(S,co,L)
        twist=j==0 or j==len(ts)-1
        col=(twist_columns if twist else smooth_columns)(S.v,g,bad,cfg['radii']);full=np.concatenate([w.reshape(-1,6,3),pole]);D=(actual_shape(full,col,1e-5,twist)-full)/1e-5
        gwork=-sum(R*R*b for c,R,v,b in col);cost.append(gwork);gradops[j]=col
        np.savez_compressed(out/f'registered-full-pressure-adjoint-{j}.npz',material_rows=rs,material_angle_ids=ang,registered_load=g,pressure=pressure,
                            selected_centers=np.stack([c for c,R,v,b in col]),radii=[R for c,R,v,b in col],world_directions=np.stack([v for c,R,v,b in col]),predicted_work=gwork)
        log('GLOBAL_PHYSICAL_ADJOINT',dict(phase=ts[j],columns=len(col),exact_odd_volume_preserving_endpoint_twist=bool(twist),predicted_work=float(gwork),max_station_motion=float(np.max(np.linalg.norm(D[:,0],axis=1)))))
    checkj=2;col=gradops[checkj];w,_=moving_panel(base,normal,s,P,ts[checkj])
    B=np.concatenate([w.reshape(-1,6,3),pole]);direction=deformation(B,col);small=2e-5;fd=[]
    for direction_sign in (-1,1):
        C=B+direction_sign*small*direction
        S,mc,unc=raw_mom(C[:-2].reshape(w.shape),C[-2:],s,P,ts[checkj],rs,ang,L)
        measures=Ma.copy();measures[checkj]=unc;fd.append(objective(measures,wt))
    fdwork=(fd[1]-fd[0])/(2*small);expected=cost[checkj]
    log('RAW_COMPLETE_ADJOINT_CENTRAL_VERIFICATION',dict(phase=ts[checkj],predicted=expected,measured=fdwork,relative=abs(fdwork-expected)/max(abs(expected),1e-12)))
    np.savez_compressed(out/'independent-central-full-shape-work.npz',two_objectives=fd,step=small,predicted=expected)
    result=[];J0=[objective(q[0],wt) for q in history];bestval=J0[-1]
    for alpha in cfg['steps']:
        ok=all(rp['repaired_bad']==0 for hh in history for rp in hh[4]) and abs(fdwork-expected)<max(2e-7,.002*abs(expected));colscores=[];trialcharts=[]
        for ii,(M,Ma,rs,ang,_) in enumerate(history):
            updated=M.copy();raw=Ma.copy()
            for j,col in gradops.items():
                w,_=moving_panel(base,normal,s,P,ts[j]);full=np.concatenate([w.reshape(-1,6,3),pole])
                twist=j==0 or j==len(ts)-1
                fw=actual_shape(full,col,alpha,twist);D=fw-full
                S,m,msg=raw_mom(fw[:-2].reshape(w.shape),fw[-2:],s,P,ts[j],rs,ang,L);updated[j]=m;raw[j]=msg
                if S.report['repaired_bad']!=0:ok=False
                if ii==len(history)-1:trialcharts.append(S.q.copy())
                if ii==0:
                    bare=np.concatenate([base.reshape(-1,6,3),pole])+D
                    geo=geometry(bare[:-2].reshape(base.shape),bare[-2:],normal,d,r)
                    fg=faces_check(fw[:-2].reshape(w.shape),fw[-2:],normal,faces)
                    if not(geo['minimum_relative_focal']>=0 and geo['max_point_diameter_bound']<=d+1e-9 and geo['max_inner_diameter_bound']<=d+1e-9 and geo['minimum_support_on_bare_part']>0 and fg['nonpositive']==0):ok=False
                    log('TRUE_COMPLETE_NEW_GEOMETRY',dict(alpha=alpha,t=ts[j],**geo,**fg))
            jnew=objective(updated,wt);dJ=jnew-J0[ii]
            od=objective(raw,wt)-objective(Ma,wt)
            colscores.append(dict(level=ii,J=jnew,change=dJ,raw_change=od))
            if dJ>=0:ok=False
        result.append(dict(alpha=alpha,physical_and_orientation_and_two_grid_descent=bool(ok),prices=colscores))
        log('TRUE_HELD_SPHERICAL_ADJOINT_STEP',result[-1])
        if ok and colscores[-1]['J']<bestval:
            bestval=colscores[-1]['J']
            np.savez_compressed(out/'best-two-grid-registered-physical-step.npz',alpha=alpha,corrected_registrations=np.stack(trialcharts),moment_values=updated,phase_ids=np.array(sorted(gradops)))
    (out/'actual-fine-two-grid-and-physical-adjoint-results.json').write_text(json.dumps(dict(base=J0,original_adjoints=cost,predicted_work=sum(cost),steps=result,finite_grid_only=True),indent=2)+'\n')


if __name__=='__main__':main()
