"""Physical three-coordinate Dirichlet correction on the attained, doubly integrated macro cap."""
import json
import sys
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline
from scipy.linalg import solve
from r940_integrate_the_full_spatial_meridians_with_prescribed_radial_speed_and_one_common_polar_patch_on_the_attained_macro_cap import (
    Meridian,Initial,Ellipses,shape,NewRim,KN,LO,HI,TAU,R,raw,normalized,rates,time_weights)

N_RAD=10
MODES=[(0,0)]+[(k,q) for k in (1,2,3,4,5,6,8,10) for q in (0,1)]
N_SH=N_RAD*len(MODES)+1

def basis(y,u):
    n=N_RAD+6;knots=np.r_[np.zeros(6),np.linspace(0.,1.,n-4)[1:-1],np.ones(6)]
    poly=BSpline(knots,np.eye(n)[:,3:-3],5,axis=0)
    x=np.clip((y-LO)/(HI-LO),0.,1.);on=(y>LO)&(y<HI)
    v=[poly(x,nu=j)*on[:,None]/(HI-LO)**j for j in range(3)]
    trig=np.stack([np.sin(k*u) if j else np.cos(k*u) for k,j in MODES],axis=1)
    k=np.array([k for k,_ in MODES]);trig1=np.stack([k*np.cos(k*u) if j else -k*np.sin(k*u) for k,j in MODES],axis=1)
    ang=[trig,trig1,-trig*k**2]
    shift=[x**3*(10+x*(-15+6*x)),30*x*x*(1-x)**2/(HI-LO),60*x*(1-x)*(1-2*x)/(HI-LO)**2]
    def term(a,b):
        base=(v[a][:,None,:,None]*ang[b][None,:,None,:]).reshape(len(y),len(u),N_SH-1)
        extra=np.broadcast_to(shift[a][:,None,None] if b==0 else 0.,(len(y),len(u),1))
        return np.concatenate((base,extra),axis=-1)
    return [term(a,b) for a,b in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))]

def dot(a,b):return np.einsum('...i,...i->...',a,b)
def add_batch_metric(M,H,V,P,w):
    # Identical scalar stiffness for each of the three Cartesian components.
    scale=np.sqrt(w)[:,None,None]
    a=(V*scale).reshape(-1,N_SH);b=(P*scale).reshape(-1,3)
    mass=a.T@a;force=a.T@b
    for c in range(3):
        M[c::3,c::3]+=mass;H[c::3]+=force[:,c]

class Physical(Meridian):
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs);self.world_coeff=np.zeros((4,N_SH,3));self.received={}
        self.db=None
    def original(self,t):
        if t not in self.received:self.received[t]=super().physical(t,self.pp)
        return self.received[t]
    def jets(self,t):
        parent,st=self.original(t)
        if self.db is None:self.db=basis(self.y,self.u)
        co=np.einsum('t,tij->ij',time_weights(t),self.world_coeff)
        delta=np.stack([v@co for v in self.db],axis=2)
        X=raw(self.w,parent).reshape(self.base.shape)
        return X+delta,parent,st,delta
    def physical(self,t,p):
        if t==0. or not np.any(self.world_coeff):return self.original(t)
        Z,old,st,d=self.jets(t);a=normalized(self.w,Z.reshape(-1,6,3));idx=np.repeat((self.y<=LO)|(self.y>=HI),len(self.u))
        a[idx]=old[idx];a[idx,0]+=d.reshape(-1,6,3)[idx,0];return a,st
    def direction(self,t,samples):
        Z,_,_,_=self.jets(t)
        Z=Z.reshape(-1,6,3)[samples];G0=self.base.reshape(-1,6,3)[samples,1:3]
        S=[b.reshape(-1,N_SH)[samples] for b in self.db]
        T=Z[:,1:3];g0=G0@G0.swapaxes(-1,-2);li=np.linalg.inv(np.linalg.cholesky(g0));A=li@T
        lam,O=np.linalg.eigh(A@A.swapaxes(-1,-2))
        if np.min(lam)<1e-10:raise ValueError(('lost physical two-frame',np.min(lam)))
        U=((O/np.sqrt(lam)[:,None,:])@O.swapaxes(-1,-2))@A
        V=li@np.stack(S[1:3],axis=1);miss=np.max(abs(lam-1.),axis=1)
        # Reference area quadrature per genuine material row.
        i=samples//len(self.u);dy=np.gradient(self.y)[i]
        area=np.sqrt(np.linalg.det(g0))*dy
        w=area*(.2+(miss/(miss.max()+1e-10))**2);w/=w.sum()
        m=3*N_SH;M=np.zeros((m,m));H=np.zeros(m)
        add_batch_metric(M,H,V,U-A,w)
        eps=min(.86,.72*float(miss.max()));target=np.clip(np.sqrt(lam),np.sqrt(1-eps),np.sqrt(1+eps))
        nearest=((O*(target/np.sqrt(lam))[:,None,:])@O.swapaxes(-1,-2))@A
        band_force=np.einsum("n,nif,nik->fk",w,V,nearest-A,optimize=True).ravel()
        g=T@T.swapaxes(-1,-2);ig=np.linalg.inv(g)
        n=np.cross(T[:,0],T[:,1]);n/=np.linalg.norm(n,axis=1)[:,None]
        second=Z[:,3:6];e=dot(second,n[:,None,:])
        II=np.stack((e[:,[0,1]],e[:,[1,2]]),axis=1)
        lj=np.linalg.inv(np.linalg.cholesky(g));eig,q=np.linalg.eigh(lj@II@lj.swapaxes(-1,-2))
        fv=(lj.swapaxes(-1,-2)@q).swapaxes(-1,-2)
        contacts=[]
        for sign in (0,1):
            k=eig[:,sign];v=fv[:,sign];v0=v[:,0];v1=v[:,1];hot=np.abs(R*k)
            idx=np.unique(np.r_[np.flatnonzero(hot>.87)[::2],np.argsort(hot)[-44:]])
            if not len(idx):continue
            v=v[idx];v0=v0[idx];v1=v1[idx];k=k[idx]
            k2=np.stack((v0**2,2*v0*v1,v1**2),axis=1)
            Fvv=np.einsum('ia,iaj->ij',k2,second[idx])
            beta=(ig[idx]@T[idx]@Fvv[:,:,None])[:,:,0]
            bvv=np.einsum('ia,iaj->ij',k2,np.stack(S[3:6],axis=1)[idx])
            deriv=np.stack(S[1:3],axis=1)[idx]
            brem=bvv-np.einsum('ia,iaj->ij',beta,deriv)
            dv=np.einsum('ia,iaj->ij',v,deriv);tv=np.einsum('ia,iaj->ij',v,T[idx])
            K=R*(brem[:,:,None]*n[idx,None,:]-2*k[:,None,None]*dv[:,:,None]*tv[:,None,:])
            aim=np.clip(R*k,-.982,.982)-R*k;contacts.append((K.reshape(-1,m),aim,idx,sign))
        if not getattr(self,'verified',False):
            rng=np.random.default_rng(42160);co=rng.normal(size=(N_SH,3))*.003
            d1=np.stack((S[1]@co,S[2]@co),axis=1);d2=np.stack([S[j]@co for j in (3,4,5)],axis=1)
            def principal(h):
                tt=T+h*d1;nn=np.cross(tt[:,0],tt[:,1]);nn/=np.linalg.norm(nn,axis=1)[:,None]
                b=dot(second+h*d2,nn[:,None,:]);bb=np.stack((b[:,[0,1]],b[:,[1,2]]),axis=1)
                inv=np.linalg.inv(np.linalg.cholesky(tt@tt.swapaxes(-1,-2)))
                return np.linalg.eigvalsh(inv@bb@inv.swapaxes(-1,-2))
            dh=2e-6;fp=R*(principal(dh)-principal(-dh))/(2*dh);errs=[]
            for mat,_,idx,sign in contacts:
                use=(eig[idx,1]-eig[idx,0])>1.e-4
                exact=(mat@co.ravel())[use];fd=fp[idx,sign][use]
                if len(exact):errs.append(float(np.max(abs(exact-fd)/(1+abs(fd)))))
            if not errs or max(errs)>1e-5:raise ArithmeticError(('physical signed principal derivative',errs))
            self.verified=True;print('ACTUAL CARTESIAN NORMAL AND SIGNED CURVATURE DIFFERENTIAL',max(errs),flush=True)
        # Real nonlocal feet of the northern cap and its reflected southern copy.
        from scipy.spatial import cKDTree
        X=Z[:,0];sg=np.array([1.,1.,-1.]);npt=len(n);roll=[];geom=[]
        ds=np.stack(S[1:3],axis=1)
        def xpos(i,v):return S[0][i,:,None]*v[:,None,:]
        def norm_change(i,v):
            c=(ig[i]@T[i]@v[:,:,None])[:,:,0]
            return -np.einsum('ia,iaj->ij',c,ds[i])[:,:,None]*n[i,None,:]
        for e0,e1,unit in ((1.,0.,R),(-1.,0.,R),(1.,-1.,2*R),(-1.,1.,2*R)):
            xx=X+e1*R*n;cloud=np.vstack((xx,xx*sg));tree=cKDTree(cloud)
            origin=X+e0*R*n;dist,ind=tree.query(origin,k=5);flat=(dist/unit).ravel()
            cand=np.flatnonzero(flat<.99995)
            if not len(cand):continue
            cand=cand[np.argsort(flat[cand])[:112]]
            i=cand//5;jj=ind.ravel()[cand];j=jj%npt;sep=dist.ravel()[cand];good=sep>1e-12
            i=i[good];jj=jj[good];j=j[good];sep=sep[good]
            if not len(i):continue
            dr=(origin[i]-cloud[jj])/sep[:,None];dj=np.where((jj>=npt)[:,None],dr*sg,dr)
            mat=(xpos(i,dr)+e0*R*norm_change(i,dr)-xpos(j,dj)-e1*R*norm_change(j,dj))/unit
            if not getattr(self,'rolling_checked',False):
                co=np.random.default_rng(316207).normal(size=(N_SH,3))*.003
                dx=S[0]@co;dt=ds@co
                def distances(h):
                    tt=T+h*dt;nn=np.cross(tt[:,0],tt[:,1]);nn/=np.linalg.norm(nn,axis=1)[:,None]
                    px=X+h*dx;src=px+e0*R*nn;dst=px+e1*R*nn
                    return np.linalg.norm(src[i]-np.where((jj>=npt)[:,None],dst[j]*sg,dst[j]),axis=1)/unit
                h=2e-6;fd=(distances(h)-distances(-h))/(2*h);pred=mat.reshape(-1,m)@co.ravel()
                diff=float(np.max(abs(fd-pred)/(1+abs(fd))))
                if diff>2e-6:raise ArithmeticError(('signed cap foot differential',diff))
                print('ACTUAL FOCAL BALL OR TWO-CENTER DISTANCE DERIVATIVE',e0,e1,diff,flush=True)
            roll.append((mat.reshape(-1,m),1.0002-sep/unit))
            geom.append([e0,e1,float(np.min(sep/unit))])
        if roll:self.rolling_checked=True
        axes=np.maximum(np.max(np.abs(S[0]),axis=0),.01)
        # A scaled Hessian filter leaves long displacements inexpensive.
        penalty=(.002+np.sqrt(np.mean((S[3]*.00028)**2+(S[4]*.00033)**2+(S[5]*.00038)**2,axis=0)))/axes
        outputs=[]
        for pressure in (.3,2.,12.):
            K=M.copy();f=np.stack((H,band_force),axis=-1)
            for E,a,_,_ in contacts:
                mult=pressure/max(1,len(a));K+=mult*(E.T@E);f+=mult*(E.T@a)[:,None]
            for E,a in roll:
                mult=1.7*pressure/max(1,len(a));K+=mult*(E.T@E);f+=mult*(E.T@a)[:,None]
            K.flat[::m+1]+=np.repeat(penalty**2,3)
            for col in solve(K,f,assume_a='pos').T:
                D=col.reshape(N_SH,3);outputs.append(D/max(1.,np.max(np.linalg.norm(D,axis=1))/.19))
        return np.stack(outputs),dict(n=len(Z),contact_windows=geom,integrated_frame_error=float(np.sum(area*np.sum((A-U)**2,axis=(1,2)))/np.sum(area)),min_stretch=float(np.sqrt(lam.min())),max_stretch=float(np.sqrt(lam.max())))

def cost(B,coef,times,feet):
    B.world_coeff=coef
    rows=[B.prices(float(t),B.pp,feet)[0] for t in times]
    m=max(x['gram'] for x in rows);f=max(x['focal'] for x in rows)
    val=rates(rows)
    if feet:val+=2*max(0.,max(v['ordinary'] for v in rows)-1.,1.-min(v['opposite'] for v in rows))
    return val,m,f,rows

def initial_state(root,aux):
    def read(name):
        f,=aux.rglob(name);return json.loads(f.read_text())
    sp=read('integrated-spatial-unit-tangents-and-centers-on-the-current-macro-cap.json')
    ce=read('fitted-common-spatial-ring-velocity-windows-on-the-current-closed-cap.json')
    de=read('whole-marked-macro-cap-with-radial-phase-delay-and-exact-angular-lengths.json')
    me=read('prescribed-speed-spatial-meridian-cap-with-common-polar-patch.json')
    wa=read('changed-true-terminal-waist-on-the-same-114-initial-sphere.json')['selected']
    if sp['controls']!=ce['parent_spatial_controls'] or ce['controls']!=de['parent_center'] or de['controls']!=me['parent_phase_delay']:
        raise ValueError('inconsistent saved spatial parent')
    W=Initial(root);term=Ellipses(W.p,wa['params']);ok=term.weights>0;term.weights=term.weights[ok];term.angles=term.angles[ok]
    if sp.get('waist') is not None:term=shape(W.p,term,sp['waist'])
    def bank(n,m,phase,mc,mo,hot=()):
        y=np.unique(np.r_[0.,.014,.028,.14,.287,.563,.715,.878,.951,.966,.975,.985,.9999996,(np.arange(n)+phase)/n,hot])
        B=Physical(W,NewRim(W,term),y,m,np.array(sp['turn']),np.array(sp['actual_parameters']),np.array(sp['controls']),np.array(ce['controls']),np.array(de['controls']),mc,mo)
        B.controls=np.array(me['direction_predictor']);B.mpars=np.array(me['controls']);return B
    return bank,me

def main(root,aux,out):
    bank,me=initial_state(root,aux)
    print('SAVED MERIDIAN POSITION AND BOTH DERIVATIVE AUDITS',me['mixed_Hessian_check'],me['independent_y_differences'],me['angular_position_differences'],flush=True)
    B=bank(25,121,.375,10,5);H=bank(39,199,.635,13,6)
    out.mkdir(exist_ok=True);file=out/'physical-clamped-full-cap-frame-correction-on-the-fixed-initial-metric.json'
    x=np.zeros((4,N_SH,3));held=np.unique(np.r_[np.linspace(0.,1.,17),KN])
    previous=list(aux.rglob('physical-clamped-full-cap-frame-correction-on-the-fixed-initial-metric.json'))
    if previous:
        if len(previous)!=1:raise ValueError('ambiguous frame parent')
        rec=json.loads(previous[0].read_text());row=rec['initial']
        if rec['parent_meridian']!=me['controls'] or rec['steps'] or np.any(rec['controls']):raise ValueError('expected the measured zero-displacement starting frame')
        gmax=max(v['gram'] for v in row);kmax=max(v['focal'] for v in row);best=rates(row)+2*max(0.,max(v['ordinary'] for v in row)-1.,1.-min(v['opposite'] for v in row))
    else:
        best,gmax,kmax,row=cost(H,x,held,True)
        rec=dict(parent_meridian=me['controls'],controls=x.tolist(),initial=row,steps=[],rejected=[])
    def save():file.write_text(json.dumps(rec))
    save();print('WHOLE INITIAL MACRO MOVIE AND FRAME CORRECTION',best,gmax,kmax,row[-1],flush=True)
    extra=[]
    for it in range(12):
        B.world_coeff=x
        y=np.repeat(B.y,len(B.u));valid=(y>LO)&(y<HI)
        ix=np.flatnonzero(valid)[::3]
        all_dirs=[];transfers=[]
        for t in KN[1:]:
            _,g,k=B.prices(float(t),B.pp,False)
            if g.size!=4*y.size or k.size!=y.size:raise ValueError(('signed spectral bank dimensions',g.size,k.size,y.size))
            spectrum=g.reshape(4,y.size).max(axis=0)
            inds=np.unique(np.r_[ix,np.argsort(spectrum)[-80:],np.argsort(k)[-80:]])
            a,st=B.direction(t,inds[valid[inds]]);all_dirs.append(a);transfers.append(st)
        dirs=np.stack(all_dirs,axis=1)
        small=[]
        for j,d in enumerate(dirs):
            for lam in (1.,.5,.25,.125,.0625,.025):
                cand=x+lam*d
                try:score,eg,kc,_=cost(B,cand,KN[1:],False);small.append((score,j,lam,cand))
                except (ArithmeticError,ValueError,np.linalg.LinAlgError):continue
        take=False
        for rank,j,lam,cand in sorted(small,key=lambda z:z[0])[:8]:
            try:score,eg,kg,rr=cost(H,cand,held,True)
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                rec['rejected'].append(dict(it=it,j=j,lam=lam,error=str(e)));save();continue
            cur=dict(it=it,j=j,lam=lam,metric=eg,focal=kg,score=score,terminal=rr[-1])
            if not (score<best-5e-6 and eg<gmax-1e-6):
                rec['rejected'].append(cur);save();continue
            x=cand;best=score;gmax=eg;kmax=kg
            rec['controls']=x.tolist();rec['steps'].append(dict(**cur,all_times=rr,projected_strains=transfers));save()
            print('ACCEPTED THREE COORDINATES FROM THE POLAR FRAME AND CURVATURE LOAD',it,score,eg,kg,rr[-1],flush=True)
            extra.extend(q[v][0] for q in rr for v in ('gram_hot','focal_hot'));take=True;break
        if not take:break
        if it%2==0:B=bank(25,121,.375,10,5,np.unique(np.round(extra,7))[:100])
    del B,H
    F=bank(51,251,.613,16,7);v,g,k,r=cost(F,x,np.unique(np.r_[np.linspace(0.,1.,21),KN]),True)
    rec.update(independent=r,independent_score=v);save()
    print('INDEPENDENT FULL SPECTRUM AND CONTACTS OF THE ACTUAL POLAR-FRAME CORRECTED CAP',v,g,k,r[-1],flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
