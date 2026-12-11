"""Fit the full two-metric on several true worlds to one positive scalar times the round metric in independent disk-free spherical charts."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from scipy.spatial import cKDTree
from scipy.spatial.transform import Rotation

import r940_change_both_physical_spheres_and_the_interior_of_their_direct_two_integral_movie_against_one_fixed_reference as movie

core=movie.core
joint=core.joint
smooth=core.smooth
free=core.free


class Contacts(core.ContactBank):
    def __init__(self,axes,search):
        self.axes=axes;self.search=search;self.n,self.raw,_,_=search[0];self.points=[]

    def separate(self,sc,r):
        chosen=[];active=[]
        from scipy.optimize import minimize
        for nodes,raw,ii,jj in self.search:
            val=self.fields(raw.B,sc,r);lowest=np.full_like(val,np.inf)
            np.minimum.at(lowest,ii,val[jj]);np.minimum.at(lowest,jj,val[ii])
            active.extend(nodes[np.unique(np.argsort(val,axis=0)[:50].ravel())])
            for sign in range(3):
                for k in np.flatnonzero(val[:,sign]<=lowest[:,sign]):
                    v=nodes[k];frame=core.frames(v[None])[0]
                    def point(z):
                        x=v+frame@z;return x/np.linalg.norm(x)
                    def fun(z):return self.fields(free.first.last.RawGeometry(self.axes,point(z)[None]).B,sc,r)[0,sign]
                    opt=minimize(fun,np.zeros(2),method='L-BFGS-B',bounds=[(-.09,.09)]*2,options=dict(ftol=2e-14,gtol=8e-9,maxiter=27))
                    x=point(opt.x)
                    if all(x@y<1-2e-12 for y in self.points):self.points.append(x)
        self.small=free.first.last.RawGeometry(self.axes,np.vstack((active,self.points)))


class Coordinates:
    def __init__(self,world,L,mesh,faces,cfg):
        finite=free.Chart(world,mesh,faces)
        coeff=None
        for lev in cfg['chart_degrees']:
            work=smooth.Work(world,lev,2*lev+6,4*lev+16)
            if coeff is None:
                coeff=work.H.T@(work.w[:,None]*finite.at_raw(work.n)[0])
                sign=np.sign(np.median(work.jet(coeff)[-1]));assert sign!=0
            else:
                v=np.zeros(((lev+1)**2,3));v[:len(coeff)]=coeff;coeff=v
            for k in range(cfg['newton']):
                coeff,step=work.update(coeff,sign,.12,1.0,.001,cfg['linear_iter'],False)
                if not step:break
        self.c=coeff;self.L=lev;self.phase=np.diag([1.,1.,sign])
        w=smooth.Work(world,lev,3*lev+13,6*lev+25)
        u=w.jet(coeff)[0];_,self.a,_=smooth.center(u,w.mu)
        self.check=w.evaluate(coeff,sign)
        self.anchor=w.n

    def jets(self,n):
        H,P,Q=smooth.basis(n,self.L)
        V=H@self.c;r=np.linalg.norm(V,axis=1);v=V/r[:,None]
        A=np.stack((P@self.c,Q@self.c),axis=2)
        A=(A-v[:,:,None]*np.einsum('ni,nik->nk',v,A)[:,None,:])/r[:,None,None]
        a=self.a;b0=a@a;ad=v@a;denom=1+2*ad+b0
        b=((1-b0)*v+2*(1+ad[:,None])*a)/denom[:,None]
        deriv=((1-b0)*A+2*(a-b)[:,:,None]*np.einsum('i,nik->nk',a,A)[:,None,:])/denom[:,None,None]
        return b@self.phase,self.phase.T@deriv

    def inverse(self,desired,guess):
        seed=core.normalize(guess.copy())
        for restart in range(2):
            for _ in range(32):
                out,J=self.jets(seed);res=desired-out;err=np.linalg.norm(res,axis=1)
                if err.max()<3e-11:return seed,err.max()
                rhs=np.einsum('nij,ni->nj',J,res)
                du=np.linalg.solve(J.transpose(0,2,1)@J,rhs[:,:,None])[:,:,0]
                du*=np.minimum(1.,.36/np.maximum(1e-13,np.linalg.norm(du,axis=1)))[:,None]
                tangent=np.einsum('nij,nj->ni',core.frames(seed),du)
                for scale in .5**np.arange(7):
                    good=err>2e-12
                    if not good.any():break
                    ix=np.flatnonzero(good);test=core.normalize(seed[ix]+scale*tangent[ix])
                    now=np.linalg.norm(self.jets(test)[0]-desired[ix],axis=1)
                    keep=now<err[ix];seed[ix[keep]]=test[keep]
                    err[ix[keep]]=0.
            out=self.jets(seed)[0];bad=np.linalg.norm(out-desired,axis=1)>3e-11
            tree=cKDTree(self.jets(self.anchor)[0]);seed[bad]=self.anchor[tree.query(desired[bad])[1]]
        return seed,np.linalg.norm(self.jets(seed)[0]-desired,axis=1).max()


def proper_match(a,b):
    l,_,r=np.linalg.svd(a.T@b);return l@np.diag([1.,1.,np.linalg.det(l@r)])@r


def prices(world,chart,n,L):
    target,J=chart.jets(n);basis=smooth.basis(target,L)[0];f=core.frames(n)
    G,X=core.physical(world,n);P=f.transpose(0,2,1)@G@f
    C=np.linalg.inv(np.linalg.cholesky(P)).transpose(0,2,1)
    J1=J@C;ee,V=np.linalg.eigh(J1.transpose(0,2,1)@J1)
    return np.log(ee),basis,f@C@V


def fit_scalar(data,L):
    rows=[];rhs=[]
    for eig,basis,_ in data:
        for j in (0,1):
            for k in (-1,1):
                rows.append(np.c_[k*basis,-np.ones(len(basis))]);rhs.extend(-k*eig[:,j])
    sol=linprog(np.r_[np.zeros((L+1)**2),1.],A_ub=csr_matrix(np.vstack(rows)),b_ub=rhs,bounds=[(-6.,6.)]*((L+1)**2)+[(0,None)],method='highs')
    assert sol.success,sol.message
    return sol.x[:-1]


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda k:np.load(next(root.rglob(k)))
    states=get('both-physical-ends-interior-and-the-complete-material-path.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    orig=np.load(next((root/'object').rglob('actual-material-map-and-surface-on-the-connected-two-integral-sphere.npz')))
    axes=states['axes'];m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*i+1 for i in range(6)])))
    a,quadrature_weights=joint.quad(112);mt=m.tab(a);B=free.first.last.RawGeometry(axes,a).B;v=old['donor'];z=B@old['coeff'][0]
    _,_,area,mean,_=free.geo.moments(z,np.zeros_like(z),B@v,quadrature_weights,0.,0.,True);fixed=[mean,mean**2-4*np.pi*area]
    common_offset=0.
    def section(c,extra=0.):
        return free.prev.Section(m,c,float(bal['offset'])+common_offset+extra,mt,quadrature_weights,v,fixed)
    ca,cb,cm=[states[k].copy() for k in ('initial','terminal','middle')]
    cmap=states['chart'];L0=int(np.sqrt(len(cmap)))-1;Q=states['rotation']
    _,base,_=next(movie.rigid_seed(axes,orig['physical'][-1],cmap,m,[np.zeros(3)],Q))
    def chartseed(t,n):
        return core.normalize(smooth.basis(n,L0)[0]@(base(t)+t*states['material_end']+4*t*(1-t)*states['material_mid']))
    ts=np.array(cfg['clocks']);assert ts[0]==0 and ts[-1]==1
    worlds=[section((1-t)*ca+t*cb+4*t*(1-t)*cm) for t in ts]
    mesh,faces=joint.sphere(cfg['triangulation'])[:2];marks=joint.sphere(3)[0]@Rotation.from_rotvec([.032,-.05,.11]).as_matrix()
    coords=[];mapped=None
    for i,(t,world) in enumerate(zip(ts,worlds)):
        guess=chartseed(t,marks)
        saved=root/'fitted-charts'/('true-spherical-chart-'+str(i)+'.npz')
        if saved.exists():
            with np.load(saved) as item:
                assert abs(float(item['time'])-t)<1e-15
                chart=Coordinates.__new__(Coordinates)
                chart.c=item['harmonic'].copy();chart.a=item['boost'].copy();chart.phase=item['gauge'].copy()
            chart.L=int(np.sqrt(len(chart.c)))-1
            chart.anchor=mesh
            chart.check=['restored',len(chart.c),np.linalg.det(chart.phase)]
        else:
            chart=Coordinates(world,L0,mesh,np.array(faces),cfg)
            if i:
                chart.phase=chart.phase@proper_match(chart.jets(guess)[0],target)
        if i==0:target=chart.jets(marks)[0]
        coords.append(chart)
        print('PHYSICAL SPHERE CHART AND INDEPENDENT DISTORTION',t,chart.check,flush=True)
        np.savez_compressed(out/('true-spherical-chart-'+str(i)+'.npz'),harmonic=chart.c,boost=chart.a,gauge=chart.phase,time=t)
        if i==len(ts)-1:
            mapped,inv=chart.inverse(target,guess)
            print('FULL SIGNED MARK TRUE INVERSION RESIDUAL',inv,flush=True)
            assert inv<2e-7
    raw=joint.sphere(cfg['work'])[0]@Rotation.from_rotvec([.069,.026,.11]).as_matrix()
    audit=joint.sphere(cfg['audit'])[0]@Rotation.from_rotvec([-.031,.094,.019]).as_matrix()
    ld=cfg['density_degree'];hist=[];tries=[]
    def build(va,vb,vm):
        return [section((1-t)*va+t*vb+4*t*(1-t)*vm) for t in ts]
    density=None;D=movie.Diameter(m,joint.sphere(3)[0]);search=[]
    for level,rotation in [(5,[0.,0.,0.]),(4,[.321,-.179,.217])]:
        nodes,faces=joint.sphere(level)[:2];nodes=nodes@Rotation.from_rotvec(rotation).as_matrix();faces=np.asarray(faces)
        ii=faces.ravel();jj=faces[:,[1,2,0]].ravel()
        search.append((nodes,free.first.last.RawGeometry(axes,nodes),ii,jj))
    guards=[Contacts(axes,search) for t in ts]
    witness=core.normalize(np.array([[.07065244476795243,.9653808713466377,-.2510936185694844]])@Q)[0]
    for guard in guards:guard.points.append(witness.copy())
    def evaluate(va,vb,vm,dens,exchange=False):
        ss=build(va,vb,vm);train=[prices(x,c,raw,ld) for x,c in zip(ss,coords)]
        if dens is None:dens=fit_scalar(train,ld)
        test=[prices(x,c,audit,ld) for x,c in zip(ss,coords)]
        er=lambda data:[float(np.max(abs(e+(H@dens)[:,None]))) for e,H,_ in data]
        end_rays,err=coords[-1].inverse(target,mapped)
        if err>2e-7:raise ValueError("orientation trial could not invert every actual marked ray")
        evaluate.rays=end_rays
        xx=core.physical(ss[0],marks)[1];yy=core.physical(ss[-1],end_rays)[1]
        weights=[free.weights(xx,yy,k,160) for k in (1,-1)]
        mags=[core.smooth_motion(xx,yy,w,k)[0] for w,k in zip(weights,(1,-1))]
        if exchange:D.exchange(ss[0])
        diam=D.values(ss[0]);rr=[]
        for guard,sec in zip(guards,ss):
            if exchange:guard.separate(sec,.1*max(diam)+cfg['radius_slack'])
            rr.append(guard.budget(sec))
        return ss,train,er(train),er(test),dens,xx,yy,weights,mags,diam,np.array(rr)
    def score(a):
        return max(a[2])+cfg['wg']*max(0.,.1*max(a[-2])+cfg['radius_slack']-np.min(a[-1]))+cfg['wm']*max(0.,.3*max(a[-2])+cfg['mark_slack']-min(a[-3]))
    h=3e-6;ns=cfg['shape_columns'];ends=np.cumsum([0,*ns]);M=ends[-1];Dcols=np.eye(49)[1:1+max(ns)]
    for step in range(cfg['steps']+1):
        res=evaluate(ca,cb,cm,density,True);sections,train,peaks,validation,density,xx,yy,weights,mags,diam,rr=res
        mapped=evaluate.rays
        row=[step,score(res),max(peaks),max(validation),min(mags),max(diam),rr.min()]
        hist.append(row);print('COMMON POSITIVE SCALAR AND PHYSICAL CORRECTION',row,'all clocks',peaks,validation,'both signs',mags,flush=True)
        np.savez_compressed(out/'one-common-conformal-metric-and-changed-true-spheres.npz',history=hist,tries=tries,initial=ca,terminal=cb,middle=cm,density=density,clocks=ts,
                            initial_rays=marks,terminal_rays=mapped,ref_rotation=Q,axes=axes,work=peaks,independent=validation,signs=mags,focal=rr,common_parallel_offset=common_offset,gauges=np.array([c.phase for c in coords]))
        if step==cfg['steps']:break
        N=M+len(density)+8;rot_start=M+len(density);hoff=N-2;dmax=N-1;rows=[];rhs=[]
        def add(A,v,channel):
            block=np.pad(A,((0,0),(0,3)))
            if channel is not None:block[:,N+channel]=-1
            rows.append(block);rhs.extend(v)
        ds=[[(section(sc.c-h*q),section(sc.c+h*q)) for q in Dcols] for sc in sections]
        dD=(np.stack([D.values(y)-D.values(x) for x,y in ds[0][:ns[0]]],axis=1)/(2*h));diamrow=np.zeros((len(diam),N));diamrow[:,:ns[0]]=dD;diamrow[:,hoff]=2.;diamrow[:,dmax]=-1.
        add(diamrow,max(diam)-diam,None);required=.1*max(diam)+cfg['radius_slack']+.0004
        for i,(t,(e,H,W),pm,bk,sc) in enumerate(zip(ts,train,ds,guards,sections)):
            deltaG=np.stack([(core.physical(y,raw)[0]-core.physical(x,raw)[0])/(2*h) for x,y in pm],axis=3)
            J=-np.einsum('nai,nabk,nbi->nik',W,deltaG,W,optimize=True);S=np.zeros((*e.shape,N))
            fv=bk.fields(bk.small.B,sc,required)
            gb=np.stack([(bk.fields(bk.small.B,y,required)-bk.fields(bk.small.B,x,required))/(2*h) for x,y in pm],axis=2)
            G=np.zeros((*fv.shape,N))
            for j,z in enumerate((1-t,t,4*t*(1-t))):
                S[:,:,ends[j]:ends[j+1]]=z*J[:,:,:ns[j]];G[:,:,ends[j]:ends[j+1]]=z*gb[:,:,:ns[j]]
            S[:,:,M:rot_start]=H[:,None,:]
            y=coords[i].jets(raw)[0];_,hp,hq=smooth.basis(y,ld)
            gradient=np.einsum("nij,nj->ni",core.frames(y),np.stack((hp@density,hq@density),axis=1))
            gauge=np.cross(y,gradient)
            S[:,:,rot_start:rot_start+3]=t*gauge[:,None,:];S[:,:,rot_start+3:rot_start+6]=4*t*(1-t)*gauge[:,None,:]
            minus=section(sc.c,-h);plus=section(sc.c,h)
            dGh=(core.physical(plus,raw)[0]-core.physical(minus,raw)[0])/(2*h)
            S[:,:,hoff]=-np.einsum('nai,nab,nbi->ni',W,dGh,W,optimize=True)
            G[:,:,hoff]=(bk.fields(bk.small.B,plus,required)-bk.fields(bk.small.B,minus,required))/(2*h)
            G[:,:,dmax]=.1*(bk.fields(bk.small.B,sc,required+.001)-fv)/.001
            val=e+(H@density)[:,None];add(S.reshape(-1,N),-val.ravel(),0);add(-S.reshape(-1,N),val.ravel(),0);add(-G.reshape(-1,N),fv.ravel(),1)
        dX=np.stack([(core.physical(y,marks)[1]-core.physical(x,marks)[1])/(2*h) for x,y in ds[0][:ns[0]]],axis=2)
        dY=np.stack([(core.physical(y,mapped)[1]-core.physical(x,mapped)[1])/(2*h) for x,y in ds[-1][:ns[1]]],axis=2)
        y,Jend=coords[-1].jets(mapped);normal=core.frames(mapped)
        dx_dr=[]
        for axis in np.eye(3):
            du=np.linalg.solve(Jend.transpose(0,2,1)@Jend,np.einsum("nij,ni->nj",Jend,-np.cross(axis,y))[:,:,None])[:,:,0]
            dr=np.einsum("nij,nj->ni",normal,du);dt=1e-6
            xa=core.physical(sections[-1],core.normalize(mapped-dt*dr))[1];xb=core.physical(sections[-1],core.normalize(mapped+dt*dr))[1]
            dx_dr.append((xb-xa)/(2*dt))
        dx_dr=np.stack(dx_dr,axis=2)
        for k,w,mag in zip((1,-1),weights,mags):
            dx=core.smooth_motion(yy,xx,w,k)[1];dy=core.smooth_motion(xx,yy,w,k)[1];J=np.zeros(N)
            J[:ends[1]]=np.einsum('ni,nik->k',dx,dX);J[ends[1]:ends[2]]=np.einsum('ni,nik->k',dy,dY)
            J[rot_start:rot_start+3]=np.einsum("ni,nik->k",dy,dx_dr)
            dn0=(core.physical(section(sections[0].c,h),marks)[1]-core.physical(section(sections[0].c,-h),marks)[1])/(2*h)
            dn1=(core.physical(section(sections[-1].c,h),mapped)[1]-core.physical(section(sections[-1].c,-h),mapped)[1])/(2*h)
            J[hoff]=np.sum(dx*dn0)+np.sum(dy*dn1);J[dmax]=-.3
            add(-J[None],np.array([mag-.3*max(diam)-cfg['mark_slack']]),2)
        bounds=[(-cfg['physical_step'],cfg['physical_step'])]*M+[(-.06,.06)]*len(density)+[(-cfg['phase_step'],cfg['phase_step'])]*6+[(-cfg['offset_step'],cfg['offset_step']),(None,None)]+[(0,None)]*3
        sol=linprog(np.r_[np.zeros(N),1,cfg['wg'],cfg['wm']],A_ub=csr_matrix(np.vstack(rows)),b_ub=rhs,bounds=bounds,method='highs')
        if not sol.success:break
        accept=False;old_gauge=[x.phase.copy() for x in coords];old_offset=common_offset
        for scale in .5**np.arange(10):
            z=sol.x[:N]*scale;args=[ca.copy(),cb.copy(),cm.copy()]
            for j,pa in enumerate(args):pa[1:ns[j]+1]+=z[ends[j]:ends[j+1]]
            dd=density+z[M:rot_start];common_offset=old_offset+z[hoff]
            for i,(t,x) in enumerate(zip(ts,coords)):
                delta=t*z[rot_start:rot_start+3]+4*t*(1-t)*z[rot_start+3:rot_start+6]
                x.phase=old_gauge[i]@Rotation.from_rotvec(delta).as_matrix().T
            try:trial=evaluate(*args,dd)
            except (ValueError,np.linalg.LinAlgError):continue
            tries.append([step,scale,score(trial),max(trial[3]),min(trial[8])])
            if score(trial)<score(res)-4e-6 and max(trial[3])<max(validation)+.055:
                ca,cb,cm=args;density=dd;accept=True;break
        if not accept:
            common_offset=old_offset
            for x,gauge in zip(coords,old_gauge):x.phase=gauge
            break
    # At a common gauged direction the best unrestricted positive scalar is the midpoint of the two extreme log requirements.
    # This comparison samples exactly the same spherical directions through all independently inverted charts.
    marks2=joint.sphere(2)[0]@Rotation.from_rotvec([.127,-.089,.067]).as_matrix()
    targets=coords[0].jets(marks2)[0];values=[];inverse_rays=[];errors=[]
    for i,(t,world,chart) in enumerate(zip(ts,build(ca,cb,cm),coords)):
        where,err=chart.inverse(targets,chartseed(t,marks2))
        assert err<2e-7;inverse_rays.append(where);errors.append(err)
        values.append(prices(world,chart,where,0)[0])
    values=np.array(values)
    low=values.min(axis=(0,2));high=values.max(axis=(0,2));best=(high-low)/2
    common_basis=smooth.basis(targets,ld)[0];fed=np.max(np.abs(values+(common_basis@density)[None,:,None]),axis=(0,2))
    kk=np.argmax(best)
    print('FREE COMMON SCALAR AT THE SAME INVERTED SPHERICAL RAYS',best[kk],np.tanh(best[kk]),fed.max(),targets[kk],max(errors),flush=True)
    np.savez_compressed(out/'shared-spherical-rays-and-optimal-scalar-at-every-real-section.npz',target=targets,rays=inverse_rays,logs=values,
                        midpoint=-(high+low)/2,best=best,held=fed,inverse_errors=errors)
if __name__=='__main__':main()

