"""Two full P6 tests on all 19,601 meridional linear hats and their bubbles."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.linalg import solve_banded
from material_terminal_moments import Bank,Border
from material_terminal_directed_rayleigh import wave
from r508_material_scalar import Ball
from r596_selected_meridian_adjoint import dot,gauss10,digest


def upper(x):
    return np.asarray(x)*(1+3e-10)+1e-145


def legendre_transform(x,w):
    pol=[Ball(np.ones_like(x.c)),x]
    for n in range(2,10):
        pol.append(((2*n-1)*x*pol[-1]-(n-1)*pol[-2])/n)
    tt=[(2*n+1)*w*p/2 for n,p in enumerate(pol)]
    return Ball(np.stack([t.c[:,0,0] for t in tt]),
                np.stack([np.broadcast_to(t.r,t.c.shape)[:,0,0] for t in tt]))


def transform(T,F):
    v=dot(T,Ball(F.c.reshape(10,-1),np.broadcast_to(F.r,F.c.shape).reshape(10,-1)))
    return Ball(v.c.reshape(10,47,2),v.r.reshape(10,47,2))


def riesz(f,rad,h,nu,omega):
    powers=np.zeros(2);rounding=np.zeros(2)
    for j in range(47):
        m=nu[j];om=omega[j]
        A=m/h+m*om*h/3;diag=np.r_[A,0.]+np.r_[0.,A];off=-m/h+m*om*h/6
        mat=np.zeros((3,len(diag)));mat[1]=diag;mat[0,1:]=mat[2,:-1]=off
        v=solve_banded((1,1),mat,f[:,j,:],check_finite=False)
        d=np.diff(v,axis=0);avg=(v[1:]+v[:-1])/2
        hh=h[:,None];am=m*om*hh
        powers+=np.sum(m*d*d/hh+am*(avg*avg+d*d/12),axis=0)
        left=-m*d/hh+am*(v[:-1]/3+v[1:]/6)
        right=m*d/hh+am*(v[1:]/3+v[:-1]/6)
        rem=f[:,j,:].copy();rem[:-1]-=left;rem[1:]-=right
        mag=abs(f[:,j,:]).copy()
        term=m*abs(d)/hh+am*(abs(v[:-1])+abs(v[1:]))
        mag[:-1]+=term;mag[1:]+=term
        err=abs(rem)+rad[:,j,:]+3e-12*mag+1e-190
        rounding+=np.sum(err*err,axis=0)/(m*om*min(h)/6)
    return upper(np.sqrt(powers)),upper(np.sqrt(rounding))


def run(root):
    mesh=next(root.rglob('nodes.npy'));val=mesh.with_name('values.npy')
    if digest(mesh)!='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff' or digest(val)!='7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad':
        raise ValueError('literal wave mesh')
    nodes=np.load(mesh);values=np.load(val,mmap_mode='r')
    B=Bank(list((root/'bank').rglob('rows.bin')),next(root.rglob('ritz-clock.json')),next(root.rglob('directional-head.json')))
    grid=np.asarray(B.head['grid']);h=np.diff(grid);i=np.arange(47);j=np.arange(355)
    nu=np.where(i,.5,1.);m=np.where(j,.5,1.);om=1+9*i*i
    add=i[:,None]+j;sub=abs(j-i[:,None]);sign=np.sign(j-i[:,None])
    test=np.zeros((len(grid),47,2));rtest=np.zeros_like(test)
    z2=np.zeros((47,2));model2=np.zeros((3,2));Qmass=np.zeros(2)
    x,w=gauss10();T=legendre_transform(x,w)
    waveparts=sorted((json.loads(p.read_text())['first'],p.parent) for p in root.rglob('summary.json') if p.with_name('interiors.npy').exists())
    def border(directory,lo,hi):
        files=[]
        for p in (root/directory).rglob("*.bin"):
            if "spline-border-0-47935367082" in str(p):continue
            with p.open('rb') as f:magic=f.read(8)
            if magic==(b'KWB00001' if lo==0 else b'KWB09701'):files.append(p)
        if len(files)!=24:raise ValueError('frozen border archives')
        return Border(files,lo,hi)
    borders=[border('kw-low',0,97),border('kw-high',97,355)]
    ib=[0,0];ci=0;eta=Ball(np.zeros(2));kw=Ball(np.zeros(2));paramErr=np.zeros((2,2))
    hashes=["21c7061eeb499b05e27398f5ae2251f95f035d70718b7196d305b93676003cf6","7f23e9a83c9115e425c6d9871d9e193a14b82bfa967eaf74fd84f0e5239032a3","8cdcff0e0bd799de28c018996f87c584abdbd222c97246e2b0acf745d85af842","afacbad32e67d04456d6f9d9bfb3ecff099aa6f39cfd830dc7113e573d83fb6e","f205be6209691054933c4b6c59c4dba12dd03d014641ff7bfa242c5831b60c4e","8af432feee43807b772d99060daf1544f1e51dad3913c4e08e4e3e4bce3249cc","49cb08d85356d318122ed425f25aa00b4a50727b4a936b48d7e1a60265a85a4c","e9d897dbfa50d762ad07dc9bca0a7ad25cb27784ec7797421ae6fc1fcb728554"]
    if len(waveparts)!=8:raise ValueError('missing wave parts')
    cell=ic=last=pieces=0
    parent_pieces=0
    prefix=Ball(np.zeros((47,2)));origin=None
    for part,(start,d) in enumerate(waveparts):
        path=d/'interiors.npy';manifest=json.loads((d/'summary.json').read_text())
        if start!=last or digest(path)!=hashes[part] or hashes[part]!=manifest['interiorSha256']:raise ValueError('interior ordering')
        last=manifest['end'];inner=np.load(path,mmap_mode='r')
        for k in range(start,last):
            cf=np.concatenate((values[k:k+2],inner[k-start]),axis=0)[:,:,[1,3]]
            l,r=nodes[k:k+2]
            left=l
            while left<r:
                pieces+=1;parent_pieces+=1
                if pieces>500000 or parent_pieces>1024:raise ValueError("unpaid accumulation length")
                a,b,*eps=B.rows[cell][0];cr=B.clock[ci];br=[v.rows[jj] for jj,v in zip(ib,borders)]
                right=min(r,b,grid[ic+1],cr[1],br[0][1],br[1][1])
                if not (a<=left<right and grid[ic]<=left):raise ValueError('uncovered physical cell')
                ds=Ball(right)-left
                def local(a,b):return ((Ball(left)-a)+(Ball(right)-b)+ds*x)/(Ball(b)-a)
                v,vt,va=wave(Ball(cf),-Ball(cf)*3*j[:,None],local(l,r),Ball(r)-l)
                u=local(a,b).at((slice(None),0,0));u=u.at((slice(None),None))
                raw=B.data(cell);even=[];odd=[]
                for c in range(4):
                    z=Ball(raw[3,c])
                    for g in (2,1,0):z=z*u+raw[g,c]
                    f=z.at((slice(None),add));g=z.at((slice(None),sub))
                    if c==1:g=g*sign
                    even.append((f+g)/2);odd.append((f-g)/2)
                p=-(dot(even[0],vt)+dot(even[1],va))
                q=-dot(even[3],v)+(dot(odd[1],vt)-dot(odd[2],va))*(3*i[:,None])
                u1=local(cr[0],cr[1])
                cb=Ball(cr[3],cr[6])+(Ball(cr[4])+u1*cr[5])*u1
                gb=Ball(cr[7],cr[10])+(Ball(cr[8])+u1*cr[9])*u1
                src=[]
                for ch,body in zip((4,5,6),(vt,v,v)):
                    col=Ball(raw[3,ch])
                    for g in (2,1,0):col=col*u+raw[g,ch]
                    src.append(dot(col.at((slice(None),None,slice(None))),body))
                eta=eta+((cb*(src[0]+src[2])+gb*src[1])*w).sum(axis=0).at(0)*ds/32
                for jj,bor in enumerate(borders):
                    e,f=br[jj][:2];theta=local(e,f).at((slice(None),0,0)).at((slice(None),None))
                    cc=bor.data(ib[jj]);kcol=Ball(cc[3])
                    for g in (2,1,0):kcol=kcol*theta+cc[g]
                    kv=dot(kcol.at((slice(None),None,slice(None))),v.at((slice(None),slice(0,97) if jj==0 else slice(97,355),slice(None))))
                    kw=kw+(kv*w).sum(axis=0).at(0)*ds/2
                xx=(local(grid[ic],grid[ic+1])+1)/2
                for n,t in enumerate((q*(1-xx)-p/h[ic],q*xx+p/h[ic])):
                    I=(t*w).sum(axis=0)*ds/2
                    test[ic+n]+=I.c;rtest[ic+n]+=I.r+2e-12*abs(I.c)+1e-180
                # Exact Legendre primitive of the cubic-bank/P6 polynomial.
                C=transform(T,p);F=transform(T,q)
                f0=F.at(0)*ds/2
                prim=[f0+prefix,f0]+[Ball(np.zeros((47,2))) for n in range(9)]
                for n in range(1,10):
                    amount=F.at(n)*ds/(2*(2*n+1))
                    prim[n+1]=prim[n+1]+amount;prim[n-1]=prim[n-1]-amount
                if origin is None:
                    origin=p.at(0).c.copy()
                squared=np.zeros((47,2))
                for n in range(11):
                    coeff=(C.at(n) if n<10 else Ball(0.))-prim[n]
                    if n==0:coeff=coeff-origin
                    squared+=coeff.mag()**2/(2*n+1)
                z2+=ds.mag()*squared/nu[:,None]*(1+3e-12)
                prefix=prefix+2*f0
                def angular(f):
                    return upper(np.sqrt(np.sum(f.mag()**2*m[:,None],axis=1)))
                vm,tm,am=(angular(f) for f in (v,vt,va))
                rm,rt,ra=[upper(np.sqrt(np.sum(w.mag()[:,0,:]*a*a,axis=0)/2)) for a in (vm,tm,am)]
                Qmass+=ds.mag()*rm**2
                model2+=ds.mag()*np.stack((eps[0]*rt+eps[1]*ra,eps[1]*rt+eps[2]*ra,eps[3]*rm))**2
                paramErr[0]+=ds.mag()*(np.max(cb.mag())*(eps[4]*rt+eps[6]*rm)+np.max(gb.mag())*eps[5]*rm)/16
                paramErr[1]+=ds.mag()*(br[0][2]+br[1][2])*rm
                if right==cr[1]:ci+=1
                for jj in range(2):
                    if right==br[jj][1]:ib[jj]+=1
                left=right
                if right==b:cell+=1
                if right==grid[ic+1]:
                    ic+=1;parent_pieces=0;prefix=Ball(np.zeros((47,2)));origin=None
        print('LOW_ADJOINT_PART',last,flush=True)
    if (ic,cell,last)!=(19601,len(B.rows),4119):raise ValueError('incomplete true test')
    # Sorted positive shell-characteristic controls never reach these cuts.
    traces=np.zeros((2,2));lowTrace=np.zeros_like(traces)
    for side,(k,ac,mu) in enumerate(((0,.225620999,.000035918233789),(-1,.143429934,.000004099098897))):
        cov=values[k][:,[1,3]]
        traces[side]=np.sqrt(np.sum(m[:,None]*np.sqrt(1+9*j*j)[:,None]*cov**2,axis=0))*(1+2e-12)
        lowTrace[side]=np.sqrt(np.sum(nu[:,None]*np.sqrt(om)[:,None]*cov[:47]**2,axis=0))*(1+2e-12)
        port=ac*(3*i*nu)[:,None]*cov[:47];port[0]-=mu*cov[0]
        test[k]+=port;rtest[k]+=4e-12*(abs(test[k])+abs(port))+1e-180
    north=values[-1,0,[1,3]]
    eta=eta+Ball(-1.1896288443220617,1e-7)*.00000904277924989749*north/16
    paramErr[0]+=(1.71713e-8+1e-15)*traces[1]/16
    parCenters=np.stack([eta.c,kw.c]);parError=upper(paramErr+np.stack([eta.r,kw.r]))
    if ci!=len(B.clock) or any(k!=len(b.rows) for k,b in zip(ib,borders)):raise ValueError('incomplete physical border')
    rtest=upper(rtest);nom,arith=riesz(test,rtest,h,nu,om)
    dst=root/'full-wave-two-low-adjoints.npz'
    np.savez_compressed(dst,nodes=grid,nodal=test,rounding=rtest,trace=traces,lowTrace=lowTrace,
             zero2=upper(z2),coefficient2=upper(model2),params=parCenters,parameterError=parError,indices=[1,3])
    print('FULL_WAVE_LOW_ADJOINT',json.dumps(dict(nodal=nom.tolist(),arithmetic=arith.tolist(),
          bubbles=upper(np.sqrt(z2.sum(axis=0))).tolist(),model=upper(np.sqrt(model2)).tolist(),
          parameters=parCenters.tolist(),parameterError=parError.tolist(),L2=upper(np.sqrt(Qmass)).tolist(),traces=traces.tolist(),lowTrace=lowTrace.tolist(),
          sha=digest(dst))),flush=True)


if __name__=='__main__':
    run(Path(sys.argv[1]))
