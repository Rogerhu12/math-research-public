"""Change both physical endpoints and the actual intervening spheres; compare all material tensors to the moving initial choice."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import linprog, minimize
from scipy.sparse import csr_matrix
from scipy.spatial.distance import pdist
from scipy.spatial.transform import Rotation

import r940_change_the_centered_spherical_endpoint_and_a_smooth_material_map_by_the_two_complete_physical_gram_eigenvalues as core

joint=core.joint
free=core.free


def rigid_seed(axes, terminal, material, model, trials, saved_matrix=None):
    """Rigidly orient the same last world. Every orientation has the same two endpoint material tensors."""
    linear=np.sqrt(3)*np.stack((-material[2],-material[3],material[1]),axis=1)
    left,sv,right=np.linalg.svd(linear); orient=left@right
    assert np.linalg.det(orient)>0 and sv.min()>.01
    inverse=(right.T/sv)@right
    linear_coeff=np.zeros_like(material); linear_coeff[1:4]=material[1:4]
    test=joint.sphere(3)[0]; B=model.tab(test)[0]
    for v in trials:
        Q=orient@Rotation.from_rotvec(v).as_matrix() if saved_matrix is None else saved_matrix
        # Re-expand each rotated single-degree polynomial in the same basis of zonal Legendre polynomials.
        orig=model.tab(test@Q.T)[0]; coeff=np.empty_like(terminal)
        for j in range(7):
            sl=slice(j*j,(j+1)**2)
            coeff[sl]=np.linalg.lstsq(B[:,sl],orig[:,sl]@terminal[sl],rcond=None)[0]
        extra=joint.sphere(2)[0]@Rotation.from_rotvec([.23,.14,-.19]).as_matrix()
        assert np.max(abs(model.tab(extra)[0]@coeff-model.tab(extra@Q.T)[0]@terminal))<2e-11
        spin=Rotation.from_matrix(Q.T@orient).as_rotvec()
        def base(t,spin=spin):
            R=Rotation.from_rotvec(t*spin).as_matrix()
            return ((1-t)*linear_coeff+t*material)@orient@((1-t)*inverse+t*np.eye(3))@R.T
        yield coeff,base,Q


class Diameter:
    def __init__(self,model,rays):
        self.model=model;self.rays=rays;self.design=model.tab(rays)[0]
        self.pairs=[]

    def exchange(self,sc):
        points=self.rays/(self.design@sc.c)[:,None]
        ids=np.triu_indices(len(points),1)
        lengths=pdist(points);seen=[]
        for k in np.argsort(lengths)[::-1]:
            a,b=self.rays[[ids[0][k],ids[1][k]]]
            if any(max(a@x+b@y,a@y+b@x)>1.975 for x,y in seen):continue
            seen.append((a,b));e,f=joint.local_frame(np.array([a,b]))
            def rays(q):
                return core.normalize(np.array([a+e@q[:2],b+f@q[2:]]))
            def value(q):
                z=rays(q);x=z/(self.model.tab(z)[0]@sc.c)[:,None]
                return -np.linalg.norm(x[0]-x[1])
            opt=minimize(value,np.zeros(4),method='L-BFGS-B',bounds=[(-.12,.12)]*4)
            self.pairs.append(rays(opt.x))
            if len(seen)==3:break
        self.directions=np.array(self.pairs)
        self.B=self.model.tab(self.directions.reshape(-1,3))[0]

    def values(self,sc):
        u=(self.B@sc.c).reshape(-1,2);x=self.directions/u[:,:,None]
        return sc.s*np.linalg.norm(x[:,0]-x[:,1],axis=1)+2*sc.d


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda f:np.load(next(root.rglob(f)))
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    terminal=np.load(next((root/'object').rglob('actual-material-map-and-surface-on-the-connected-two-integral-sphere.npz')))
    ref0=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    q=ref0['local_time'];j=ref0['interval'];donor=old['donor']
    cstart=(1-q)*old['coeff'][j]+q*old['coeff'][j+1]+np.mean(ref0['beta'])*donor
    cend=terminal['physical'][-1];cmap=terminal['angular'][-1];L=int(np.sqrt(len(cmap)))-1
    axes=terminal['axes'];m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*i+1 for i in range(6)])))
    quadr,wt=joint.quad(cfg['quad']);mt=m.tab(quadr);geo=free.first.last.RawGeometry(axes,quadr)
    val=geo.B@old['coeff'][0];_,_,area,mean,_=free.geo.moments(val,np.zeros_like(val),geo.B@donor,wt,0.,0.,True)
    fixed=[mean,mean**2-4*np.pi*area]
    def section(c):
        with np.errstate(invalid='ignore',divide='ignore'):
            res=free.prev.Section(m,c,float(bal['offset']),mt,wt,donor,fixed)
        if not np.isfinite(res.s) or res.s<=0 or not np.isfinite(res.d):raise ValueError('nonpositive Steiner discriminant')
        return res
    sc0=section(cstart)
    gn=joint.sphere(cfg['work'])[0]@Rotation.from_rotvec([.026,.055,.079]).as_matrix()
    an=joint.sphere(cfg['audit'])[0]@Rotation.from_rotvec([-.051,.093,.017]).as_matrix()
    seednet=joint.sphere(2)[0]@Rotation.from_rotvec([.13,.04,-.043]).as_matrix()
    seedgrid=core.Grid(seednet,sc0,L);seedguard=free.first.last.RawGeometry(axes,seednet)
    rotations=[np.zeros(3)]
    for angle in cfg['turns']:
        for a in np.eye(3):
            rotations.extend([angle*a,-angle*a])
    seedRows=[];best=None;seedtimes=np.linspace(0,1,9)[1:]
    saved=next((root/'chosen').rglob('rigidly-aligned-direct-physical-sphere-seeds.npz'),None)
    warm=np.load(saved) if saved else None
    for i,(cw,clock,Q) in enumerate(rigid_seed(axes,cend,cmap,m,rotations if warm is None else [np.zeros(3)], None if warm is None else warm['rotation'])):
        if warm is not None:
            assert np.max(abs(cw-warm['raw_end']))<2e-12 and np.array_equal(cstart,warm['raw_start'])
            best=0.,int(warm['choice']),warm['raw_end'].copy(),clock,Q.copy();seedRows=warm['prices'].tolist();break
        sp=[];rr=[];ja=[]
        try:
            for t in seedtimes:
                sc=section((1-t)*cstart+t*cw);z=seedgrid.evaluate(clock(t),sc)
                sp.append(abs(z[0]).max());rr.append(min(seedguard.budget(sc)));ja.append(z[1].min())
        except (ValueError,AssertionError,np.linalg.LinAlgError):
            continue
        price=max(sp)+14*max(0,.81-min(rr))+100*max(0,.0002-min(ja))
        seedRows.append([i,price,max(sp),min(rr),min(ja)])
        if best is None or price<best[0]:best=price,i,cw.copy(),clock,Q.copy()
    assert best is not None
    _,i,cend,base,Q=best
    np.savez_compressed(out/'rigidly-aligned-direct-physical-sphere-seeds.npz',prices=seedRows,choice=i,rotation=Q,raw_start=cstart,raw_end=cend,terminal_chart=cmap)
    print('DIRECT TWO ENDS AND INTERIOR SEED',seedRows,flush=True)
    # Columns consist of independent initial, terminal, middle physical sections and terminal/middle material corrections.
    na,nb,nc=cfg['shapes'];nh=len(cmap)*3;nm=3*(cfg['mid_degree']+1)**2
    cuts=np.cumsum([0,na,nb,nc,nh,nm]);N=cuts[-1];sl=[slice(a,b) for a,b in zip(cuts[:-1],cuts[1:])]
    matend=np.zeros_like(cmap);matmid=np.zeros_like(cmap);middle=np.zeros_like(cstart)
    times=np.r_[0.,np.array(cfg['clocks'])];audit_times=np.linspace(0,1,cfg['audit_times']);h=cfg['delta']
    banks=[core.ContactBank(axes) for _ in times];diameter=Diameter(m,joint.sphere(3)[0])
    rawguard=free.first.last.RawGeometry(axes,joint.sphere(4)[0]);R=cfg['radius'];Dlimit=cfg['diameter']
    def physical_state(t,ca,cb,cm):
        return section((1-t)*ca+t*cb+4*t*(1-t)*cm)
    def material(t,e,middle_clock):
        return base(t)+t*e+4*t*(1-t)*middle_clock
    def slices(ca,cb,cm,ee,mm,ns,ts,exchange):
        g0=core.Grid(ns,section(ca),L);spect=[];radius=[];jac=[];signed=None;ww=None
        for k,t in enumerate(ts):
            sc=physical_state(t,ca,cb,cm)
            if exchange:banks[k].separate(sc,R)
            if ts is times:radius.append(banks[k].budget(sc))
            else:radius.append(rawguard.budget(sc))
            co=material(t,ee,mm);z=g0.evaluate(co,sc);spect.append(abs(z[0]).max());jac.append(z[1].min())
            if t==1:
                ww=[free.weights(g0.x,z[3][1],s,160) for s in (1,-1)]
                signed=[core.smooth_motion(g0.x,z[3][1],w,s)[0] for s,w in zip((1,-1),ww)]
        if exchange:diameter.exchange(section(ca))
        D=diameter.values(section(ca)).max()
        return np.asarray(spect),np.asarray(radius),np.asarray(jac),np.array(signed),ww,D
    def score(v):
        e,r,j,mark,w,D=v
        return float(max(e)+cfg['wg']*max(0,R-np.min(r))+cfg['wm']*max(0,.3*D+cfg['signed_slack']-min(mark))+8*max(0,D-Dlimit)+150*max(0,.0002-min(j)))
    history=[];changes=[];tries=[]
    for step in range(cfg['steps']+1):
        v=slices(cstart,cend,middle,matend,matmid,gn,times,True)
        a=slices(cstart,cend,middle,matend,matmid,an,audit_times,False)
        row=[step,score(v),max(v[0]),np.min(v[1]),min(v[2]),*v[3],v[5],score(a),max(a[0]),np.min(a[1]),min(a[2]),*a[3]]
        history.append(row);changes.append(np.r_[cstart,cend,middle,matend.ravel(),matmid.ravel()])
        print('CHANGED DIRECT TWO-INTEGRAL MOVIE',row,'INDIVIDUAL WORK CLOCKS',v[0].tolist(),flush=True)
        np.savez_compressed(out/'both-physical-ends-interior-and-the-complete-material-path.npz',history=history,accepted=changes,tries=tries,
           initial=cstart,terminal=cend,middle=middle,material_end=matend,material_mid=matmid,rotation=Q,chart=cmap,work_clocks=times,
           validation_clocks=audit_times,work_gram=v[0],work_radii=v[1],validation_gram=a[0],validation_radii=a[1],diameter_pairs=diameter.directions,axes=axes)
        if step==cfg['steps']:break
        g0=core.Grid(gn,section(cstart),L);frame=g0.xp;G0,X0=core.physical(section(cstart),gn)
        whit=frame@np.linalg.inv(np.linalg.cholesky(frame.transpose(0,2,1)@G0@frame)).transpose(0,2,1)
        perturb=np.eye(49)[1:1+max(na,nb,nc)];rows=[];bounds=[]
        def add(S,B,group):
            Z=np.pad(S,((0,0),(0,4)));Z[:,N+group]=-1;rows.append(Z);bounds.extend(B)
        def derivatives(sc):
            return [(section(sc.c-h*d),section(sc.c+h*d),h) for d in perturb]
        initial_pm=derivatives(section(cstart))[:na]
        initG=[];initX=[]
        for sm,sp,ds in initial_pm:
            gm,xm=core.physical(sm,gn);gp,xp=core.physical(sp,gn)
            initG.append((gp-gm)/(2*ds));initX.append((xp-xm)/(2*ds))
        dg=np.stack(initG,axis=-1);dx=np.stack(initX,axis=-1)
        dvals=diameter.values(section(cstart))
        ddiam=np.stack([(diameter.values(sp)-diameter.values(sm))/(2*ds) for sm,sp,ds in initial_pm],axis=1)
        DD=np.zeros((len(dvals),N));DD[:,sl[0]]=ddiam;add(DD,Dlimit-dvals,3)
        for k,t in enumerate(times):
            f=4*t*(1-t);sc=physical_state(t,cstart,cend,middle);pm=derivatives(sc)
            # The three affine signed focal matrices and outward support at all retained angles.
            gb=banks[k];fv=gb.fields(gb.small.B,sc,R+cfg['curv_buffer'])
            fg=np.stack([(gb.fields(gb.small.B,sp,R+cfg['curv_buffer'])-gb.fields(gb.small.B,sm,R+cfg['curv_buffer']))/(2*ds) for sm,sp,ds in pm],axis=2)
            FC=np.zeros((*fv.shape,N))
            for s,z,n in zip(sl[:3],(1-t,t,f),(na,nb,nc)):FC[:,:,s]=z*fg[:,:,:n]
            add(-FC.reshape(-1,N),fv.ravel(),1)
            if t==0:continue
            co=material(t,matend,matmid);spec,_,_,pack=g0.evaluate(co,sc);ww=v[4]
            S,J,mag=g0.design(co,sc,pm,ww);SS=np.zeros((*spec.shape,N));km=len(pm)
            Y=whit@pack[4]
            dref=np.einsum('nai,nabk,nbi->nik',Y,dg,Y,optimize=True)
            for s,z,n in zip(sl[:3],(1-t,t,f),(na,nb,nc)):SS[:,:,s]=z*S[:,:,:n]
            SS[:,:,sl[0]]-=dref;SS[:,:,sl[3]]=t*S[:,:,km:];SS[:,:,sl[4]]=f*S[:,:,km:km+nm]
            if step==0 and k in (1,len(times)-1):
                rng=np.random.default_rng(27183)
                z=rng.standard_normal(N);z/=np.linalg.norm(z);kk=2e-6;traces=[];positions=[]
                for epsi in (-kk,kk):
                    ca=cstart.copy();cb=cend.copy();cm=middle.copy()
                    for raw,scut,nl in zip((ca,cb,cm),sl[:3],(na,nb,nc)):raw[1:1+nl]+=epsi*z[scut]
                    ee=matend+epsi*z[sl[3]].reshape(-1,3);mm=matmid.copy();mm[:nm//3]+=epsi*z[sl[4]].reshape(-1,3)
                    gg=core.Grid(gn,section(ca),L);outpm=gg.evaluate(material(t,ee,mm),physical_state(t,ca,cb,cm))
                    traces.append(outpm[0]);positions.append((gg.x,outpm[3][1]))
                fd=(traces[1]-traces[0])/(2*kk);error=np.max(abs(fd-SS@z))
                print('FULL JOINT INITIAL TERMINAL MIDDLE MATERIAL GRAM DERIVATIVE',t,error,flush=True)
                assert error<.007
            add(SS.reshape(-1,N),-spec.ravel(),0);add(-SS.reshape(-1,N),spec.ravel(),0)
            if t==1:
                for sign,weight,grad,mag0 in zip((1,-1),ww,J,mag):
                    _,dX=core.smooth_motion(pack[1],g0.x,weight,sign)
                    gm=np.zeros(N);gm[sl[0]]=np.einsum('na,nak->k',dX,dx);gm[sl[1]]=grad[:nb];gm[sl[3]]=grad[km:]
                    add(.3*DD-gm[None],mag0-.3*dvals-cfg['signed_slack'],2)
        bounds0=[(-cfg['raw_step'],cfg['raw_step'])]*(na+nb+nc)
        order=np.repeat(np.concatenate([np.full(2*j+1,max(1,j)) for j in range(L+1)]),3)
        bounds0.extend([(-cfg['map_step']/o,cfg['map_step']/o) for o in np.r_[order,order[:nm]]])
        sol=linprog(np.r_[np.zeros(N),1,cfg['wg'],cfg['wm'],8.],A_ub=csr_matrix(np.vstack(rows)),b_ub=bounds,bounds=bounds0+[(0,None)]*4,method='highs')
        if not sol.success:
            print('DIRECT PHYSICAL LP',sol.message,flush=True);break
        accept=False
        for scale in .5**np.arange(11):
            z=sol.x[:N]*scale;ca=cstart.copy();cb=cend.copy();cm=middle.copy()
            for c,s,n in zip((ca,cb,cm),sl[:3],(na,nb,nc)):c[1:n+1]+=z[s]
            ee=matend+z[sl[3]].reshape(-1,3);mm=matmid.copy();mm[:nm//3]+=z[sl[4]].reshape(-1,3)
            try:
                new=slices(ca,cb,cm,ee,mm,gn,times,False);extra=slices(ca,cb,cm,ee,mm,an,audit_times,False)
            except (ValueError,AssertionError,np.linalg.LinAlgError):continue
            tries.append([step,scale,score(new),score(extra),max(new[0]),np.min(new[1]),min(new[3]),new[5]])
            if score(new)<score(v)-1e-5 and score(extra)<score(a)+.05 and min(new[2])>.0001 and min(extra[2])>.0001:
                cstart,cend,middle,matend,matmid=ca,cb,cm,ee,mm;accept=True;break
        if not accept:break
if __name__=='__main__':main()
