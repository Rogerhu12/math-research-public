"""Apply the R497 scalar material form to five literal meridians on all P6 tests.

Angular indices are physical cos(3*j*theta); angular cosine masses are in
the outputs. Genuine cap actions and the two parameter columns are separate.
"""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball
from material_terminal_moments import Bank
from r596_selected_meridian_adjoint import gauss10, dot

NAMES=['negative-newton','unit-shell']+['newton-increment-'+str(i) for i in range(3)]
HASH=['08193f119493fd303f34ecfcc782d15b2bf322eb04533a072f69203ea4661d10',
      'ca70cbdbcbc4b5e7af1316376722883ed4d2620ef5b42c47a541432b3bcc28e0',
      'acc12057bd99a17096c008ddb79953deaac0bb7a8fc3ce7cd8f960b912062503',
      '81a58f728a1f807f10f7a432e07dd34f552980652aac13936c71beeaf80a585b',
      '937d5e7728ac18520122fba09b574c4f893186bf6839579a5652b2353142dd97']

def stack(xs,axis=0):
    return Ball(np.stack([a.c for a in xs],axis=axis),np.stack([np.broadcast_to(a.r,a.c.shape) for a in xs],axis=axis))

def sel(a,idx):
    return Ball(a.c[idx],np.broadcast_to(a.r,a.c.shape)[idx])

def design(root,grid,anchor):
    import runpy
    code=Path(__file__).resolve().parents[1]/'2026-12-06-e68bc6c3-R487-low-schur-ritz-polynomial.py'
    slopes=runpy.run_path(str(code))['slopes']
    vs=[];ds=[];ss=[];border=[]
    for name,gh in zip(NAMES,HASH):
        data=next(root.rglob(name+'.bin')).read_bytes()
        assert hashlib.sha256(data).hexdigest()==gh
        v=np.frombuffer(data,dtype='<f8')
        y=v[:-2].reshape(len(grid),47)
        p,q=slopes(y,grid,anchor)
        for f in (p,q):
            f[anchor-1,1]=f[anchor,0]=(f[anchor-1,1]+f[anchor,0])/2
        vs.append(y);ds.append(p);ss.append(q);border.append(v[-2:])
    return np.stack(vs,-1),np.stack(ds,-1),np.stack(ss,-1),np.array(border)

def rhs_inputs(y,p,q,h,i,t):
    v0,v1=Ball(y[i]),Ball(y[i+1])
    p0,p1=Ball(p[i,0])*h,Ball(p[i,1])*h
    q0,q1=Ball(q[i,0])*h*h,Ball(q[i,1])*h*h
    a=v1-v0-p0-q0/2;b=p1-p0-q0;c=q1-q0
    z=[v0,p0,q0/2,10*a-4*b+c/2,-15*a+7*b-c,6*a-3*b+c/2]
    v=z[-1];dv=5*z[-1]
    for d in range(4,-1,-1):
        v=v*t+z[d]
        if d:dv=dv*t+d*z[d]
    return v,dv/h

def actual_slopes_guard(grid,y,anchor):
    # Compare separate five-by-five LAPACK solves selecting slopes from the
    # identical dyadic nodes. Partial pivot growth is at most 16 in size five.
    w=np.arange(5)
    dd=np.zeros((len(grid)-1,2,47,5));qq=np.zeros_like(dd)
    for l,r in ((0,anchor),(anchor,len(grid)-1)):
        k=np.arange(l,r+1);ix=np.maximum(l,np.minimum(k-2,r-4))[:,None]+w
        z=grid[ix]-grid[k,None];h=np.max(abs(z),axis=1);x=z/h[:,None]
        A=np.stack([x**j for j in w],axis=1); inv=np.linalg.inv(A)
        norm=np.max(np.sum(abs(inv),axis=2),axis=1)*(1+1e-12)
        res=np.max(np.sum(abs(np.eye(5)-A@inv)+2e-14*(abs(A)@abs(inv)),axis=2),axis=1)
        assert np.max(res)<.01
        norm=norm/(1-res)
        # ||Delta A||_inf <= 5^3*16*gamma_20, less than 1e-11.
        eps=1e-11;assert np.max(norm*eps)<.25
        scale=2*norm*(eps*norm/(1-eps*norm)+3e-14)/(1-res)
        mag=np.sum(abs(y[ix]),axis=1)
        e=(scale/h)[:,None,None]*mag;ee=(2*scale/h**2)[:,None,None]*mag
        dd[l:r,0]=e[:-1];dd[l:r,1]=e[1:];qq[l:r,0]=ee[:-1];qq[l:r,1]=ee[1:]
    for f in (dd,qq):
        f[anchor-1,1]=f[anchor,0]=(f[anchor-1,1]+f[anchor,0])*.500000000001
    return dd,qq

def run(root,part,nb):
    mesh=next(root.rglob('nodes.npy'))
    assert hashlib.sha256(mesh.read_bytes()).hexdigest()=='83eae39042f0a08171e4d0e31c6af4b79493628e316d13def2788ab99b1109ff'
    nodes=np.load(mesh)
    B=Bank(list(root.rglob('rows.bin')),next(root.rglob('ritz-clock.json')),next(root.rglob('directional-head.json')))
    grid=np.array(B.head['grid']);anchor=B.head['anchor']
    y,dp,dq,bor=design(root,grid,anchor);ed,eq=actual_slopes_guard(grid,y,anchor)
    ends=np.unique(np.r_[grid,nodes,B.starts]);last=len(nodes)-1
    lo=last*part//nb;hi=last*(part+1)//nb
    j=np.arange(355);i=np.arange(47);nu=np.where(j==0,1.,.5)
    om=1+9*j*j;mass=nu[:,None];loMass=nu[:47,None]
    target=j[:,None]+i;delta=abs(i-j[:,None]);sg=np.sign(i-j[:,None])
    g,w=gauss10();data=np.zeros((hi-lo,7,355,5));pro=np.zeros(5)
    cont=np.zeros(5);meanerr=np.zeros(5);rawerr=np.zeros(5)
    nodesSHA=lambda x:hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()
    f=lambda x:(x.mag()*(1+1e-11)+1e-174)
    for parent in range(lo,hi):
        L,R=nodes[parent:parent+2];h=Ball(R)-L
        subset=ends[np.searchsorted(ends,L):np.searchsorted(ends,R)+1]
        assert subset[0]==L and subset[-1]==R
        moments=Ball(np.zeros((7,355,5)))
        # Positive kernel bounds: after subtracting the local Legendre
        # projections the source acts on every continuous missing radial mode.
        pm=Ball(np.zeros((6,355,5)));qm=Ball(np.zeros((5,355,5)))
        p2=Ball(np.zeros(5));q2=Ball(np.zeros(5))
        for left,right in zip(subset[:-1],subset[1:]):
            k=np.searchsorted(grid,left,'right')-1;cell=np.searchsorted(B.starts,left,'right')-1
            a,b,*eps=B.rows[cell][0]
            assert right<=min(b,grid[k+1]);seg=Ball(right)-left
            local=lambda l,r:((Ball(left)-l)+(Ball(right)-r)+seg*g)/(Ball(r)-l)
            u=local(L,R);tx=(local(grid[k],grid[k+1])+1)/2;hx=Ball(grid[k+1])-grid[k]
            v,dt=rhs_inputs(y,dp,dq,hx,k,tx)
            th=-v*(3*i[:,None]);t=sel(local(a,b),(slice(None),slice(None),0))
            bc=B.data(cell);mat=[]
            for channel in range(4):
                f0=Ball(bc[3,channel,:401])
                for e in (2,1,0):f0=f0*t+bc[e,channel,:401]
                add=sel(f0,(slice(None),target));dif=sel(f0,(slice(None),delta))
                if channel==1:dif=dif*sg
                mat.append(((add+dif)/2,(add-dif)/2))
            P=-dot(mat[0][0],dt)-dot(mat[1][0],th)
            Q=-dot(mat[3][0],v)+(dot(mat[1][1],dt)-dot(mat[2][1],th))*(3*j[:,None])
            leg=[Ball(np.ones(g.c.shape)),u]
            for d in range(2,7):leg.append(((2*d-1)*u*leg[-1]-(d-1)*leg[-2])/d)
            shape=[(1-u)/2,(1+u)/2]+[(leg[d]-leg[d-2])/(2*d-1) for d in range(2,7)]
            der=[Ball(-np.ones(g.c.shape))/h,Ball(np.ones(g.c.shape))/h]+[2*leg[d]/h for d in range(1,6)]
            pm=pm+stack([(P*w*z).sum(axis=0)*seg/2 for z in leg[:6]])
            qm=qm+stack([(Q*w*z).sum(axis=0)*seg/2 for z in leg[:5]])
            p2=p2+(((P*P/mass*w).sum(axis=0)).sum(axis=0))*seg/2
            q2=q2+(((Q*Q/mass*w).sum(axis=0)).sum(axis=0))*seg/2
            moments=moments+stack([((P*d+Q*z)*w).sum(axis=0)*seg/2 for d,z in zip(der,shape)])
            def rms(t):return np.sqrt(f(((t*t*loMass*w).sum(axis=1)).sum(axis=0)/2))*(1+2e-12)
            v0,vt,va=rms(v),rms(dt),rms(th)
            rawerr+=f(seg)*((eps[0]*vt+eps[1]*va)**2+(eps[1]*vt+eps[2]*va)**2+(eps[3]*v0)**2)
            # Frame guard is independent of the arithmetic pricing of this
            # literal. Uniform Hermite basis/derivative bounds are valid at
            # both ends of every quintic.
            d=np.maximum(ed[k,0],ed[k,1]);q=np.maximum(eq[k,0],eq[k,1]);hn=float(hx.mag())
            ve=2*hn*d+hn*hn*q
            te=20*d+8*hn*q
            vnorm=lambda a:np.sqrt(np.sum(a*a*loMass,axis=0))*(1+5e-13)
            meanerr+=f(seg)*(4*(vnorm(te)+vnorm(ve*(3*i[:,None])))+64*vnorm(ve))**2
        data[parent-lo]=moments.c
        weight=np.stack([mass*h.mag()*om[:,None]/56]*2+[4*mass/(h.mag()*(2*d-1)) for d in range(2,7)])
        pro+=np.sum(moments.r**2/weight,axis=(0,1))*(1+1e-11)
        def lowerProjection(s):
            x=np.maximum(0.,abs(s.c)-s.r)*(1-1e-12)
            return np.sum(x*x/mass*(2*np.arange(len(x))[:,None,None]+1),axis=(0,1))*(1-3e-12)/h.mag()
        pc=np.maximum(0.,f(p2)-lowerProjection(pm));qc=np.maximum(0.,f(q2)-lowerProjection(qm))
        cont+=(np.sqrt(pc)+h.mag()/11*np.sqrt(qc))**2*(1+1e-11)
    path=root/('field355-'+str(part)+'.npy');np.save(path,data)
    np.savez(root/('field355-prices-'+str(part)+'.npz'),nodes=nodes[lo:hi+1],projection2=pro,complement2=cont,
        model2=rawerr,stencil2=meanerr,borders=bor,cut=y[[0,-1]],anchor=y[anchor],sources=np.array(HASH))
    result={k:np.sqrt(s*(1+1e-9)+1e-125).tolist() for k,s in [('action',pro),('bubble',cont),('angularModel',rawerr),('stencil',meanerr)]}
    print('R596_FULL_TRIAL_LOAD',json.dumps(dict(first=lo,end=hi,sha=nodesSHA(data),bounds=result)),flush=True)

if __name__=='__main__':run(Path(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
