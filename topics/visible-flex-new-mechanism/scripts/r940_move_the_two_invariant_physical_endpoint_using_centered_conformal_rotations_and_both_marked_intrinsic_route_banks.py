"""Change a real endpoint shape while the conformal registrations preserve the centered spherical gauge."""
import json,sys
from pathlib import Path
import numpy as np
from flint import arb
from scipy.sparse import csr_matrix
from scipy.optimize import linprog
from scipy.spatial.transform import Rotation
from scipy.stats import qmc
import r940_move_both_ends_of_every_physical_material_mark_with_all_retained_intrinsic_routes_and_both_rigid_signs as mobile

free=mobile.free
joint=mobile.joint


def rotfit(x,y,w):
    u,s,v=np.linalg.svd((y*w[:,None]).T@x)
    return u@np.diag([1.,1.,np.linalg.det(u@v)])@v


def route_lengths(surface,paths,marks):
    loc=[];sizes=[]
    for path,(i,j) in zip(paths,zip(*np.triu_indices(len(marks),1))):
        loc.append(np.vstack((marks[i],path[1:-1],marks[j])))
        sizes.append(len(path))
    xx=surface.evaluate(np.vstack(loc))[0];values=[];start=0
    for n in sizes:
        d=np.linalg.norm(np.diff(xx[start:start+n],axis=0),axis=1);start+=n
        values.append(mobile.secant(d).sum() if d.max()<1.95*mobile.R else 20.)
    return np.asarray(values)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(root.rglob(name)))
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    histw=get('actual-physical-spherical-changes-and-linear-Steiner-clock.npz')
    six=get('final-six-physical-marks-and-exact-global-twists-after-continuous-exchange.npz')
    ch=json.loads(next(root.rglob('a-concrete-initial-mass-station-and-two-physical-macro-marks.json')).read_text())['chosen']
    ep=json.loads(next(root.rglob('true-steiner-corrected-terminal-geometry.json')).read_text())
    axes=histw['axes'];m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*z+1 for z in range(6)])))
    v=old['donor'];tabpts,w=joint.quad(120);tab=m.tab(tabpts);raw=free.first.last.RawGeometry(axes,tabpts)
    z=raw.B@old['coeff'][0];_,_,A,M,_=free.geo.moments(z,np.zeros_like(z),raw.B@v,w,0.,0.,True);ref=[M,M*M-4*np.pi*A];off=float(bal['offset'])
    pure=lambda c:free.prev.Section(m,c,off,tab,w,v,ref)
    sect=lambda c:pure(free.prev.fit_mass(c,v,tab,w,float(old['target']))[0])
    j,t=ch['interval'],ch['local_time'];c0=(1-t)*old['coeff'][j]+t*old['coeff'][j+1]+np.mean(ch['beta'])*v
    sc0=pure(c0);sc0.s=float(arb(ch['s']).mid());sc0.d=float(arb(ch['d']).mid())
    ss=pure(histw['coeff'][-1]);ss.s=float(arb(ep['s']).mid());ss.d=float(arb(ep['d']).mid())
    mesh,faces=joint.sphere(cfg['chart'])[:2];faces=np.asarray(faces,int)
    ca=free.Chart(sc0,mesh,faces);cb=free.Chart(ss,mesh,faces)
    probe=joint.sphere(2)[0];marks=six['initial'];N=len(marks);i,b=np.triu_indices(N,1)
    samples=np.vstack((probe,marks));sa,_=ca.at_raw(samples);sx=sc0.metric(samples)[1]
    den0=ca.raw_at(sa)[1];target=cb.at_raw(six['terminal'])[0]
    surf=lambda s:mobile.Surface(axes,s.c,s.s,s.d)
    A0=surf(sc0);true0,normal=A0.evaluate(marks);lower0=mobile.lower(true0,normal,i,b)
    fine=joint.sphere(3)[0];g0=mobile.Routes(A0,fine);p0=g0.paths(marks);u0=route_lengths(A0,p0,marks)
    physopen=np.linalg.svd(np.diff(histw['coeff'][:,1:],axis=0),full_matrices=False)[2]
    basis=np.linalg.qr(np.vstack((physopen[:6],np.eye(len(v)-1)[:18])).T)[0][:,:cfg['directions']];k=basis.shape[1]
    r0=mobile.R;limit=.3*8.07614+.0003;guard=joint.sphere(4)[0];gb=free.first.last.RawGeometry(axes,guard);gt=m.tab(guard)
    def observe(sc,C,R,weights=None,paths=None):
        rays,den=C.raw_at(sa@R.T);x=sc.metric(rays)[1]
        if weights is None:weights=[free.weights(sx,x,sg,5) for sg in (1,-1)]
        mag=np.array([free.motion(sx,x,w,sg)[0] for w,sg in zip(weights,(1,-1))])
        A=surf(sc);ya,nn=A.evaluate(rays[-N:]);lo=mobile.lower(ya,nn,i,b)
        rr=u0-lo
        if paths is not None:rr=np.r_[rr,route_lengths(A,paths,rays[-N:])-lower0]
        return den-den0,mag,rr,rays,x
    Rbase=rotfit(sa[-N:],target,np.ones(N)/N);seeds=qmc.Sobol(3,scramble=True,seed=47211).random_base2(cfg['power'])
    rotlist=[Rbase,np.eye(3)]
    for z in seeds:
        rotlist.append(Rotation.from_euler('ZYZ',[2*np.pi*z[0],np.arccos(2*z[1]-1),2*np.pi*z[2]]).as_matrix())
    ranked=[]
    for idx,R in enumerate(rotlist):
        den,mag,margin,rays,x=observe(ss,cb,R)
        ranked.append([np.max(abs(den))+8*max(0.,limit-min(mag))+1.5*max(0.,-margin.min()),idx,den.min(),den.max(),*mag,margin.min()])
    rot=rotlist[min(ranked)[1]];history=[];states=[];rotations=[];updates=[];alltries=[]
    quality=lambda de,mg,rg,rad:np.max(abs(de))+9*max(0.,limit-min(mg))+2.5*max(0.,-min(rg))+65*max(0.,r0-min(rad))
    for it in range(cfg['steps']+1):
        d,_,_,rays,yy=observe(ss,cb,rot);A=surf(ss);gp=mobile.Routes(A,fine);paths=gp.paths(rays[-N:])
        ws=[free.weights(sx,yy,sg,70) for sg in (1,-1)]
        d,mag,g,rays,yy=observe(ss,cb,rot,ws,paths);rr=gb.budget(ss);score=quality(d,mag,g,rr)
        history.append([it,score,d.min(),d.max(),*mag,g.min(),*rr]);states.append(ss.c.copy());rotations.append(rot.copy())
        print('CENTERED CONFORMAL ROTATION WITH REAL PHYSICAL UPDATES AND BOTH PATH DIRECTIONS',history[-1],flush=True)
        np.savez_compressed(out/'centered-rotations-and-physical-endpoint-changes-on-the-real-two-invariant-sphere.npz',history=history,coeff=states,rotations=rotations,weights=ws,samples=samples,proposed=updates,trials=alltries,ranked=ranked)
        if it==cfg['steps']:break
        nd=k+3
        def trial(dz):
            cc=ss;C=cb
            if np.any(dz[:k]):
                v0=ss.c.copy();v0[1:]+=basis@dz[:k];cc=sect(v0);C=free.Chart(cc,mesh,faces)
            Q=Rotation.from_rotvec(dz[k:]).as_matrix()@rot
            de,ma,ro,pr,_=observe(cc,C,Q,ws,paths)
            return de,ma,ro,cc,C,Q,pr
        jac=[];h=cfg['delta']
        for jj in range(nd):
            z=np.zeros(nd);z[jj]=h;a=trial(z);b1=trial(-z)
            jac.append(np.concatenate([(a[l]-b1[l])/(2*h) for l in range(3)]))
        JD,JM,JG=np.split(np.array(jac).T,[len(d),len(d)+2])
        G=free.first.actual.guards(ss,gt,r0);ag=np.unique(np.argpartition(G,30,axis=0)[:30].ravel())
        fv,df=free.first.actual.guards(ss,m.tab(guard[ag]),r0,True);df=np.pad(df.reshape(-1,len(v)-1)@basis,((0,0),(0,3)))
        dim=nd+4;blocks=[];upper=[]
        for mat,val,sl in [(JD,-d,0),(-JD,d,0),(-JM,mag-limit,1),(-JG,g,2),(-df,fv.ravel(),3)]:
            row=np.zeros((len(val),dim));row[:,:nd]=mat;row[:,nd+sl]=-1;blocks.append(row);upper.extend(val)
        sol=linprog(np.r_[np.zeros(nd),1.,9.,2.5,65.],A_ub=csr_matrix(np.vstack(blocks)),b_ub=upper,bounds=[(-cfg['shape_step'],cfg['shape_step'])]*k+[(-cfg['rotation_step'],cfg['rotation_step'])]*3+[(0,None)]*4,method='highs')
        if not sol.success:break
        updates.append(sol.x);accepted=False
        for frac in .5**np.arange(11):
            try:
                de,ma,ro,cc,C,Q,pr=trial(frac*sol.x[:nd]);rb=gb.budget(cc)
                P=mobile.Routes(surf(cc),fine).paths(pr[-N:]);actual=observe(cc,C,Q,ws,P)[2]
                val=quality(de,ma,np.minimum(ro,actual),rb)
            except (AssertionError,np.linalg.LinAlgError,ValueError):continue
            alltries.append([it,frac,val,min(ma),min(actual),min(rb)])
            if val<score-8e-6 and min(rb)>min(r0+.00001,min(rr)-2e-7):
                ss,cb,rot=cc,C,Q;accepted=True;break
        if not accepted:break
    for level in cfg['independent']:
        grid,tri=joint.sphere(level)[:2];a0=free.Chart(sc0,grid,np.array(tri));a1=free.Chart(ss,grid,np.array(tri))
        centered,unused=a0.at_raw(marks);q1=a1.raw_at(centered@rot.T)[0]
        g=mobile.Routes(surf(ss),grid);path=g.paths(q1)
        xx,nn=surf(ss).evaluate(q1);net0=mobile.Routes(A0,grid);pp=net0.paths(marks)
        margins=np.r_[route_lengths(A0,pp,marks)-mobile.lower(xx,nn,i,b),route_lengths(surf(ss),path,q1)-lower0]
        xr=joint.sphere(3)[0]@Rotation.from_rotvec([.091,-.044,.027]).as_matrix()
        eig,rz=free.gramcheck(sc0,ss,a0,a1,xr,np.zeros(3),rot);X=sc0.metric(xr)[1];Y=ss.metric(rz)[1]
        weights=[free.weights(X,Y,sg,105) for sg in (1,-1)];mag=[free.motion(X,Y,wt,sg)[0] for sg,wt in zip((1,-1),weights)]
        print('INDEPENDENT COMPLETE CENTERED REGISTRATION AND ROUTE BANK',level,eig.min(),eig.max(),min(margins),*mag,flush=True)
        np.savez_compressed(out/('independent-centered-registered-world-level-'+str(level)+'.npz'),initial=xr,terminal=rz,weights=weights,coeff=ss.c,s=ss.s,d=ss.d,marked_terminal=q1,spectrum=eig,route_margins=margins,rotation=rot)
if __name__=='__main__':
    main()
